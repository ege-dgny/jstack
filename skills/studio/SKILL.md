---
name: studio
description: "Report a read-only snapshot of active work, ownership and evidence."
---

# studio

Input — `[run]` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Use available host task records, checkpoints, Git and build logs. Join by task ID and show one latest state per assignment with owner, last update and artifact. Identify stale or conflicting reports. Never infer completion from a quiet worker.

Summarize counts by state, then list blockers and links to current diffs, previews and QA results. Flag mismatched revisions. Report spend only from observed telemetry and separate estimates. With no run data show what can be verified and mark the rest unknown.

When the user selects a Megacook engine run and the CLI is available, use its project directory. Read `jstack status RUN` for the task board, outstanding reservations and recent events. For a requested browser view run `jstack studio RUN` and provide the printed loopback URL. Substitute `python3 -m jstack` for `jstack` in a source checkout.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
