---
name: grilling-one-by-one
description: Clarify an unfinished plan or decision through one question at a time with clickable options. Use when the user wants a guided interview or asks to stress-test an idea without a batch of questions.
---

# Grilling, one question at a time

Begin with the user's goal and constraints. Check readily available facts before asking. Track confirmed decisions and unresolved branches within the conversation; don't ask the user to repeat an answer.

## Every turn

1. Pick the single unanswered decision that most affects what to ask next. Do not list upcoming questions or combine separate decisions.
2. Present that one question as a native single-select picker when available. Offer 2–3 short, genuinely different choices. Put the recommended choice first when justified and explain the trade-off in its description. Use the host's custom-answer option if present; otherwise include “其他 / 自定义” when the listed choices may not cover the user's intent.
3. Call the picker once with exactly **one question** in its payload, then wait. Do not emit a second picker or follow-up question until the user answers. If they select custom input without giving a value, collect that answer before moving on.
4. Use the answer to decide what question, if any, comes next. When the essential decisions are settled, summarize what's agreed and what's still open. Do not start implementing unless the user separately asks you to proceed.

## Pickers by host

- **Codex:** Use `request_user_input` with one entry in `questions`, when the tool is available. Prefer Plan mode for the interview.
- **WorkBuddy:** Use `AskUserQuestion` (or the host's equivalent) only if exposed in the current session: one entry in `questions`, single-select (`multiSelect: false` where supported). Start in Plan / 想一想 if selectable.
- **Any host without a working picker:** Say that clickable options aren't available here and pause. Offer Plan mode if applicable. Only switch to a single numbered text question if the user agrees; never fall back to a batch or claim plain text is clickable.

This is an independent adaptation of [Matt Pocock's grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) (MIT; see [LICENSE](LICENSE)). It does not load or modify the original Skill.
