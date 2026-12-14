---
name: simulate
description: "Run a bounded batch of seeded simulations with replay evidence."
---

# simulate

Input — `<scenario> [runs]` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Find the project's deterministic runner and reset path. Default to one smoke run. Record revision, configuration, seed sequence and termination criteria. Run only the requested bounded batch and stop on resource limits.

Classify each planned trial as passed, failed or skipped with a reason. Keep traces and replay a failure separately without inflating totals. If the runner lacks seed control, disclose that limitation.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
