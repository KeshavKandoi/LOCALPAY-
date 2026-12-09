# Chaos testing

Use a disposable project and an allowlisted receiver. Set `LOCALPAY_PROJECT_ID` to the project UUID. List cases and start a payment race from the terminal.

```sh
localpay scenarios list
localpay scenarios run payment.concurrent_capture
```

Payment scenarios cover concurrent captures and refunds, duplicate requests, interrupted transactions, ambiguous retries, and delayed authorization. Transaction scenarios retain the test order and observed results.

## Gateway outage and rate limiting

Start a bounded gateway fault with `localpay scenarios run payment.gateway_outage --requests 2` or `localpay scenarios run payment.rate_limit --requests 2`. Send that number of authenticated requests to a gateway route such as `GET /v1/orders` within two minutes. Each matching request consumes part of the project's budget.

Read the returned run ID and inspect `GET /localpay/admin/v1/projects/{project_id}/payment-chaos/runs/{run_id}` using the operator bearer token. Admin requests and CLI status checks preserve the gateway budget. A fully consumed budget records `succeeded` with `result.passed: true`. An expired budget records `failed` with the observed responses and unused count. Cancel an active run with `POST` to the same run URL followed by `/cancel`.

## Webhook delivery faults

Create a case by sending the following JSON to `POST /localpay/admin/v1/projects/{project_id}/webhook-scenarios` with the operator bearer token.

```json
{
  "name": "Retry after a simulated 500",
  "config": {
    "delay_ms": 1000,
    "duplicate_count": 3,
    "failure_mode": "http_500",
    "failure_attempts": 1,
    "retry_limit": 3
  }
}
```

Pass the returned scenario UUID, an enabled endpoint UUID, and archived event UUIDs from the same project to the CLI. [Receiver and event API](webhooks.md)

```sh
localpay scenarios run webhook.chaos --scenario-id SCENARIO_ID \
  --endpoint-id ENDPOINT_ID --event-id EVENT_ID
```

Inspect the run at `GET /localpay/admin/v1/projects/{project_id}/webhook-runs/{run_id}` and append `/deliveries` for the schedule and attempt counts. Use each delivery's ID with `GET /localpay/admin/v1/projects/{project_id}/webhook-deliveries/{delivery_id}/attempts` to inspect individual attempts. Deliberate transport failures receive synthetic error codes. Invalid signatures and duplicates retain the original event identity. A simulated worker interruption leaves a short lease that can expire and be recovered.
