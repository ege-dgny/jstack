---
name: gitthis
description: "Inspect a Git worktree and prepare an explicitly requested checkpoint."
---

# gitthis

Input — `[intent]` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Read status including untracked files, staged and unstaged diffs and branch state. Group changes by intent and flag mixed ownership or sensitive files. With vague shorthand return a proposed scope and message only.

Commit only explicitly authorized paths and hunks. Preserve unrelated staged content. If scope is inseparable, stop before staging. Verify the commit diff and final status. Never infer permission to push, reset or rewrite history.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
