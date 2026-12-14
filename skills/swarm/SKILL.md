---
name: swarm
description: "Divide a single assignment into independent deliverables and reconcile workers."
---

# swarm

Input — `<task>` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Map dependencies first. Record one row per task with ID, owner, allowed paths, inputs, expected artifact, state and last evidence. Separate writers by file and give shared integration code to the coordinator. Dispatch only ready rows.

Check actual artifacts before accepting completion. For a stalled row inspect its last evidence and dependencies. Confirm the former writer has stopped before reassigning. Resolve incompatible outputs, test the integrated result and account for every row including skipped ones.

Use one coordinator. Default to sequential work. For explicitly requested parallel work use at most three concurrent workers within host limits, queue the rest and disclose any sequential fallback. Use one attempt per assignment unless the user budgets more. Stop dispatch on pause, exhausted limits or lack of progress.

When the user selects a Megacook engine run and the CLI is available, use its project directory. Inspect `jstack status RUN`. For each manual assignment use `jstack claim RUN OWNER --task ID` before starting. Keep its ticket private. Use `jstack finish RUN ID TICKET "evidence"` with --failed on failure. Leave unclaimed work queued when capacity is exhausted. Inspect status again before dispatching more. Substitute `python3 -m jstack` for `jstack` in a source checkout.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
