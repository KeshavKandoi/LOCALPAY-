# Continuous integration

The [GitHub Actions workflow](../.github/workflows/verify.yml) installs locked dependencies, audits dependencies and Git history, verifies the headless stack, and runs the optional dashboard tests. It retains suite JSON, HTML, JUnit, and verification logs as workflow artifacts.

After [installing development dependencies](development.md), run the headless verification locally:

```sh
LOCALPAY_CI_API_PORT=8007 bash scripts/ci.sh
```

The script generates disposable credentials and creates a unique Compose project. It provisions a project and credential with the CLI, starts a pinned Express receiver, and checks duplicate webhook delivery against the receiver's processing count. It verifies CLI suite outcomes and removes its test volume and networks on exit.

Set `LOCALPAY_VERIFY_DASHBOARD=1` to add browser checks. Set `LOCALPAY_CI_DASHBOARD_PORT` if port 3000 is occupied. Set `LOCALPAY_EXTENDED_VERIFY=1` to include restart recovery and load measurement.
