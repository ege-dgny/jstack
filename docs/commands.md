# jstack commands

These [installable skills](../README.md) run as instructions inside the selected agent. Names are jstack inventions. [Source codes](../research/transcripts/README.md) identify inspiration, with R for Rez and L for Lauren. [Upstream names](../research/reference-comparison.md) identify engineering precedents. J means an original extension.

## How the five core skills work together

Start with the desired output. A rewrite alone belongs to rageprompt. For an implementation use megacook. Swarm divides **different outputs** and battle compares **the same output** across independent attempts. Proveit checks the user-visible claim directly. These procedures also work individually without the engine.

[The coaching lesson](../research/transcripts/README.md#coaching-lesson) informs three choices.

- **Read the dictionary.** Consult project language first. Translate a complaint into a term, define it and explain which observation separates it from a competing explanation. The dictionary skill can help.
- **Increase entropy.** Preserve details that narrow the answer or inspire a distinct solution. A reference frame, counterexample or protected behavior carries information. Repeating “harder” does not change the acceptance test.
- **Use spells.** Discover an installed workflow with spells. For recurring corrections propose a rule with a trigger, an action and an exception. Use cookbook for a draft if requested. Never silently save a preference or install a new skill.

## Shared execution rules

- Author each workflow once in `skills/<name>/SKILL.md`. Project installations expose the same brief through Claude Code’s `/name` and Codex’s `$name`. Accept natural-language arguments and attached files. Resolve paths from the chosen workspace.
- Start with the requested outcome, allowed changes, acceptance check and available time, worker and spend limits. Inherit tighter host limits. Default to one worker, one attempt per assignment and zero new paid resources. Explicit parallel requests may use up to three concurrent workers within host permissions. Queue excess tasks. If delegation is unavailable, run sequentially and label the fallback.
- Use a single coordinator. Give each assignment an owner, dependencies, write boundaries and an expected artifact. Serialize overlapping writes. Compare alternatives in isolated worktrees from the same revision. Preserve uncommitted user changes and never silently drop them from a comparison.
- Stop on success, pause, exhaustion of a limit, missing prerequisites or lack of progress. Report completed, blocked, failed and unverified work separately. Include the revision, evidence paths and next action. Never report a test as passed without running it.
- Require explicit authorization for destructive cleanup, external publishing and paid provisioning. A rough prompt or an edited overlay grants none of these.

## Orchestration

| Command and input | Behavior and completion check | Basis |
|---|---|---|
| `/megacook <goal>` | Convert the goal into a brief, select the smallest necessary workflow, implement, integrate and verify. Return a result for every acceptance check. | C 00–30, pstack |
| `/swarm <task>` | Split independent deliverables, collect reports and inspect stalled tasks before reassignment. Reconcile each assignment exactly once in a combined report. | S 00–27, pstack |
| `/matrix <project>` | Group tasks by specialty under one coordinator. Publish a roster with owners, cross-team dependencies and an integration order. | S 07–25, A 45 |
| `/promptvengers <decision>` | Collect independent product, engineering and QA critiques. Return a recommendation, dissent and the test that could resolve it. | R narrative |
| `/battle <brief> [count]` | Compare two candidates by default using a rubric fixed before the run. Return scores and a verified winner or explain why none qualifies. Keep all artifacts. | L1, pstack |
| `/lockin <objective>` | Focus on one measurable outcome. Allow a second attempt only with new evidence and budget. Return the metric or a concrete blocker. | C 44–53 |
| `/pause [run]` | Stop dispatch, request a safe pause from owned workers and checkpoint. List acknowledgements and anything still running. Resume only on explicit instruction. | C 53–57 |

## Prompting and workspace

| Command and input | Behavior and completion check | Basis |
|---|---|---|
| `/juice <goal> [limit]` | Identify the most valuable extra check or alternative. Show its incremental budget and run only within available limits. Report what the extra effort changed. | A 00–23 |
| `/rageprompt <rough request>` | Turn a completed utterance into a goal, constraints, observable checks and unresolved decisions. Preserve the original intent and flag ambiguous operations. | G 00–16, C 03–30 |
| `/spells [intent]` | List available skills, required inputs and side effects. Distinguish installed commands from planned ones and show one matching invocation. | R photo 3 |
| `/dictionary <complaint>` | Suggest domain terms with definitions and one observable check per term. Identify any term that depends on an assumption. | R narrative, L |
| `/reference <examples>` | Extract relevant traits with source links and translate each into a comparison criterion. Mark inaccessible examples. | R photo 3 |
| `/cookbook <successful run>` | Draft a reusable, project-scoped skill from verified steps. Remove secrets and machine-specific values. Validate against a second example before recommending installation. | ECC, J |
| `/workspace [workload]` | Inventory local tools, roots and limits. Compare local and persistent remote execution when relevant. Return a recommendation with unknown costs clearly marked. | R photo 3, A 24–49 |

## Quality and performance

| Command and input | Behavior and completion check | Basis |
|---|---|---|
| `/proveit <claim>` | State the invariant, run a check and attach the command, observed result and scope. Provide a counterexample on failure and label limited test coverage. | L4, L7 |
| `/grief <local scenario>` | Exercise unexpected game inputs and boundary cases in a disposable test session. Return failing seeds, steps and observed state or the exact coverage reached. | L2 |
| `/ratcheck <ruleset>` | Compare strategies across matched seeds. Report win rates, sample sizes, available counters and candidates for player review. | L3 |
| `/neveragain <reproduction>` | Minimize the failing case, encode it as a regression or property test and show failure before the fix and success afterward. | L5 |
| `/scuffed <flow>` | Reproduce rough edges. Rank by user impact and attach steps, expected behavior and actual behavior for each finding. | G 07–16 |
| `/unslop <scope>` | Remove redundant work in small changes. Show the diff and repeat baseline checks. Flag any behavior change for review. | L6, pstack |
| `/crank <workload> <target>` | Record hardware, baseline and workload, profile one bottleneck and rerun the same benchmark. Report before and after values and whether the target was met. | L6 |

## Product and games

| Command and input | Behavior and completion check | Basis |
|---|---|---|
| `/framework <core loop>` | Build the smallest runnable path through input, state and output. Demonstrate one full cycle and a reset. | R photo 3 |
| `/storyboard <journey>` | Sketch each action, response and transition. Include the first failure and recovery as well as the happy path. | R photo 3 |
| `/prototype <hypothesis>` | Isolate one uncertain interaction in a disposable slice. Deliver a runnable demo, replay steps and a decision or open question. | R photo 3 |
| `/isitfun <loop>` | Identify the intended payoff and observe a play session. Separate measurable friction from player comments. Without player feedback, report a hypothesis and a question. | R photo 3 and narrative |
| `/playtest <scenario>` | Boot the build, follow repeatable actions and compare behavior with expectations. Attach build ID, steps and captures or the launch blocker. | R narrative, L7 |
| `/adminpanel <state>` | Add local development controls for inspection, scenario setup and reset. Test reset and confirm controls are absent from production. | R photo 3 |
| `/gamefeel <interaction>` | Compare input response, readability, motion or sound under matched conditions. Attach paired captures, relevant measurements and tradeoffs. | G 13–16, L |
| `/simulate <scenario> [runs]` | Run a bounded seeded batch, defaulting to one smoke run. Account for successes, failures and skipped runs. Replay a failure to check reproducibility. | L2–3 |

## Delivery

| Command and input | Behavior and completion check | Basis |
|---|---|---|
| `/gitthis [intent]` | Inspect status and diff, group related paths and propose a message. Commit only requested changes when authorized. Report the resulting state and remaining edits. | G 00–02, R |
| `/checkpoint [run]` | Record revision, changes, verified steps, pending workers and next action. On resume, compare current state with the snapshot before using it. | J, ECC |
| `/shipit [revision]` | Review the diff, run project checks and prepare release notes. List blockers and evidence. Only publish to an explicitly authorized destination. | gstack, ECC |

## Manual workflow acceptance scenarios

1. Give both hosts the same lighting complaint. Verify equivalent briefs and matched captures, including a clear unverified result if the scene cannot launch.
2. Run a three-task swarm with one unavailable worker and two overlapping paths. Check serialized edits, accurate status and no lost assignments.
3. Pause a busy run with an unresponsive worker. The checkpoint must identify that worker and prevent fresh assignments.
4. Compare two broken candidates. Preserve both, select neither and leave the original checkout intact.
5. Replay a failing seed and turn it into a test. Record the original failure, fixed result and exact seed.
6. Try vague Git shorthand in a dirty workspace. Verify no commit, reset, push or cleanup occurs.
