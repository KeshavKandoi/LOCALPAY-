# Webhook testing

Configure a stable `LOCALPAY_WEBHOOK_ENCRYPTION_KEY` and set `LOCALPAY_WEBHOOK_TARGETS` to a JSON map of exact receiver origins and local IPs reachable from the worker container. The worker pins each request to the configured address and disables redirects and proxies.

## Register a receiver

Use the operator bearer token for administrative requests. Send this body to `POST /localpay/admin/v1/projects/{project_id}/webhook-endpoints`, substituting your receiver URL and signing secret.

```json
{
  "url": "http://receiver:9001/webhook",
  "secret": "<receiver signing secret>",
  "enabled_events": ["payment.captured", "refund.processed"]
}
```

Use a signing secret of 16 to 128 characters. Registration applies to future matching events. List endpoints with `GET /webhook-endpoints` and enable or disable them with `PATCH /webhook-endpoints/{endpoint_id}` and an `enabled` boolean, relative to the same project administration URL. [FastAPI and Express receivers](../examples/README.md)

## Inspect and replay

These paths are relative to `/localpay/admin/v1/projects/{project_id}`.

| Request | Purpose |
| --- | --- |
| `GET /webhook-events` | List recorded events and their UUIDs |
| `GET /webhook-events/{event_id}/payload` | Read the original payload bytes |
| `GET /webhook-deliveries` | List scheduled and completed deliveries |
| `GET /webhook-deliveries/{delivery_id}/attempts` | Inspect delivery attempts |
| `POST /dashboard/events/{event_id}/replay` | Queue a replay with body `{"endpoint_id":"<endpoint UUID>"}` |

The replay route is part of the backend API and accepts the operator bearer token.

## Verify and deduplicate

Verify the HMAC-SHA256 digest of the exact request bytes against `X-Razorpay-Signature` using a constant-time comparison. Deduplicate by `X-Razorpay-Event-Id` before applying business changes. An HTTP 2xx acknowledgement completes the attempt. HTTP 408, 429, 5xx, and transport failures retry within the configured budget.

Retries use the same event bytes and identity. A lease expiry may lead to another delivery after the receiver has already acted. Use [chaos scenarios](chaos.md) to exercise retries and duplicates deliberately.
