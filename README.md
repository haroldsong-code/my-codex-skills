# My Codex Skills

9 个技能和 1 个设计参考库，覆盖需求澄清、方案讨论、通俗表达、任务交接、三语会议纪要、图表设计、品牌设计规范、年度述职 PPT 优化和汽车产品汇报。按任务选用，清单不代表当前环境已安装。

[技能清单](#catalog) · [统一安装](#all) · [使用示例](#check)

<a id="catalog"></a>
## 技能清单

| Skill | 作者 / 来源 | 用途 | 许可 |
| --- | --- | --- | --- |
| [in-your-own-words](https://github.com/cursor/plugins/tree/main/pstack/skills/in-your-own-words) | Lauren Tan（Cursor pstack） | 动手前用自己的话复述目标，确认双方理解一致 | [MIT](https://github.com/cursor/plugins/blob/main/pstack/LICENSE) |
| [reframe](https://github.com/cursor/plugins/tree/main/pstack/skills/reframe) | Lauren Tan（Cursor pstack） | 给模糊的问题找更准确的说法，便于继续研究或交给 AI 实现 | [MIT](https://github.com/cursor/plugins/blob/main/pstack/LICENSE) |
| [bro](https://github.com/cursor/plugins/tree/main/pstack/skills/bro) | Lauren Tan（Cursor pstack） | 把上一条回复用大白话重说一遍，不用行话，只改说法不改结论 | [MIT](https://github.com/cursor/plugins/blob/main/pstack/LICENSE) |
| [grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) | Matt Pocock | 通过逐轮追问，找出计划里还没想清楚的决定 | [MIT](https://github.com/mattpocock/skills/blob/main/LICENSE) |
| [handoff](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) | Matt Pocock | 把当前对话压成交接文档，交给下一个会话继续做 | [MIT](https://github.com/mattpocock/skills/blob/main/LICENSE) |
| [meeting-minutes](https://github.com/haroldsong-code/my-codex-skills/tree/main/skills/meeting-minutes) | haroldsong-code | 将会议材料整理成离线 HTML，右上角切换中文、英语和西班牙语，打印当前语言 | 未单独声明 |
| [diagram-design](https://github.com/cathrynlavery/diagram-design/tree/main/skills/diagram-design) | cathrynlavery | 把架构、流程、时序、数据等画成可品牌化的自包含 HTML/SVG/PNG 图表，支持 54 种图表类型与 draw.io/Mermaid 等格式导入 | [MIT](https://github.com/cathrynlavery/diagram-design/blob/main/LICENSE) |
| [ppt-year-end](https://github.com/haroldsong-code/my-codex-skills/tree/main/skills/ppt-year-end) | haroldsong-code | 重构年度述职与高层汇报 PPT，优化业务主线、咨询风格版式和原生可编辑图表，逐页渲染验收 | 未单独声明 |
| [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | VoltAgent | 134 个品牌网站的 DESIGN.md 设计规范合集，选一份放进项目即可让 AI 生成同风格 UI（约 50 份为 getdesign.md License 的 Pro 版） | [MIT](https://github.com/VoltAgent/awesome-design-md/blob/main/LICENSE) |
| [harold-byd-ppt](https://github.com/haroldsong-code/my-codex-skills/tree/main/skills/harold-byd-ppt) | haroldsong-code | 制作车型价格分析、市场调研和工作汇报，保留可编辑图表并核对配套 Excel | 未单独声明 |

<a id="all"></a>
## 统一安装

优先选择一种提问方式。`grilling` 会一次提出多道独立问题，已使用逐题访谈的环境可跳过。`in-your-own-words` 只在需要复述时使用。`handoff` 用于换会话，`bro` 用于简化上次回答，`reframe` 用于重述问题。

年度述职结构评审用 `ppt-year-end`，车型分析、指定个人模板或要求配套 Excel 用 `harold-byd-ppt`。混合场景沿用一套版式。独立绘图再选 `diagram-design`。`awesome-design-md` 是参考库，先核实单份材料的许可。

将下方整段复制到 Codex、WorkBuddy 等支持从 GitHub 安装技能的应用对话框。按需安装时，只保留想要的技能链接。每行链接都指向对应的完整技能目录。

```text
请在当前应用中安装以下 Skills。先确认应用和运行环境，本机使用当前用户的全局技能目录，云端使用当前账号的个人技能库。

1. in-your-own-words：https://github.com/cursor/plugins/tree/main/pstack/skills/in-your-own-words
2. reframe：https://github.com/cursor/plugins/tree/main/pstack/skills/reframe
3. bro：https://github.com/cursor/plugins/tree/main/pstack/skills/bro
4. grilling：https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling
5. handoff：https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff
6. meeting-minutes：https://github.com/haroldsong-code/my-codex-skills/tree/main/skills/meeting-minutes
7. diagram-design：https://github.com/cathrynlavery/diagram-design/tree/main/skills/diagram-design
8. ppt-year-end：https://github.com/haroldsong-code/my-codex-skills/tree/main/skills/ppt-year-end
9. harold-byd-ppt：https://github.com/haroldsong-code/my-codex-skills/tree/main/skills/harold-byd-ppt

请使用当前应用支持的安装方式，保留每个技能的完整目录及随附资源。
已有同名技能请跳过，不要覆盖。某一项失败时，继续安装其他项。
逐项报告安装范围、安装结果和应用识别状态。如果只能复制文件，请明确说明。
```

<a id="check"></a>
## 使用示例

安装后，在 Codex 新对话中输入 `$` 查找技能，或在应用的技能列表中按名称搜索。以下示例使用 Codex 的调用写法。

| Skill | 示例 |
| --- | --- |
| in-your-own-words | `$in-your-own-words 先复述你对需求和交付标准的理解。` |
| reframe | `$reframe 把“怎么提升销量”改写成可用数据验证的问题。` |
| bro | `$bro 用大白话解释上一条回复，保留原结论。` |
| grilling | `$grilling 逐步追问这个上市计划中还没想清楚的决定。` |
| handoff | `$handoff 整理当前进展、已定事项和下一步，方便新会话接手。` |
| meeting-minutes | `$meeting-minutes 根据附件生成三语会议纪要，区分已批准事项和待确认的建议。` |
| diagram-design | `$diagram-design 把这条业务链路画成架构图，输出 SVG 和 PNG。` |
| ppt-year-end | `$ppt-year-end 优化这份年度述职 PPT，突出业务价值、关键取舍和下一阶段计划，保留可编辑格式并逐页验收。` |
| awesome-design-md | `参照已获授权的 DESIGN.md 给这个项目定一套设计规范，生成落地页。` |
| harold-byd-ppt | `$harold-byd-ppt 根据附件制作车型价格和配置对比，左侧放气泡图，右侧放配置表，并附上 Excel。` |

所有目录链接均跟随各自仓库的 `main` 分支。多台设备需要完全相同的版本时，请固定各来源的提交版本。
