---
name: megacook
description: "Run an end-to-end implementation when the user wants a whole feature cooked and verified."
---

# megacook

Input — `<goal>` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Turn the goal into a short list of observable outcomes. Inspect the existing path from entry point to state and choose the thinnest vertical slice. Change that slice and run its fastest meaningful check before widening scope.

For independent outputs use separate owners. For competing designs use isolated trials only if requested. Integrate in dependency order, run the full relevant checks and exercise the user path. If priorities change, mark superseded checks and keep valid work.

Use one coordinator. Default to sequential work. For explicitly requested parallel work use at most three concurrent workers within host limits, queue the rest and disclose any sequential fallback. Use one attempt per assignment unless the user budgets more. Stop dispatch on pause, exhausted limits or lack of progress.

When the user selects a Megacook engine run and the CLI is available, use its project directory. For a new persistent run, write a JSON plan with goal, workers (1–3), seconds and tasks. Each task needs id and title. Add needs for dependency IDs, a shared group for overlapping writes and timeout in seconds. Omit command for agent work. Register with `jstack create RUN plan.json`. Inspect existing runs via `jstack status RUN`. Run only reviewed local command arrays via `jstack run RUN plan.json`. Substitute `python3 -m jstack` for `jstack` in a source checkout.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
