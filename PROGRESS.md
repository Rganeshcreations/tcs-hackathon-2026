# Project Progress — TATA Aura

## Current milestone

**TATA Aura experience and dashboard visualization update committed; full local verification and production-readiness work remain open.**

Project branch: `part-1/operations-web-ui`.

## Delivery status

| Part | Scope | Status |
|---|---|---|
| 1. Website foundation | Responsive React operations portal and initial navigation/dashboard/queue | Implemented; owner reports npm install/build and Vite HTTP 200 passed |
| 2. Live integration | React ↔ FastAPI ↔ MySQL, dashboard aggregates, customers, order/payment event views, persisted findings and recovery status, CSV import | Source implementation committed; local end-to-end verification pending |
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
- Replaced `datetime.utcnow()` defaults with a timezone-aware UTC clock normalized for MySQL DateTime columns.
- Added GitHub Actions CI with a MySQL service, backend tests and frontend production build. Workflow result still needs to be observed after GitHub runs it.

## Verification status

- Part 1 local checks were reported by the project owner: npm install passed, npm run build passed, Vite dev server running, HTTP 200.
- Part 2 files have been written and fetched through GitHub connector.
- **Not yet verified in the owner's environment:** Python dependency installation after adding python-multipart, FastAPI/MySQL health, sample persistence, CSV upload, API status updates, React browser network requests, and a new frontend production build.
- Existing tests include a MySQL-backed health/sample endpoint check; GET /analyze/sample compatibility is preserved.
- No claim of Part 2 runtime completion until the local checks pass.

## Next verification sequence

1. Run `python -m pip install -r requirements.txt`.
2. Run `python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000`.
3. In another terminal, run `Invoke-RestMethod http://127.0.0.1:8000/health`.
4. Run `python -m pytest -q` from repository root.
5. In frontend terminal, run `npm run build`, then `npm run dev`.
6. Open the UI, click **Load sample data**, and verify dashboard/customer/case records appear.
7. Change one case to In progress then Resolved; refresh and verify the state remains.
8. Test CSV import using the documented event schema.
9. After these checks, close Part 2 and begin Part 3.
