---
name: shipit
description: "Assess release readiness and prepare release notes for a revision."
---

# shipit

Input — `[revision]` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Pin the target and base. Separate committed changes from local edits. Review the diff for regressions and compatibility, discover the project's release checks and run applicable tests, build and lint. Associate each result with the tested tree.

Report blockers, skipped checks, user-visible changes and rollback considerations. Default to a local readiness report. Only perform release actions explicitly requested for a named destination after checks pass and the target is unchanged.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
