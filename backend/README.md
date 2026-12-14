# Backend API

FastAPI service for the TATA Aura retail experience and commerce operations portal.

## Start

From repository root:

```powershell
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

API docs: http://127.0.0.1:8000/docs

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

The UI is allowed only from the local Vite origins on port 5173. FastAPI database initialization uses the application lifespan. Timestamp defaults use UTC. These endpoints remain unauthenticated in this branch; keep the service bound to localhost and do not expose it publicly with real customer data. Authentication, role authorization, audit history and versioned migrations remain required before production. Do not expose this service to a public network with real customer data.
