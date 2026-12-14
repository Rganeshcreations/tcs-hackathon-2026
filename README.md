# Northstar Commerce — Customer Operations Portal

A commerce operations workspace for **TCS Hackathon 2026, Problem Statement 4**. The product is designed as a conventional retail operations website: store performance, customer journeys, issue management, orders, payments and reporting. Customer-journey analysis is a capability inside the product, not the product's visual identity.

## Product architecture

- **Frontend:** React + Vite web application in `frontend/web/`.
- **Backend:** FastAPI in `backend/`.
- **Business logic:** Python event pipeline, friction rules and recovery mapping in `src/`.
- **Database:** MySQL through SQLAlchemy.
- **Legacy prototype:** Streamlit entry point in `app.py`; the new React portal is the intended primary UI.

## Implementation roadmap

The work is divided into three controlled parts. See [IMPLEMENTATION_ROADMAP.md](IMPLEMENTATION_ROADMAP.md).

1. **Part 1 — Product website foundation:** responsive commerce operations UI, navigation, overview, issue queue and interaction shell.
2. **Part 2 — Backend and database integration:** connect the React UI to FastAPI and MySQL; implement real customer, order, payment, journey and issue data flows.
3. **Part 3 — Production readiness:** access control, validation, auditability, error handling, automated tests, deployment configuration and final demo verification.

## Part 1 — run the web frontend

Requirements: Node.js 20+ and npm.

```powershell
cd frontend/web
npm install
npm run dev
```

Open http://127.0.0.1:5173.

**Part 1 data notice:** the overview metrics, chart and case records are illustrative browser-side demo data. The resolve interaction only updates local React state. It does not write to MySQL.

## Backend and MySQL

Python 3.10+ is recommended. Create and activate a virtual environment, then install dependencies from the repository root:

```powershell
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and configure your local MySQL connection. Never commit `.env` or share database credentials.

Initialize missing database objects:

```powershell
python -m backend.init_db
```

Start the API:

```powershell
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

API health: http://127.0.0.1:8000/health  
Interactive API docs: http://127.0.0.1:8000/docs

The React frontend is not yet connected to the API; that is Part 2.

## Existing Streamlit prototype

The original Python dashboard remains available while the React portal is developed:

```powershell
streamlit run app.py
```

## Data contract

Required event columns:
- `event_id`
- `customer_id` (pseudonymous identifiers only)
- `session_id`
- `event_time` (parseable timestamp)
- `event_type`

Optional columns:
- `product_id`
- `payment_status`
- `order_status`
- `feedback_text`

## Tests

```powershell
python -m pytest -q
```

For frontend production compilation:

```powershell
cd frontend/web
npm run build
```

## Collaboration and safety

- Project owner: requirements, scope and final approval.
- ChatGPT: architecture, scoped implementation and evidence-based review.
- Copilot: local VS Code implementation and test execution.
- GitHub: shared source of truth and asynchronous handoff.

Do not expose the unauthenticated API publicly. Add authentication and authorization before production use. Never commit secrets or real customer personal data.
