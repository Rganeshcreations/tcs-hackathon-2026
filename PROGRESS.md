# Project Progress

## Overall status

**Phase:** First MVP vertical slice implemented in GitHub; local verification pending.  
**Challenge:** Problem Statement 4 — AI-Powered Customer Journey Friction Detection and Recovery Assistant.  
**Domain:** Retail / E-commerce.  
**Hackathon duration:** 3 hours; 3 Python-comfortable members; internet available.

## Implemented files

- `app.py`: Streamlit dashboard with KPI cards, journey-stage chart, friction overview, findings/evidence, and data-quality report.
- `src/data_pipeline.py`: required-column validation, timestamp normalization, invalid-row reporting, and journey-stage summary.
- `src/friction_engine.py`: explicit payment-failure and session-level cart-abandonment rules.
- `src/recovery.py`: deterministic recovery suggestions mapped to friction types.
- `data/sample_events.csv`: clearly synthetic demo events.
- `tests/test_pipeline.py`, `tests/test_frictions.py`: focused tests.
- `requirements.txt`: runtime and test dependencies.
- `.gitignore`: Python environment and generated-file exclusions.

## Current MVP behavior

1. Loads the included synthetic CSV by default or accepts a CSV upload.
2. Validates required event fields and timestamps; reports rejected rows.
3. Summarizes distinct sessions reaching product, cart, checkout, and purchase stages.
4. Detects explicit payment-failure signals.
5. Detects cart-add sessions without a recorded purchase-completion event.
6. Displays supporting evidence, limitations, and a suggested recovery action.

## Important limitations

- Detection is rule-based; no trained ML model is claimed.
- Cart abandonment is a session-level signal only. It does not prove why a customer left or rule out a later purchase.
- The sample data is synthetic and must be labelled as such in demonstrations.
- Delivery, product-information, recommendation, and feedback friction are not yet implemented.
- Local test execution and manual Streamlit launch have not yet been verified by the project team.
- Organizer restrictions, rubric, deployment, and submission requirements remain to be confirmed.

## Next actions

1. Pull the latest `main` branch into the local VS Code workspace.
2. Run `python -m pip install -r requirements.txt`.
3. Run `python -m pytest -q` and `python -m compileall -q app.py src tests`.
4. Run `streamlit run app.py` and inspect the dashboard.
5. Report exact results and fix any failures before adding stretch features.
6. Confirm actual member names and organizer-specific rules.
