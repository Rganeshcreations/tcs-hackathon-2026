# Backend API

FastAPI service for the TATA Aura retail experience and commerce operations portal.

## Start

From repository root:

```powershell
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

API docs: http://127.0.0.1:8000/docs

**Database approval gate:** starting the API runs the FastAPI lifespan initializer, which calls `Base.metadata.create_all()` and connects to the configured MySQL database. Do not start it or run `python -m backend.init_db` until the owner explicitly approves a local MySQL connection.

## Main endpoints

- `GET /health` — database readiness.
- `GET /dashboard/summary` — persisted session, customer, order, issue and journey metrics.
- `GET /findings` — persisted friction cases with filters and pagination.
- `PATCH /findings/{id}/status` — persist a recovery workflow status.
- `GET /customers` — customer directory using pseudonymous external IDs.
- `GET /journeys/summary` — journey stage counts.
- `GET /operations/orders` — purchase events recorded in the event stream.
- `GET /operations/payments` — payment-related events.
- `POST /analyze/sample` — process and persist the labelled synthetic sample.
- `POST /analyze/upload` — validate, analyze and persist a CSV upload (10 MB limit).

List endpoints bound pagination to `limit=1..250` and `offset>=0`. CSV uploads are limited to 10 MiB and checked against the event data contract.

## Database and migrations

Configuration is loaded from the repository-local `.env` using `python-dotenv`; keep this file out of Git. SQLAlchemy models define customers, sessions, journey events, findings and recovery recommendations with foreign keys, uniqueness constraints and query indexes.

There is no Alembic migration environment or schema-version history. `create_all()` creates missing tables but does not migrate existing tables. Before changing an existing schema, add a reviewed Alembic baseline and revisions; do not auto-apply generated changes or delete existing data.

## Security status

CORS allows only the configured local Vite origins. This is not authentication or authorization: API routes, including sample/CSV writes and recovery-status mutation, are unauthenticated. Keep the service bound to `127.0.0.1`; do not expose it publicly or use sensitive customer data. Authentication, role authorization and audit history are required before non-local deployment.

Latest no-database checks cover Python compilation, database-independent unit tests and the OpenAPI pagination schema. The full database/API test suite and persistence are **not verified** until local MySQL access is explicitly approved.
