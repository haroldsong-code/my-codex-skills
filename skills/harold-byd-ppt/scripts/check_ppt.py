"""Read-only structural checks for a PowerPoint deck and its companion workbook.
Python 3.10+, openpyxl. Exit 1 on a discrepancy, 2 on unreadable input.
"""
import argparse
import math
import posixpath as pos
import re
from io import BytesIO
from urllib.parse import unquote
from xml.etree import ElementTree as ET
from zipfile import ZipFile
from openpyxl import load_workbook
from openpyxl.utils import range_boundaries
from openpyxl.utils.cell import get_column_letter

NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
      "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "c": "http://schemas.openxmlformats.org/drawingml/2006/chart"}
RID = "{"+NS["r"]+"}id"
SOURCE = re.compile(r"来源|数据源|资料取自|据此整理|https?://|www\.|[A-Z]:[\\/]|(?:source[s]?|jato|runt|andemos|fenalco)\b|\[\d+\]",re.I)
CELL = re.compile(r"^(.+)!(\$?[A-Z]{1,3}\$?\d+(?::\$?[A-Z]{1,3}\$?\d+)?)$")
def read(z, part):
    return ET.fromstring(z.read(part))
def rels(z,part):
    parent,name=pos.split(part)
    rp=pos.join(parent,"_rels",name+".rels")
    if rp not in z.namelist():
        return {}
    return {r.get("Id"): (pos.normpath(pos.join(parent,unquote(r.get("Target")))).lstrip("/"),
            r.get("Type").split("/")[-1]) for r in read(z,rp) if r.get("TargetMode")!="External"}
def words(el):
    return "".join(t.text or "" for t in el.findall(".//a:t",NS)).strip()
def equal(x,y):
    if x is None or y is None:
        return x in (None,"") and y in (None,"")
    try:
        return math.isclose(float(x),float(y),rel_tol=1e-9,abs_tol=1e-10)
    except (ValueError,TypeError):
        return str(x).strip()==str(y).strip()

def table_equal(cell,text):
    # Only compare unambiguous numeric cells. Composite labels require visual review.
    if cell.data_type=="s":
        return re.sub(r"\s","",str(cell.value))==re.sub(r"\s","",text)
    if isinstance(cell.value,(int,float)):
        t=re.sub(r"[\s,$€¥￥]","",text).replace("−","-")
        m=re.fullmatch(r"([+-]?\d+(?:\.\d+)?)(%|台|辆|km|mm|USD)?",t)
        if m:
            v=float(m.group(1))
            decimals=len(m.group(1).partition(".")[2])
            return abs(float(cell.value)*(100 if m.group(2)=="%" else 1)-v)<=0.500001*10**(-decimals)
    return True

def audit(pptx, xlsx, diagrams):
    errors=[]
    seen=set()
    embedded=set()
    book=load_workbook(xlsx,data_only=True)
    if book.sheetnames[0]!="索引" or book.worksheets[0].max_row<2:
        errors.append("Excel 首页缺少有效索引")
    def match(key):
        seen.add(key)
        names=[n for n in book.sheetnames if n==key or n.startswith(key+"_")]
        if len(names)!=1:
            errors.append(key+" 缺表或重号")
            return None
        sh=book[names[0]]
        if not any(c.value is not None for c in sh._cells.values()):
            errors.append(key+" 空表")
        return sh
    def check_chart(key,chart_path,other):
        obj=read(z,chart_path)
        links=rels(z,chart_path)
        data=obj.find(".//c:externalData",NS)
        target,kind=links.get(data.get(RID) if data is not None else None,("",""))
        if kind!="package" or not target.lower().endswith(".xlsx") or target not in z.namelist():
            errors.append(key+" 缺内嵌 Excel 或使用外链")
            return
        if target in embedded:
            errors.append(key+" 与其他图共用内嵌表")
        embedded.add(target)
        inner=load_workbook(BytesIO(z.read(target)),data_only=True,read_only=True)
        if other is not None and not other._charts:
            errors.append(key+" 配套表缺 Excel 原生图")
        series=obj.findall(".//c:ser",NS)
        if not series:
            errors.append(key+" 无可检查系列")
        for num,ser in enumerate(series,1):
            tag=key+" 系列"+str(num)
            xy=ser.find("c:xVal",NS) is not None
            fields=["xVal","yVal"] if xy else ["cat","val"]
            if ser.find("c:bubbleSize",NS) is not None or obj.find(".//c:bubbleChart",NS) is not None:
                fields.append("bubbleSize")
            if ser.find("c:tx",NS) is not None:
                fields.append("tx")
            for field in fields:
                ref=ser.find("c:"+field+"/*/c:f",NS)
                m=CELL.fullmatch((ref.text or "").strip()) if ref is not None else None
                label=tag+" "+field
                if not m:
                    errors.append(label+" 无直接单元格引用，需检查")
                    continue
                sheet,area=m.groups()
                sheet=sheet.strip("'").replace("''","'")
                if sheet not in inner.sheetnames:
                    errors.append(label+" 找不到内嵌工作表")
                    continue
                x1,y1,x2,y2=range_boundaries(area)
                if (x1!=x2 and y1!=y2) or (x2-x1+1)*(y2-y1+1)>100000:
                    errors.append(label+" 复杂范围需人工检查")
                    continue
                vals=[v for row in inner[sheet].iter_rows(min_col=x1,max_col=x2,min_row=y1,max_row=y2,values_only=True) for v in row]
                cache={int(pt.get("idx")):pt.findtext("c:v",None,NS) for pt in
                       ser.findall("c:"+field+"/*/*/c:pt",NS)}
                if not vals or all(v is None for v in vals) or any(i>=len(vals) for i in cache):
                    errors.append(label+" 无有效值或缓存超出范围")
                for i,v in enumerate(vals):
                    addr=get_column_letter(x1+(i if x1!=x2 else 0))+str(y1+(i if y1!=y2 else 0))
                    if not equal(v,cache.get(i)):
                        errors.append(label+" 缓存与内嵌表不一致 "+addr)
                    if other is not None and not equal(v,other[addr].value):
                        errors.append(label+" 配套表与内嵌表不一致 "+addr)
        inner.close()
    with ZipFile(pptx) as z:
        main="ppt/presentation.xml"
        links=rels(z,main)
        slides=read(z,main).findall("p:sldIdLst/p:sldId",NS)
        if not slides:
            errors.append("未识别幻灯片")
        for page,sid in enumerate(slides,1):
            part=links[sid.get(RID)][0]
            s=read(z,part)
            paths=rels(z,part)
            prefix=f"P{page:02d}_"
            for sp in s.findall(".//p:sp",NS):
                if SOURCE.search(words(sp)):
                    errors.append(prefix+"页面疑似有来源标注，请复核")
                    break
            for i,c in enumerate(s.findall(".//c:chart",NS),1):
                key=prefix+f"C{i:02d}"
                other=match(key)
                path,kind=paths.get(c.get(RID),("",""))
                if kind!="chart" or path not in z.namelist():
                    errors.append(key+" 图表关系损坏")
                else:
                    check_chart(key,path,other)
            if any(el.tag.endswith("}chart") and not el.tag.startswith("{"+NS["c"]+"}") for el in s.iter()):
                errors.append(prefix+"扩展图表须人工复核")
            for i,t in enumerate(s.findall(".//a:tbl",NS),1):
                key=prefix+f"T{i:02d}"
                other=match(key)
                if other is not None:
                    for row,tr in enumerate(t.findall("a:tr",NS),1):
                        for col,tc in enumerate(tr.findall("a:tc",NS),1):
                            if not words(tc):
                                continue
                            cell=other.cell(row,col)
                            if cell.value is None:
                                errors.append(f"{key} 缺内容 {cell.coordinate}")
                            elif not table_equal(cell,words(tc)):
                                errors.append(f"{key} 内容差异 {cell.coordinate}")
            for i in range(1,diagrams.get(page,0)+1):
                sh=match(prefix+f"D{i:02d}")
                if sh is not None and sh.max_row<2:
                    errors.append(prefix+"图示缺少节点")
            for name,kind in paths.values():
                if kind!="notesSlide":
                    continue
                for sp in read(z,name).findall(".//p:sp",NS):
                    ph=sp.find(".//p:ph",NS)
                    if ph is not None and ph.get("type") in ("sldImg","sldNum","dt","hdr","ftr"):
                        continue
                    note=words(sp)
                    if SOURCE.search(note) or len(note)>30:
                        errors.append(prefix+"备注可能含来源或过长")
        for page in diagrams:
            if not 1<=page<=len(slides):
                errors.append(f"图示页码越界 {page}")
    for name in book.sheetnames:
        m=re.match(r"^(P\d+_[CTD]\d+)(?:_|$)",name)
        if m and m.group(1) not in seen:
            errors.append(name+" 未匹配，检查页码或图示参数")
    book.close()
    return len(slides),len(seen),errors

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pptx")
    ap.add_argument("xlsx")
    ap.add_argument("--diagrams",nargs="*",default=[],metavar="PAGE:COUNT")
    args=ap.parse_args()
    try:
        if not all(re.fullmatch(r"[1-9]\d*:[1-9]\d*",v) for v in args.diagrams):
            ap.error("图示请用 页码:数量")
        diagrams=dict(tuple(map(int,v.split(":"))) for v in args.diagrams)
        if len(diagrams) != len(args.diagrams):
            ap.error("每页只可指定一次图示数量，请合并同页数量")
        pages,count,issues=audit(args.pptx,args.xlsx,diagrams)
    except Exception as exc:
        ap.exit(2,"无法完成核验 "+str(exc)+"\n")
    print(f"{pages} 页，{count} 个对象，{len(issues)} 个待核项")
    for issue in issues[:50]:
        print(issue)
    if len(issues)>50:
        print("仅显示前 50 项")
    raise SystemExit(int(bool(issues)))

