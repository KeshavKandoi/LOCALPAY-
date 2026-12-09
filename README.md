# LocalPay

LocalPay is an open-source, self-hosted payment simulator for developers and CI. Point your backend integration at LocalPay to exercise payment failures, duplicate webhooks, gateway outages, and capture or refund races with simulated money.

LocalPay is independent of Razorpay and implements a documented subset of its API. See the [compatibility matrix](docs/compatibility.md).

## Get started

From a checkout, with Docker Compose v2, uv, Python 3.12+, curl, and jq installed:

```sh
uv tool install ./packages/cli
localpay init
localpay up
localpay health
```

The API listens at `http://127.0.0.1:8000` by default. Create a project and test credentials with the CLI, then use HTTP Basic authentication on the gateway API. The terminal walkthrough takes you from an empty database to a captured payment and a JUnit report. [Quick start](docs/quick-start.md)

The default stack runs FastAPI, PostgreSQL, Redis, and Celery. Developers who want the optional browser tools can start them with `localpay up --dashboard`. [Installation](docs/installation.md) · [Architecture](docs/architecture.md)

## Test your integration

| Task | Guide |
| --- | --- |
| Create orders, simulate authorizations or failures, capture payments, and issue refunds | [Payments and refunds](docs/payments.md) |
| Register receivers, verify signatures, and replay archived events | [Webhooks](docs/webhooks.md) |
| Inject payment and delivery faults | [Chaos testing](docs/chaos.md) |
| Assert integration behavior and export JSON, HTML, or JUnit | [Reliability suites](docs/reliability.md) · [Reports](docs/reporting.md) |
| Automate provisioning and tests | [CLI](docs/cli.md) · [CI](docs/ci.md) |
| Run example receivers | [FastAPI and Express examples](examples/README.md) |

## Operate and contribute

Run LocalPay inside a trusted development or CI environment with test data. Keep the operator token private. Compose binds the API to loopback and isolates the datastores. [Operations](docs/operations.md) · [Security policy](SECURITY.md)

Use `bash scripts/ci.sh` to verify the backend and examples in an isolated stack. [Contributing](CONTRIBUTING.md) · [Development](docs/development.md) · [Troubleshooting](docs/troubleshooting.md) · [Changelog](CHANGELOG.md)

LocalPay is licensed under the [Apache License 2.0](LICENSE).
