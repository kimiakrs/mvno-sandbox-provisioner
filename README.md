# MVNO Sandbox Provisioner

LAB-03 explores how two developers can test the same fictional subscriber independently on one Docker host. The planned Python CLI will turn approved YAML templates into short-lived environments managed by Terraform.

**Current status** · The CLI supports help and version checks. Creating, listing and destroying environments are planned. No command below starts containers.

## Run the CLI

Use a regular developer account with Python 3.10+, venv, pip, Git and GNU Make. Run these commands from the repository root.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
sandboxctl --help
sandboxctl --version
make check
```

Without Make, run the three Python commands in the [Makefile](Makefile) directly. Docker Engine is needed for M02 and Terraform for M03.

## Roadmap

- M00–M01 · [Acceptance criteria](docs/requirements.md), [architecture and VM budget](docs/architecture.md), packaging and tests
- M02–M04 · Manual Docker isolation, Terraform state and YAML validation
- M05–M07 · CLI lifecycle, SQLite inventory, quotas and expiry
- M08–M10 · Mock billing and SIM services, recovery and end-to-end testing
- M11–M13 · CI, monitoring and optional local diagnostics

See the [milestones](https://github.com/kimiakrs/mvno-sandbox-provisioner/milestones) and [contribution guide](CONTRIBUTING.md).
