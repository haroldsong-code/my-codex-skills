# My Codex Skills

我在 Codex 和 WorkBuddy 中使用的 8 个 Skills，覆盖需求澄清、竞品分析、会议纪要和跨会话交接。适用于在 Windows 和 macOS 上管理自己的工作流程。

**[只安装三语会议纪要](#minutes) · [安装全部 8 个](#all) · [查看技能清单](#catalog) · [验证安装](#check)**

## 三语会议纪要

把录音、转写稿或会议笔记整理成一份可离线阅读的 HTML。打开时默认显示中文，右上角可切换 **简体中文 / English / Español**。导航、指标卡、表格和行动清单随整页切换，打印时只显示当前语言。

- **给参会人**　按议题汇总决策、提议、分歧与待确认事项，列出交付物、责任方和期限。
- **给自己**　在对话中单列产品经理需要跟进的事项，区分明确指派与建议关注。
- **输入建议**　优先提供完整转写稿。如果应用无法读取录音或分享链接，请改用转写文件。离线阅读指生成后的网页，录音转写能力取决于当前应用。

安装后附上会议材料，在 Codex 中试用：

```text
$meeting-minutes 整理这次经销商会议。请区分已批准的决定和待确认的方案，并单列我需要跟进的事项。
```

<a id="minutes"></a>
## 只安装三语会议纪要

以下内容粘贴到目标应用的**对话输入框**即可。仓库为私有，当前应用需要能读取此仓库，或已打开下载解压后的仓库根目录。

```text
请在当前应用中为我安装 meeting-minutes，优先使用当前账号或用户级安装方式。
来源为 https://github.com/haroldsong-code/my-codex-skills/tree/main/skills/meeting-minutes
若已打开本地仓库，直接读取 ./skills/meeting-minutes/。
请保留整个目录结构，包括 SKILL.md、agents/openai.yaml 和 assets/minutes.html。
如已存在同名 Skill，先报告现有版本和来源，不要覆盖。
安装后检查当前应用是否识别该 Skill，并确认能读取内置 HTML 模板。
请说明实际安装到了哪个应用、哪个范围。如果只复制了文件，请明确说明。
```

<a id="all"></a>
## 安装全部 8 个

**本机安装**　先登录有权限的 GitHub 账号，在仓库首页选择 **Code → Download ZIP** 并解压，或在终端克隆仓库：

```sh
git clone https://github.com/haroldsong-code/my-codex-skills.git
```

用目标应用打开能同时看到 `README.md` 和 `skills/` 的目录。将下面整段粘贴到**对话输入框**。已有部分技能也可使用，按名称跳过已安装项。

```text
请先确认当前应用和运行环境，再将下列 8 个 Skill 安装到当前电脑、当前应用的用户级全局目录。若当前是云端环境，请停止本机安装并说明原因。

从上游安装以下 5 个原版：
1. in-your-own-words：https://github.com/cursor/plugins/tree/main/pstack/skills/in-your-own-words
2. reframe：https://github.com/cursor/plugins/tree/main/pstack/skills/reframe
3. bro：https://github.com/cursor/plugins/tree/main/pstack/skills/bro
4. grilling：https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling
5. handoff：https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff

从当前仓库安装以下 3 个完整目录，保留全部子目录及文件：
6. ./skills/grilling-one-by-one/
7. ./skills/pm-competitor-deconstructor/
8. ./skills/meeting-minutes/

使用当前应用支持的安装或导入方式，不要只复制 SKILL.md。
按 Skill 名称检查，跳过已存在的同名项。grilling 和 grilling-one-by-one 保持并存。
逐项报告已存在、已安装或未成功，并单独标明应用识别结果。
如某一项安装失败，继续处理其余项，最后说明失败原因。
```

**云端安装**　若要装到云端账号，在能读取此私有仓库的云端会话中发送以下内容。本机与云端的安装结果需分别确认。

```text
请读取 https://github.com/haroldsong-code/my-codex-skills 的 README.md，
按清单中的 5 个上游链接和 3 个仓库目录，将全部 8 个 Skill 安装到当前云端账号的个人技能库。
保留每个技能的完整目录，跳过同名项，保留两种 grilling。
逐项验证账号中是否可用，区分已安装、已存在、仅复制文件和未成功。
若当前环境不支持账号级安装，请说明限制，不要改装到临时目录。
```

<a id="catalog"></a>
## 技能清单

### 仓库内维护的 3 个

| Skill | 适用场景 | 来源与许可 |
| --- | --- | --- |
| [meeting-minutes](skills/meeting-minutes/) | 生成中英西三语会议纪要，支持离线切换和打印 | 自用版本，含[网页模板](skills/meeting-minutes/assets/minutes.html) |
| [grilling-one-by-one](skills/grilling-one-by-one/) | 一次追问一个问题，优先提供可点击的单选项，回答后继续 | 基于 Matt Pocock 的 grilling 改编 · [MIT](skills/grilling-one-by-one/LICENSE) |
| [pm-competitor-deconstructor](skills/pm-competitor-deconstructor/) | 从策略、功能、体验和增长四个维度拆解竞品，梳理差异化方向与行动清单 | 来源与许可待确认 |

### 从上游安装的 5 个

仓库只记录原版链接。下载本仓库后，仍需联网获取以下 Skill。

| Skill | 作者 / 来源 | 用途 | 许可证 |
| --- | --- | --- | --- |
| [in-your-own-words](https://github.com/cursor/plugins/tree/main/pstack/skills/in-your-own-words) | Lauren Tan（Cursor pstack） | 动手前用自己的话复述目标，确认双方理解一致 | [MIT](https://github.com/cursor/plugins/blob/main/pstack/LICENSE) |
| [reframe](https://github.com/cursor/plugins/tree/main/pstack/skills/reframe) | Lauren Tan（Cursor pstack） | 给模糊的问题找更准确的说法，便于继续研究或交给 AI 实现 | [MIT](https://github.com/cursor/plugins/blob/main/pstack/LICENSE) |
| [bro](https://github.com/cursor/plugins/tree/main/pstack/skills/bro) | Lauren Tan（Cursor pstack） | 把上一条回复用大白话重说一遍，不用行话，只改说法不改结论 | [MIT](https://github.com/cursor/plugins/blob/main/pstack/LICENSE) |
| [grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) | Matt Pocock | 通过逐轮追问，找出计划里还没想清楚的决定 | [MIT](https://github.com/mattpocock/skills/blob/main/LICENSE) |
| [handoff](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) | Matt Pocock | 把当前对话压成交接文档，交给下一个会话继续做 | [MIT](https://github.com/mattpocock/skills/blob/main/LICENSE) |

<a id="check"></a>
## 验证安装

1. 在 Codex 新对话中输入 `$` 搜索技能名，或在 WorkBuddy 技能列表中查找。确认使用的是目标设备和账号。
2. 用下面的虚构记录测试会议纪要，无需上传真实业务材料。

   ```text
   $meeting-minutes 请用这段模拟记录生成三语纪要。会议确定由销售组在周五前提交库存表。有人建议下月降价 5%，暂未批准。
   ```

3. 下载 HTML 后在浏览器打开，切换三种语言。检查每种语言都把提交库存表列为行动项，将降价保留为未批准的建议。打印预览应只显示当前语言。
4. 试用逐题追问时，可在 Codex 的 `/plan` 或 WorkBuddy 的「想一想 / Plan」模式中调用 `grilling-one-by-one`。可点击选项取决于客户端支持。

**多设备版本一致性**　上游链接默认跟随各自的 `main`。如需在多台设备复现同一版本，请固定本仓库和各上游仓库的提交版本，并在每台设备上核对。
