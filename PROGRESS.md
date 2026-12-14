# Project Progress — TATA Aura

## Current milestone

**TATA Aura frontend and backend source are implemented; database-backed verification and production readiness remain open.**

Project branch: `part-1/operations-web-ui`. Latest pulled commit at verification start: `80b0a9e`.

## Delivery status

| Part | Scope | Status |
|---|---|---|
| 1. Website foundation | Responsive React portal and TATA Aura concept homepage | Implemented; npm build and browser checks passed. Bundle-size warning remains. |
| 2. Live integration | React ↔ FastAPI ↔ MySQL, dashboard aggregates, customer/order/payment views, persisted findings/status, CSV import | Source implementation present. UI behavior was exercised with mocked API responses; real API/MySQL integration is not verified in this pass. |
| 3. Production readiness | Authentication/roles, audit history, security hardening, comprehensive tests, deployment and demo rehearsal | Partially open; CI workflow added, lifespan and UTC defaults improved; authentication, audit trail, migrations and deployment remain outstanding |

## Part 2 implementation

### Backend
- `backend/main.py`: CORS for local Vite origins; health; sample preview and persistence; CSV upload; dashboard summary; findings query; status update; customers; journey summary; purchase and payment event views.
- `backend/services.py`: event/customer/session persistence, idempotent finding creation, conflict checks for event/session ownership, and updates to existing event attributes.
- `backend/database.py`: configured database name used during database creation and identifier validation.
- `requirements.txt`: includes `python-multipart` for FastAPI file uploads.
- `backend/README.md`: API endpoint reference and local run instructions.

### Frontend
- `frontend/web/src/api.js`: centralized API client.
- `frontend/web/src/App.jsx`: TATA Stores branding and live API-driven dashboard, queue, customers, orders and payments; sample load, CSV upload, persisted case workflow status, CSV export, loading/error/empty states.
- `frontend/web/src/styles.css`: TATA Stores visual identity and connected-data states.
- `frontend/web/.env.example`: public API base URL setting only.
- `frontend/web/README.md`: frontend/backend startup instructions.

## API contract

- `GET /health`
- `GET /dashboard/summary`
- `GET /findings?search=&priority=&status=&limit=&offset=`
- `PATCH /findings/{finding_id}/status` with `{"status":"proposed|in_progress|resolved|dismissed"}`
- `GET /customers?search=&limit=&offset=`
- `GET /journeys/summary`
- `GET /operations/orders`
- `GET /operations/payments`
- `GET /analyze/sample` (non-persisting preview)
- `POST /analyze/sample` (persist labelled sample)
- `POST /analyze/upload` (CSV, maximum 10 MB)

## Data and safety boundaries

- UI data is sourced from MySQL through FastAPI; no direct browser-to-MySQL connection.
- Sample data is explicitly labelled synthetic.
- Customer identifiers are external/pseudonymous IDs.
- Orders and payments are event-stream views, not integrations with a commerce order-management system or payment gateway.
- Friction detection remains transparent rules, not an ML model.
- API is unauthenticated. Keep bound to localhost; authentication and role authorization are required in Part 3.
- Do not upload payment card data, credentials, or direct personal identifiers.

## Latest design and engineering updates

- Added `frontend/web/src/StorefrontHome.jsx` with TATA Aura storytelling homepage, animated 3D CSS retail object, floating glass cards, orbit rings, responsive sections and reduced-motion support.
- Updated the React portal branding and added a journey progression area chart, case status donut chart and friction-category horizontal bar chart. All chart series derive from API data.
- Updated page metadata and ignored `node_modules/` and Vite `dist/` outputs.
- Replaced deprecated FastAPI startup event with lifespan initialization.
- Completed UTC-naive default handling for MySQL `DATETIME` columns; added a DB-independent test covering model defaults.
- Bounded API list pagination (`limit` 1–250 and `offset` >= 0).
- Deferred dashboard API loading until the user enters the workspace, avoiding unnecessary background API requests on the landing page.
- Added GitHub Actions CI with a MySQL service, backend tests and frontend production build. Workflow result still needs to be observed after GitHub runs it.

## Verification status

- `python -m pip install -r requirements.txt`: passed (dependencies already installed).
- `python -m compileall -q app.py backend frontend src tests`: passed.
- DB-independent pytest selection (`tests/test_pipeline.py`, `tests/test_frictions.py`, `tests/test_utc_timestamps.py`, `tests/test_api_schema.py`): **10 passed**.
- `npm install` in `frontend/web/`: passed; npm reported 0 vulnerabilities.
- `npm run build` in `frontend/web/`: passed; Vite reports a 610.31 kB minified JavaScript chunk (171.63 kB gzip), above its 500 kB advisory threshold.
- Browser verification: homepage brand/rendering, 3D CSS animation, reduced-motion preference, desktop/tablet/mobile widths, dashboard charts, empty state, customer/orders/payment views and mocked sample/status interactions were exercised. No browser console/page errors were observed in the successful mocked flow.
- All API data in browser workflow checks was mocked. They do not prove backend integration or persistence.
- **Not run:** full `python -m pytest -q`, backend startup, API calls, or MySQL health/CRUD/persistence. Tests and backend lifespan connect to MySQL; the owner explicitly requires approval before any such connection.
- No migration history is present. `Base.metadata.create_all()` is not a schema migration mechanism.

## Next verification sequence

1. Obtain explicit owner approval for the local MySQL connection and test-data writes.
2. With approval, run the database/API tests and verify sample ingestion, upload, CRUD, and persisted case status.
3. Decide and review an Alembic baseline/migration plan before applying schema changes to an existing database.
4. Add authentication and authorization before any non-local deployment.
5. Address the Vite bundle-size warning and add automated browser tests.
6. Observe the GitHub Actions CI result for the latest branch revision.
