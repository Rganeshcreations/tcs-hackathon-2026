# Backend API

FastAPI service for the TATA Stores commerce operations portal.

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

The UI is allowed only from the local Vite origins on port 5173. These endpoints are for local hackathon development; authentication and role authorization are Part 3 requirements. Do not expose this service to a public network with real customer data.
