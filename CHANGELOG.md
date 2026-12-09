# Changelog

## Unreleased

- Start LocalPay without the dashboard by default. Enable the browser tools with `localpay up --dashboard`.
- Provision projects and issue, list, rotate, or revoke test credentials from the CLI.
- Verify headless onboarding in CI and run the optional browser checks separately.
- Update the optional dashboard's locked tooling dependencies to address security advisories.

## 0.1.0

- Added a self-hosted Docker Compose stack with PostgreSQL migrations, Redis, Celery, FastAPI, and a Next.js dashboard.
- Added isolated projects, test credentials, rotation, revocation, and audit history.
- Added core Razorpay-compatible orders, payment retrieval and capture, refund operations, and deterministic payment controls.
- Added immutable signed webhook events, bounded asynchronous retries, crash recovery, and payment and webhook chaos cases.
- Added YAML and JSON reliability suites, protected application-side assertions, and JSON, HTML, and JUnit exports.
- Added the installable CLI and working FastAPI and Express examples.
- Added a disposable CI workflow, dependency and secret scans, restart tests, and a recorded local load run.
- Licensed original LocalPay code under Apache 2.0.
