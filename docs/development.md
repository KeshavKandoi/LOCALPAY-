# Development

Install Python 3.13, uv, Node.js 22 for the Express receiver example, and Docker Compose. From the repository root:

```sh
uv sync --locked --project apps/api --python 3.13
uv sync --locked --project packages/cli --python 3.13
uv sync --locked --project examples/fastapi-integration --python 3.13
npm ci --prefix examples/node-integration
bash scripts/ci.sh
```

The CI script verifies the backend, CLI, and both example integrations in a disposable stack. API integration tests use PostgreSQL schemas with isolated migrations and a Celery worker where needed.

For a quicker check run `uv run --locked pytest -m 'not integration'` from `apps/api`. Run `ruff check`, `ruff format --check`, and `mypy` in the API project directory. Use Alembic for schema changes and verify migration, schema consistency, and rollback in disposable schemas. Keep dependency locks current.

To verify changes to the optional dashboard, install its dependencies and browser, then enable the browser phase.

```sh
npm ci --prefix apps/dashboard
npm exec --prefix apps/dashboard -- playwright install chromium
LOCALPAY_VERIFY_DASHBOARD=1 bash scripts/ci.sh
```
