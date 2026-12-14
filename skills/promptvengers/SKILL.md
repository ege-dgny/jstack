---
name: promptvengers
description: "Compare independent product, engineering and QA perspectives on a decision."
---

# promptvengers

Input — `<decision>` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Frame the decision, constraints and viable choices once. Give reviewers identical facts and withhold other opinions until each verdict is recorded. In a solo run label the three passes as perspectives from one model.

Have product evaluate user value, engineering evaluate complexity and reversibility, and QA identify a falsifying scenario. Reconcile disagreements using evidence. Give a specific condition that would change the recommendation.

Use one coordinator. Default to sequential work. For explicitly requested parallel work use at most three concurrent workers within host limits, queue the rest and disclose any sequential fallback. Use one attempt per assignment unless the user budgets more. Stop dispatch on pause, exhausted limits or lack of progress.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
