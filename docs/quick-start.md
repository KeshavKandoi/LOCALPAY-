# Quick start

From the repository root, start LocalPay using the [installation guide](installation.md). The commands below use curl and jq.

## Create a project and credential

```sh
export LOCALPAY_API_URL=http://127.0.0.1:8000
LOCALPAY_PROJECT_ID="$(localpay projects create demo 'Demo integration' | jq -er '.id')"
export LOCALPAY_PROJECT_ID

credential="$(localpay credentials issue 'Local integration')"
LOCALPAY_KEY_ID="$(printf '%s' "$credential" | jq -er '.key_id')"
LOCALPAY_KEY_SECRET="$(printf '%s' "$credential" | jq -er '.secret')"
unset credential
```

Use a unique slug for each new project. To reuse a project, get its ID with `localpay projects list`. Issuance returns the secret once. Keep it in your test environment's secret store if you need it again. Avoid shell tracing when handling credentials.

## Create an order and capture a simulated payment

```sh
gateway() {
  curl -fsS -u "$LOCALPAY_KEY_ID:$LOCALPAY_KEY_SECRET" \
    -H 'Content-Type: application/json' "$@"
}

order_id="$(gateway "$LOCALPAY_API_URL/v1/orders" \
  -d '{"amount":600,"currency":"INR","receipt":"quick-start"}' | jq -er '.id')"

payment_id="$(gateway "$LOCALPAY_API_URL/localpay/v1/simulations/payments" \
  -d "$(jq -nc --arg id "$order_id" '{order_id:$id,method:"upi",scenario:"payment.success"}')" \
  | jq -er '.id')"

gateway "$LOCALPAY_API_URL/v1/payments/$payment_id/capture" \
  -d '{"amount":600,"currency":"INR"}' | jq -e 'select(.status == "captured")'
```

The amount is 600 paise (INR 6.00). Set your test integration's gateway base URL to `LOCALPAY_API_URL` and use the issued project credentials. [Payments and refunds](payments.md)

## Run a reliability suite

```sh
run="$(localpay test run --file examples/concurrent-capture.yaml)"
run_id="$(printf '%s' "$run" | jq -er '.id')"
localpay test report "$run_id" --format junit --output localpay-report.xml
```

`localpay test run` prints the run ID and status even when a suite fails or times out. Use that ID to retrieve its report after the run finishes. Choose a fresh output filename on each export. [Reliability suites](reliability.md) · [CLI exit codes](cli.md)
