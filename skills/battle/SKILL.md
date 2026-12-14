---
name: battle
description: "Compare competing implementations of the same brief in isolated trials."
---

# battle

Input — `<brief> [count]` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Default to two variants. Record the baseline SHA, required checks, evaluation data and tie breaker before starting. Inspect dirty files including untracked inputs. If relevant work cannot be copied safely into identical baselines, stop and explain. Create new detached Git worktrees at that SHA outside the checkout.

Give each trial a distinct approach and equal resources. Run the same checks separately and score only eligible variants. If all fail, name no winner. Report worktree paths, diffs and scores. Keep every trial intact. Integrate only when requested and rerun checks after integration.

Use one coordinator. Default to sequential work. For explicitly requested parallel work use at most three concurrent workers within host limits, queue the rest and disclose any sequential fallback. Use one attempt per assignment unless the user budgets more. Stop dispatch on pause, exhausted limits or lack of progress.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
