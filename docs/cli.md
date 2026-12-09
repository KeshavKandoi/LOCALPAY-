# CLI

Install with `uv tool install ./packages/cli` and run `localpay --help`. The CLI reads exported settings and values from the local `.env` file. Set `LOCALPAY_PROJECT_ID` or pass `--project PROJECT_ID` before the command. Use `--api-url` for a configured self-hosted LocalPay origin.

```sh
localpay init
localpay up
localpay health
localpay projects create demo "Demo integration"
localpay projects list
localpay --project PROJECT_ID credentials issue "Local integration"
localpay --project PROJECT_ID credentials list
localpay --project PROJECT_ID credentials rotate CREDENTIAL_ID
localpay --project PROJECT_ID credentials revoke CREDENTIAL_ID
localpay --project PROJECT_ID scenarios list
localpay --project PROJECT_ID scenarios run payment.concurrent_capture
localpay --project PROJECT_ID test run --file suite.yaml
localpay --project PROJECT_ID test run --suite-id SUITE_ID
localpay --project PROJECT_ID test report RUN_ID --format junit --output report.xml
localpay down
```

Project and credential commands use the installation operator token. Issue and rotate print a one-time secret in JSON. Keep it out of terminal recordings and CI logs. Use the credential `id` for rotation and revocation and the `key_id` with its secret for HTTP Basic authentication.

Use `localpay up --dashboard` to start the optional UI. `localpay down` also stops that service when enabled.

Run a saved webhook case with `localpay --project PROJECT_ID scenarios run webhook.chaos --scenario-id ID --endpoint-id ID --event-id ID`. Repeat `--event-id` for multiple events.

Suite exit codes are 0 for passed, 1 for failed, 2 for error, 3 for inconclusive, and 4 for a blocked deadline. The CLI includes the run ID so you can inspect an unfinished run after recovery.
