# Installation

Install Docker with Compose v2 and uv with Python 3.12 or newer. Run these commands from the LocalPay checkout.

```sh
uv tool install ./packages/cli
localpay init
localpay up
localpay health
```

Initialization creates an ignored `.env` with file mode `0600` and preserves an existing file. If you configure it manually, use [`.env.example`](../.env.example) as a reference and generate unique values for the PostgreSQL password, operator token, and webhook encryption key.

| Setting | Purpose |
| --- | --- |
| `LOCALPAY_POSTGRES_PASSWORD` | URL-safe password for PostgreSQL and the Compose connection string |
| `LOCALPAY_ADMIN_TOKEN` | 64-character lowercase hexadecimal token for operator APIs and CLI automation |
| `LOCALPAY_WEBHOOK_ENCRYPTION_KEY` | URL-safe base64 encoding of 32 random bytes, including padding |
| `LOCALPAY_API_PORT` | Host loopback API port, default 8000 |
| `LOCALPAY_WEBHOOK_TARGETS` | JSON map from approved receiver origins to pinned local IPs |
| `LOCALPAY_VERIFICATION_TOKEN` | Bearer credential shared with the optional application verification endpoint |
| `LOCALPAY_DASHBOARD_PORT` | Optional dashboard loopback port, default 3000 |
| `LOCALPAY_DASHBOARD_SECURE_COOKIE` | Set to `true` when serving the optional dashboard over HTTPS |

Use `docker compose ps --all` to inspect services and the one-shot migration. `localpay down` stops the stack and preserves the database volume. [Operations](operations.md)

## Optional browser tools

Run `localpay up --dashboard` (or `docker compose --profile dashboard up --build --detach --wait`) to start the dashboard. Visit `http://127.0.0.1:3000` and create a local account to use the UI. Operator-created projects are unowned until assigned to an account. [Account guide](accounts.md) · [API Workspace](api-workspace.md)

To stop only the dashboard, run `docker compose --profile dashboard stop dashboard`. Existing deployments can use the same Compose project and volume with the headless default.
