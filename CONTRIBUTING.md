# Contributing to jstack

We welcome fixes, new spells, documentation, evaluations and examples from any domain. You can submit a small change directly. For a larger redesign, opening an issue first helps other contributors coordinate.

## Work from a fork

1. [Fork jstack](https://github.com/ege-dgny/jstack/fork) and clone your fork.
2. Create a focused branch with `git switch -c improve-csv-checks`.
3. Make your change and run the relevant checks from the repository root.
4. Commit and push to your fork. Open a pull request against `ege-dgny/jstack:main`. Link related issues and include evidence that shows the change works.

## Local checks

Use Python 3.9 or later and Git. The default test suite uses the Python standard library and temporary directories.

```sh
python3 -m unittest discover -s tests -v
python3 install.py --dry-run
python3 -m jstack --help
git diff --check
```

With Codex and Claude Code installed, run `JSTACK_HOST_TESTS=1 python3 -m unittest discover -s tests -v` to include discovery checks. The private research archive is optional. Contributors can run the full default suite without downloading any clips.

## Change a skill

- Edit the canonical `skills/<name>/SKILL.md`. Use a lowercase kebab-case name, matching frontmatter and a quoted one-line description. Keep instructions self-contained. The installer copies only SKILL.md.
- Describe when to use it, expected inputs, permitted effects, how to check the result and when to stop. Keep existing user work intact.
- For a new skill, add a row to [the catalog](docs/commands.md) and a Codex example to [the guide](docs/codex/README.md). Update the displayed skill count. The tests compare both tables with the actual skill folders.
- Try a realistic matching prompt and a near miss in a disposable project. Report what actually happened and any checks you could not run. [Example evaluations](docs/codex/results.md) show the level of detail that helps reviewers.

## Before submitting

Keep credentials, private logs, generated skill copies, local run databases and third-party media out of the diff. Use synthetic examples or material you have permission to share. Report sensitive issues [privately](SECURITY.md). Contributions are submitted under the project's [MIT License](LICENSE).
