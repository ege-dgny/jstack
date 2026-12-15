# Security

[Report a vulnerability privately on GitHub](https://github.com/ege-dgny/jstack/security/advisories/new). Include the affected revision, host, operating system, expected behavior and a minimal reproduction with synthetic data. Remove credentials and private project content. Avoid publishing sensitive details in an issue or pull request.

## Before running jstack

- Inspect the skill instructions and preview installation with `python3 install.py --dry-run`. Review custom or third-party skills before activating them. Keep normal host approval checks enabled.
- Treat command plans and the project code they invoke as executable code. The optional runner inherits local permissions, environment variables and network access. Its worker and time budgets do not isolate commands.
- Use a disposable environment with minimal credentials for unfamiliar projects. Keep `.jstack/` private and excluded from Git. Review logs, handoffs and claim tickets before sharing any output.
