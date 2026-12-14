# Project Progress

## Overall status

**Phase:** Full MVP, FastAPI backend, MySQL integration, and verification completed.
**Challenge:** Problem Statement 4 — AI-Powered Customer Journey Friction Detection and Recovery Assistant.  
**Domain:** Retail / E-commerce.  
**Hackathon duration:** 3 hours; 3 Python-comfortable members; internet available.

## Implemented application

- `app.py`: Streamlit entry point.
- `frontend/app.py`: dashboard with KPI cards, source selection, journey-stage chart, friction overview, findings/evidence, and data-quality report.
- `backend/main.py`: FastAPI application and analysis/health endpoints.
- `backend/config.py`: local environment configuration through `python-dotenv`.
- `backend/database.py`: SQLAlchemy MySQL engine and database/session management.
- `backend/models.py`: customer, session, event, friction, and recovery database models.
- `backend/services.py`: CSV analysis and safe MySQL persistence.
- `backend/init_db.py`: non-destructive database/table initialization script.
- `src/data_pipeline.py`: required-column validation, timestamp normalization, invalid-row reporting, and journey-stage summary.
- `src/friction_engine.py`: payment-failure, cart-abandonment, delivery-delay, and negative-feedback rules.
- `src/recovery.py`: deterministic recovery suggestions mapped to friction types.
- `data/sample_events.csv`: clearly synthetic demo events.
- `tests/test_pipeline.py`, `tests/test_frictions.py`, `tests/test_database.py`, `tests/test_api.py`: focused pipeline, rule, database, CRUD, and API tests.
- `requirements.txt`: runtime, database, API, frontend, and test dependencies.
- `.gitignore`: excludes `.env`, Python environments, caches, and generated files.

## Verified MVP behavior

1. Loads the included synthetic CSV and accepts CSV uploads.
2. Validates required event fields and timestamps; reports rejected rows.
3. Summarizes distinct sessions reaching product, cart, checkout, and purchase stages.
4. Detects explicit payment-failure signals and counts affected sessions rather than duplicate findings.
5. Detects cart-add sessions without a recorded purchase-completion event.
6. Detects delivery-delay/status uncertainty and negative feedback/support concerns.
7. Displays supporting evidence, limitations, and a suggested recovery action.
8. Uses FastAPI for sample/upload analysis and MySQL persistence.
9. Uses Streamlit for the dashboard and provides a clearly labelled local fallback if the backend/database is unavailable.

## MySQL verification

- MySQL 80 service: Running.
- Server: `localhost:3306`.
- Database: `customer_journey_db`.
- SQLAlchemy and PyMySQL connection: Successful.
- Safe initialization: Successful.
- `.env`: Present locally and excluded by Git.
- Tables verified:
  - `customers`
  - `sessions`
  - `journey_events`
  - `friction_findings`
  - `recovery_recommendations`
- Existing database/table records were not dropped or deleted.
- Safe UUID-based customer insert/read/update/delete test: Passed.

## Verification results

- `python -m compileall -q app.py backend frontend src tests`: Passed.
- `python -m pytest -v`: 11 tests passed.
- FastAPI `/health`: `ok, connected`.
- Sample analysis endpoint: 17 rows accepted and findings returned.
- CSV upload endpoint: 17 rows accepted and findings returned.
- Streamlit health endpoint: HTTP 200.
- Backend and frontend servers were stopped after verification.

## Known warnings

- FastAPI startup currently uses the deprecated `on_event("startup")` form.
- SQLAlchemy model defaults use `datetime.utcnow()` and trigger deprecation warnings.
- Automated visual interaction with Streamlit was not performed.
- External organizer restrictions and judging requirements remain to be confirmed.

## Important limitations

- Detection is rule-based; no trained ML model is claimed.
- Cart abandonment is a session-level signal only. It does not prove why a customer left or rule out a later purchase.
- The sample data is synthetic and must be labelled as such in demonstrations.
- Delivery and feedback detections depend on the event names, order status, or feedback text available in the supplied dataset.
- Payment, delivery, and feedback signals do not establish causal reasons.
- Organizer restrictions, rubric, deployment, and submission requirements remain to be confirmed.

## Next actions

1. Replace FastAPI startup events and timezone helpers to remove deprecation warnings.
2. Add a real Streamlit browser interaction test.
3. Add authorization before exposing customer update/delete APIs publicly.
4. Confirm actual team member names and organizer-specific rules.
5. Run the application with the local `.env` and rehearse the demo.
