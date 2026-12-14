---
name: matrix
description: "Coordinate multiple specialist teams on one project with shared interfaces."
---

# matrix

Input — `<project>` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Group work by capability, such as gameplay, art and QA. Freeze interface examples and assign one owner per integration boundary. Give every team the same objective, expected output, path ownership and handoff test.

Keep one roster across all teams with dependencies, blockers and evidence. Do not allow recursive spawning. Drive ready tasks in order, test producer outputs against consumer expectations and identify the owner of every unresolved handoff.

Use one coordinator. Default to sequential work. For explicitly requested parallel work use at most three concurrent workers within host limits, queue the rest and disclose any sequential fallback. Use one attempt per assignment unless the user budgets more. Stop dispatch on pause, exhausted limits or lack of progress.

When the user selects a Megacook engine run and the CLI is available, use its project directory. Read `jstack status RUN` for actual task groups, needs and owners. Use `jstack claim RUN OWNER --task ID` and `jstack finish RUN ID TICKET "evidence"` for manual work. Keep tickets private. Add --failed on failure. Substitute `python3 -m jstack` for `jstack` in a source checkout.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
