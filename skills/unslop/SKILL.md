---
name: unslop
description: "Simplify redundant implementation while preserving observable behavior."
---

# unslop

Input — `<scope>` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Establish behavior with baseline tests. Trace callers, dynamic loading and public contracts before proposing removal. Target one duplication, unnecessary abstraction or unreachable branch at a time.

Make small scoped edits and compare the same tests and public outputs after each. Stop on unexpected behavior changes and describe unresolved risks. Summarize removed complexity and evidence rather than optimizing for line count.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
