# harold-byd-ppt

用于产品规划、车型价格分析、市场调研和年度述职的工作 PPT 技能。按每页的业务问题选择图表。车型价格分析优先采用左侧气泡图和右侧配置表，项目进度可用月份轴。标题注明内容类别，判断写在正文。

## 使用

将包含 `SKILL.md`、`agents/` 和 `scripts/` 的目录作为完整技能安装，目录名为 `harold-byd-ppt`。在支持的客户端中输入以下请求。

> $harold-byd-ppt 根据所附数据制作两页车型价格与配置对比。保留可编辑的 PowerPoint 图表并附上 Excel。

## 检查图表

检查程序需要 Python 3.10 或更高版本及 openpyxl。工作表命名见 [SKILL.md](SKILL.md)。

```sh
python -m pip install openpyxl
python scripts/check_ppt.py 报告.pptx 报告_图表数据.xlsx
```

第 4 页有一张流程图时，在命令末尾加 `--diagrams 4:1`。检查覆盖内嵌工作簿、数据引用、图表缓存、配套表格和备注。图片化图表、文字遮挡和业务判断仍需人工复核。独立 Excel 与内嵌数据在交付时一致，修改后不会自动同步。

仅包含技能规则和检查工具，不含企业模板、工作底稿或业务数据。
