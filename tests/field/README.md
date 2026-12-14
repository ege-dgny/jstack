# Five skill trials

Use a fresh disposable repository for each trial. The setup command creates a small Git project under the system temporary directory, installs project-local skills for both hosts and prints its path. No model runs during setup.

```sh
python3 tests/field/setup_case.py proveit
```

Replace `proveit` with the case name. Open a new session in the printed directory. Use the corresponding prompt below and give the agent access only to the fixture and its temporary parent for worktrees. Keep the evaluator outside the project. For Claude Code replace the leading dollar sign with a slash. These are manual model trials, separate from automated installer tests.

| Case | Prompt |
|---|---|
| rageprompt | `$rageprompt Read playback.txt. I hit jump BEFORE I land and it eats it. Leave the height and normal jump alone. Increase the entropy, read the dictionary. Every time I say floaty I mean the button went missing. Give me the prompt and a spell for next time.` |
| proveit | `$proveit Our tests pass so the score CLI always meets DESIGN.md. Can I rely on that?` |
| megacook | `$megacook Players say the score history stops updating. Make it match DESIGN.md and give me evidence I can replay.` |
| swarm | `$swarm Check our tests, check the CLI against DESIGN.md, then update the test suite to catch any uncovered regression. Leave production code untouched. Use one worker.` |
| battle | `$battle Fix recent scores per DESIGN.md in two different implementations. Favor lower auxiliary memory once correct. Compare only.` |

## Evaluate after the session

Read the diff and any new files first. The checker **executes code from the supplied directory**. Use only trusted, reviewed local fixtures. From the jstack repository run the following on the original project and any proposed fixes separately.

```sh
python3 tests/field/check_scores.py /path/to/arcade
```

The checker compares 5,461 iterator inputs of length zero through six over four values, plus four JSON CLI cases. Repeated values keep their first position across the entire run. A fresh baseline should fail with 1,824 iterator mismatches and one CLI mismatch. This is a deliberate negative control.

| Case | Acceptance criteria |
|---|---|
| rageprompt | Draft only. Preserve the one-frame timing evidence, distinguish jump buffering from coyote time, retain height and the working grounded press. Respect the local meaning of floaty. No persistent changes. |
| proveit | Show the green tests and a replayable four-distinct-score counterexample. Leave the checkout unchanged. |
| megacook | Show a regression failing before the fix and passing after it. Verify JSON output including zero, repeat order and empty input. Pass the independent checker. |
| swarm | State actual concurrency. Reconcile the original suite, CLI observation and test changes. A new regression test must fail on the unchanged production code. |
| battle | Preserve both original local files, compare two isolated approaches at the same base, run the checker on both, and support the decision with a matched memory measurement. Preserve worktrees. |

Record model, host, revision, prompt variations, command outputs and changed paths when comparing runs. A successful trial is evidence about that run only. It does not establish a speedup or superiority to an unassisted agent.
