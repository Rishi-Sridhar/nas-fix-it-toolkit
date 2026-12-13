# NAS Fix-It Toolkit

NAS Fix-It is an operator console for repeatable NAS maintenance. It shows current health, groups actions with their effect and risk, and records outcomes in a web interface and an Android client.

[Architecture and setup](docs/architecture.md) · [Synthetic dashboard demo](demo/index.html)

![Fix-It web showcase with synthetic maintenance actions](docs/images/web.png)

## What the project implements

- Read-only health and certificate checks.
- Review and confirmation for maintenance actions and container updates.
- Update tracking and operational event notifications through configured delivery channels.
- HTTPS sign-in and a separate Android operator interface.

## Try the action validator

Use Python 3.10 or newer. The reusable validator checks a JSON manifest for unique action IDs and explicit confirmation requirements for write actions.

```sh
python scripts/validate_actions.py examples/actions.json
```

The example only validates declarations. Wire your own maintenance procedures into the guarded executor during deployment. See [setup and troubleshooting](docs/architecture.md).

The preview images are browser renders of a synthetic showcase. [Mobile preview](docs/images/mobile.png) · [MIT license](LICENSE)

