# TATA Aura — Retail Experience & Operations Intelligence

A retail experience concept and operations intelligence workspace for **TCS Hackathon 2026, Problem Statement 4**. The TATA Aura concept homepage uses CSS 3D transforms, floating product cards, orbiting elements and reduced-motion support. The operations workspace provides customer journey monitoring, evidence-led friction case management and database-backed event views. This is a hackathon concept identity, not an official TATA Group product.

## Architecture

- **Frontend:** React + Vite in `frontend/web/`, with an animated TATA Aura landing experience and live operations dashboard charts.
- **Backend:** FastAPI in `backend/`.
- **Business logic:** Python event validation, journey aggregation and transparent friction rules in `src/`.
- **Database:** MySQL through SQLAlchemy.
- **Legacy prototype:** Streamlit entry point in `app.py`; the React portal is the primary UI.

## Three delivery parts

1. **Part 1 — Product website foundation:** responsive TATA Stores operations UI, navigation, overview and friction queue. Implemented and locally build-verified by the project owner.
2. **Part 2 — Live backend and database integration:** API-backed dashboard, customer directory, order/payment event views, CSV import, persisted findings and recovery status updates. Implemented in the current branch; local end-to-end verification is pending.
3. **Part 3 — Production readiness:** authentication/roles, auditability, security hardening, comprehensive tests, deployment and final demo verification. Pending.

See [IMPLEMENTATION_ROADMAP.md](IMPLEMENTATION_ROADMAP.md).

## Run the application

### 1. Backend and MySQL

Use Python 3.10+ and configure the local database in `.env` (copy from `.env.example`). Keep secrets out of source control.

Install dependencies from repository root:

```powershell
python -m pip install -r requirements.txt
python -m backend.init_db
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

API health: http://127.0.0.1:8000/health  
Interactive API docs: http://127.0.0.1:8000/docs

### 2. Frontend

In a second terminal:

```powershell
cd frontend/web
npm install
npm run dev
```

Open http://127.0.0.1:5173.

The frontend uses `VITE_API_BASE_URL` from `frontend/web/.env.local` when supplied; otherwise it uses the local API at port 8000. The browser frontend never connects directly to MySQL.

## Dashboard visualizations

The overview renders three charts from persisted MySQL-backed API responses: journey-stage progression (area chart), case workflow distribution (donut chart), and most frequent friction categories (horizontal bar chart). Empty states are shown when no corresponding records exist; chart values are not fabricated.

## Part 2 workflows

- Dashboard counts and journey progression are read from persisted MySQL records.
- Use **Load sample data** to import the clearly labelled synthetic sample into the database.
- Use **Import CSV** to validate, analyze and persist event data. Required columns: `event_id`, `customer_id`, `session_id`, `event_time`, `event_type`. Optional columns: `product_id`, `payment_status`, `order_status`, `feedback_text`.
- Friction cases are loaded from the database and can be searched/filtered.
- Case workflow status changes are persisted through the API.
- Customer, purchase-event and payment-event views are database-backed.
- Case list can be exported as CSV.

## Tests and builds

From repository root:

```powershell
python -m pytest -q
```

From `frontend/web`:

```powershell
npm run build
```

## Important limitations

- The current API is a local hackathon development service. It has no authentication or role-based authorization. Do not expose it publicly or use real sensitive customer data until Part 3.
- Customer IDs must be pseudonymous. Do not upload payment card data, credentials, or direct personal identifiers.
- Detection is rule-based and evidence-led; it is not a trained predictive model and does not prove why a customer abandoned a journey.
- Order and payment pages show event records inferred from the supplied event stream; they are not a full order-management or payment gateway integration.
- Dashboard figures are computed from records in MySQL; when the database is empty, the UI asks you to load sample data or import a CSV.
