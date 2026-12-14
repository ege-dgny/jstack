---
name: ratcheck
description: "Compare policies and strategies for a ruleset, looking for unintended incentives, dominant choices and tradeoffs."
---

# ratcheck

Input — `<ruleset>` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Identify the intended outcome, affected participants and a counter-metric that could get worse. Compare a baseline with alternatives on identical synthetic inputs. Keep trials local. For example, compare queue scheduling policies on completion time and the longest wait. In games compare win rates and possible counters using mirrored starts.

Record sample size, seed or fixture, paired differences and sensitivity to input order. Check whether a single subgroup bears the cost of a better average. Separate simulations from observed behavior. Give a counterexample or state where the ranking is uncertain. Reserve subjective value judgments for the affected users.
