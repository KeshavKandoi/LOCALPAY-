# Operating LocalPay

Run LocalPay in a trusted development, staging, or CI environment. Use synthetic payment data. Keep the API and optional dashboard on loopback or restrict access at a private proxy with TLS and access controls. The operator token can manage every project. Give integrations only their own project credentials. [Security policy](../SECURITY.md)

## Health and recovery

- Use `localpay health` for process liveness and PostgreSQL and Redis readiness. Use `docker compose ps --all` to check the worker, reliability worker, and scheduler independently.
- Use `docker compose logs api worker reliability-worker scheduler migrate` to investigate startup or job failures. Keep credentials and test payloads out of shared logs.
- Run one scheduler per stack. PostgreSQL holds the delivery schedule. Receivers should deduplicate by event ID because workers can redeliver after interruptions. Pin receiver origins to IPs reachable from the containers and update the allowlist when receiver addresses change. [Webhooks](webhooks.md)

## Back up and upgrade

Keep the database backup and its matching webhook encryption key in protected storage outside the checkout. Run database backups while PostgreSQL is healthy. In the following command, replace the destination with a new file in your backup directory.

```sh
umask 077
docker compose exec -T postgres pg_dump -U localpay -d localpay -Fc > /path/to/backups/localpay.dump
```

Verify the command succeeds and validate your backup by restoring it to a disposable, isolated database before depending on it. Keep the restored environment's receiver allowlist separate from active integrations.

Before updating a checkout, stop test traffic, back up the database, and review the changelog. Start the updated stack with `localpay up` to build the API and apply Alembic migrations. Check `localpay health`, confirm worker health, and run a smoke suite. Plan rollback around restoring the matching database snapshot and application version.
