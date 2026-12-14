---
name: pause
description: "Pause dispatch and checkpoint a running workflow under the current coordinator."
---

# pause

Input — `[run]` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Stop scheduling immediately. Identify tasks owned by this run and use only supported cooperative pause controls. Never kill arbitrary processes or discard edits. If the host cannot interrupt a turn, state that limit.

Record each worker as acknowledged, finished, still running or unknown. Save pending dependencies, dirty paths and the next safe step. Require explicit resume and reconcile outstanding workers before redispatch.

When the user selects a Megacook engine run and the CLI is available, use its project directory. Use `jstack pause RUN` immediately, then inspect `jstack status RUN`. It stops new claims. Already running commands drain. Leave the run paused until the operator explicitly requests resume. Substitute `python3 -m jstack` for `jstack` in a source checkout.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
