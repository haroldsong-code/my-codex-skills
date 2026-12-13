# My Codex Skills

Mac 和 Windows 共用的 Codex Skills 安装清单。仓库不包含第三方 Skill 源码，安装时直接从原项目获取。

## 清单

| Skill | 作者 | 用途 | 许可证 |
| --- | --- | --- | --- |
| [in-your-own-words](https://github.com/cursor/plugins/tree/main/pstack/skills/in-your-own-words) | Lauren Tan（Cursor pstack） | 动手前用自己的话复述目标，确认双方理解一致 | [MIT](https://github.com/cursor/plugins/blob/main/pstack/LICENSE) |
| [reframe](https://github.com/cursor/plugins/tree/main/pstack/skills/reframe) | Lauren Tan（Cursor pstack） | 给模糊的问题找更准确的说法，便于继续研究或交给 AI 实现 | [MIT](https://github.com/cursor/plugins/blob/main/pstack/LICENSE) |
| [grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) | Matt Pocock | 通过逐轮追问，找出计划里还没想清楚的决定 | [MIT](https://github.com/mattpocock/skills/blob/main/LICENSE) |

## 在新电脑上安装

在目标电脑打开 **本地 Codex 对话**，把下面三行分别发到对话输入框（不是终端）。安装到当前用户的全局 Skills 目录，不装到项目目录：

```text
$skill-installer install https://github.com/cursor/plugins/tree/main/pstack/skills/in-your-own-words 到当前电脑的用户级全局 Skills 目录
$skill-installer install https://github.com/cursor/plugins/tree/main/pstack/skills/reframe 到当前电脑的用户级全局 Skills 目录
$skill-installer install https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling 到当前电脑的用户级全局 Skills 目录
```

安装完成后，新开一个 Codex 对话。在输入框依次输入 `$in-your-own-words`、`$reframe`、`$grilling`，确认候选中能找到相应的 Skill。`grilling` 和 `grill-me` 是上游不同的 Skill，这里记录的是 `grilling`。

这些链接跟随上游 `main`，不同时间安装的内容可能不完全相同。如果需要两台电脑安装完全相同的版本，把安装链接里的 `main` 换成所需的完整 commit SHA。
