# My Codex Skills

我在 Codex 和 WorkBuddy 中使用的 6 个 Skills，覆盖需求澄清、方案追问、会议纪要和跨会话交接。适用于在 Windows 和 macOS 上管理自己的工作流程。

**[只安装三语会议纪要](#minutes) · [安装全部 6 个](#all) · [查看技能清单](#catalog) · [验证安装](#check)**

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

将下面整段粘贴到目标应用的对话框。应用能读取此私有仓库时，无需提前下载或克隆。

```text
请在当前应用的个人技能库中安装以下 Skill，保留完整目录，已有同名项则跳过。
meeting-minutes：https://github.com/haroldsong-code/my-codex-skills/tree/main/skills/meeting-minutes
请验证应用能否识别该技能并读取内置 HTML 模板，说明实际安装范围。
```

<a id="all"></a>
## 安装全部 6 个

在本机应用或云端会话中复制使用同一段指令。只想安装其中几项时，保留需要的链接即可。

```text
请确认当前应用和运行环境，通过以下 GitHub 目录链接安装所列 Skills。
本机使用当前应用的用户级全局目录，云端使用当前账号的个人技能库。

1. in-your-own-words：https://github.com/cursor/plugins/tree/main/pstack/skills/in-your-own-words
2. reframe：https://github.com/cursor/plugins/tree/main/pstack/skills/reframe
3. bro：https://github.com/cursor/plugins/tree/main/pstack/skills/bro
4. grilling：https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling
5. handoff：https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff
6. meeting-minutes：https://github.com/haroldsong-code/my-codex-skills/tree/main/skills/meeting-minutes

使用当前应用支持的安装或导入方式，保留每个目录下的全部文件。跳过已有同名项，不覆盖。
若某项无法安装，请继续处理其余项。逐项报告安装范围、安装结果和应用识别情况。
如果只能复制文件或无法读取私有仓库，请明确说明。
```

**私有仓库访问**　前 5 项来自公开仓库，`meeting-minutes` 需要安装应用拥有本仓库的读取权限。若应用无法通过链接读取，可在有权限的浏览器中下载并解压仓库，再向应用提供完整的 `skills/meeting-minutes/` 目录，包括 `SKILL.md`、`agents/openai.yaml` 和 `assets/minutes.html`。

<a id="catalog"></a>
## 技能清单

### 仓库内维护的 1 个

| Skill | 适用场景 | 来源与许可 |
| --- | --- | --- |
| [meeting-minutes](https://github.com/haroldsong-code/my-codex-skills/tree/main/skills/meeting-minutes) | 生成中英西三语会议纪要，支持离线切换和打印 | 自用版本，含[网页模板](skills/meeting-minutes/assets/minutes.html) |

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

**多设备版本一致性**　上游链接默认跟随各自的 `main`。如需在多台设备复现同一版本，请固定本仓库和各上游仓库的提交版本，并在每台设备上核对。
