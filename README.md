# My Codex Skills

个人 Skills 库，供 Mac 和 Windows 上的 Codex、WorkBuddy 使用。原版从上游安装，自用改版单独维护。

## Skills 清单

| Skill | 作者 / 来源 | 用途 | 许可证 |
| --- | --- | --- | --- |
| [in-your-own-words](https://github.com/cursor/plugins/tree/main/pstack/skills/in-your-own-words) | Lauren Tan（Cursor pstack） | 动手前用自己的话复述目标，确认双方理解一致 | [MIT](https://github.com/cursor/plugins/blob/main/pstack/LICENSE) |
| [reframe](https://github.com/cursor/plugins/tree/main/pstack/skills/reframe) | Lauren Tan（Cursor pstack） | 给模糊的问题找更准确的说法，便于继续研究或交给 AI 实现 | [MIT](https://github.com/cursor/plugins/blob/main/pstack/LICENSE) |
| [bro](https://github.com/cursor/plugins/tree/main/pstack/skills/bro) | Lauren Tan（Cursor pstack） | 把上一条回复用大白话重说一遍，不用行话，只改说法不改结论 | [MIT](https://github.com/cursor/plugins/blob/main/pstack/LICENSE) |
| [grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) | Matt Pocock | 通过逐轮追问，找出计划里还没想清楚的决定 | [MIT](https://github.com/mattpocock/skills/blob/main/LICENSE) |
| [handoff](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) | Matt Pocock | 把当前对话压成交接文档，交给下一个会话继续做 | [MIT](https://github.com/mattpocock/skills/blob/main/LICENSE) |
| [grilling-one-by-one](skills/grilling-one-by-one/SKILL.md) | 自用改版，基于 Matt Pocock 的 `grilling` | 一次只问一题，优先提供可点击的单选项，等你回答后再继续 | [MIT](skills/grilling-one-by-one/LICENSE) |
| [pm-competitor-deconstructor](skills/pm-competitor-deconstructor/SKILL.md) | 原版来源待补 | 按策略、功能、体验、增长四维拆解竞品，给出可借鉴、不可抄、差异化与行动清单 | 待确认 |

## 一次安装全部七个 Skill

先把这个私有仓库下载或克隆到目标电脑。用 Codex 或 WorkBuddy 打开本地仓库根目录（能看到 `README.md` 和 `skills/` 的那一层），再把下面整段发到**对话输入框**，不是终端。需要安装到本机，不要在云端会话执行。

```text
请把以下七个 Skill 安装到当前电脑、当前应用的用户级全局 Skills 目录，不要装到项目级目录。

1. in-your-own-words：https://github.com/cursor/plugins/tree/main/pstack/skills/in-your-own-words
2. reframe：https://github.com/cursor/plugins/tree/main/pstack/skills/reframe
3. bro：https://github.com/cursor/plugins/tree/main/pstack/skills/bro
4. grilling：https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling
5. handoff：https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff
6. grilling-one-by-one：使用当前仓库里的 ./skills/grilling-one-by-one/，整个文件夹一起安装，保留 SKILL.md 和 LICENSE。
7. pm-competitor-deconstructor：使用当前仓库里的 ./skills/pm-competitor-deconstructor/，整个文件夹一起安装，保留 SKILL.md 和 references/。

先确认你是 Codex 还是 WorkBuddy还是其他，再用该应用支持的用户级安装或本地导入方式。第 1–5 项从上游获取，第 6–7 项从当前目录读取，不要通过未登录的链接下载私有仓库。如果你处在云端，先停下并提示我切到本地。
已安装的同名 Skill 不要覆盖，逐项说明是已存在、已安装还是未成功。grilling 和 grilling-one-by-one 应并存。安装后验证当前应用是否识别这七项；如果只能确认文件已复制，请明确说明。
```

**怎么验证：**在 Codex 的新对话里用 `$` 搜索这七个名称；在 WorkBuddy 的技能列表里确认。试用逐题版时，Codex 选 `/plan`，WorkBuddy 选「想一想 / Plan」。如果当前客户端未提供原生选项，逐题版会提示，而不是一次列出一串题。

上游链接跟随 `main`。如果要在两台电脑上装到完全相同的版本，请把上游链接固定到具体 commit，两台电脑也使用本仓库的同一个 commit。
