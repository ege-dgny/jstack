# Reference comparison

Local shallow clones are independent Git repositories. [Manifest](sources.json) records their origins and full commit IDs. These are design references only. No upstream installers, hooks or agent instructions are enabled by jstack.

| Snapshot | Observed design | Decision for jstack |
|---|---|---|
| [gstack](https://github.com/garrytan/gstack/tree/48c50b7acc02a3e524ba11b6b1266d9809290f34) | Separate review, QA, report-only QA and ship skills. Shipping combines tests, review, version changes and remote actions. | Keep verification callable independently. Default shipping to a local readiness report. |
| [pstack inside cursor/plugins](https://github.com/cursor/plugins/tree/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack) | A mode selects playbooks. Swarm consolidates worker reports. Arena compares alternative solutions and can combine strengths. | Route by intent. Split independent work in swarm and compare solutions to the same problem in battle. Rerun tests after combining candidates. |
| [ECC](https://github.com/affaan-m/ECC/tree/4adeee6732a12d1540f49a4d50a38ce8c97f9a53) | Shared skills coexist with platform-specific hooks and discovery directories. Verification covers build through diff review. Continuous learning tracks project-specific patterns. | Maintain a single skill source, expose explicit checkpoints and make saving a reusable workflow deliberate. |

## Local reading paths

- gstack — start with `review/SKILL.md`, `qa/SKILL.md`, `qa-only/SKILL.md` and `ship/SKILL.md`.
- cursor-plugins — compare `pstack/skills/poteto-mode`, `pstack/skills/swarm` and `pstack/skills/arena`.
- ECC — inspect `skills/verification-loop`, `skills/continuous-learning-v2`, `.agents/skills` and `hooks/codex-hooks.json`.

The same words can mean different things across stacks. In particular, pstack already defines swarm and unslop. The installer checks for project directory collisions. Use `--prefix jstack-` to keep both sets of commands.
