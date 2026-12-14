---
name: adminpanel
description: "Add development-only controls to inspect and reset application state."
---

# adminpanel

Input — `<state>` and any supplied context. Work within the user's scope and available budget. Do not provision paid resources, discard work or publish externally without explicit authorization.

Identify the existing development build boundary and test fixtures. Expose the smallest requested state view and scoped scenario controls behind that boundary. Keep sensitive values out and restrict mutations to local fixtures.

Test inspect, apply and reset against known state. Build or inspect production output and verify both UI and control handlers are excluded. If isolation cannot be established, stop before adding mutation controls.

Separate observed results from unverified work. Include relevant revision and evidence when available, blockers and the next action.
