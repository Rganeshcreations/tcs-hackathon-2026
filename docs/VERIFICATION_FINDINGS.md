# Verification Findings — Operations Web UI

**Date:** 2026-12-14
**Branch:** `part-1/operations-web-ui`
**Tested checkout:** `6a233ac` (the remote branch advanced after these checks)
**Purpose:** Record the actual local verification results and follow-up work for the Part 1 UI branch.

The first section below is a historical snapshot for checkout `6a233ac`. The latest local verification for checkout `80b0a9e` and the uncommitted changes is recorded afterward; re-check the branch before treating any snapshot as current.

## What Was Verified

Commands were run from the repository root unless noted otherwise.

| Command/check | Result | Evidence |
|---|---|---|
| `git fetch origin` | Passed | Fetched `origin/part-1/operations-web-ui`. |
| `git switch -c part-1/operations-web-ui origin/part-1/operations-web-ui` | Passed | Local branch tracks the remote feature branch. |
| `python -m pip install -r requirements.txt` | Passed | Dependencies were already installed. |
| `python -m pytest -q` | Passed with warnings | `11 passed, 4 warnings in 6.08s`. |
| `npm install` in `frontend/web/` | Passed with warning | 106 packages added initially; npm reported 0 vulnerabilities. Recharts 2.15.4 emitted a deprecation notice. |
| `npm run build` in `frontend/web/` | Passed with warning | Vite transformed 1,993 modules and produced the production build. |
| Vite dev server root request | Passed, limited check | `http://127.0.0.1:5173` returned HTTP 200. This is an HTTP response check, not a browser-based UI test. |
| FastAPI `/health` | Passed | Returned `ok,connected` from `http://127.0.0.1:8000/health`. |

No test failures or build errors were observed in these checks.

## Warnings and Follow-Up

### Frontend bundle size

Vite reported that the minified JavaScript bundle is larger than 500 kB:

```text
dist/assets/index-DkkMMIhS.js  579.26 kB │ gzip: 165.32 kB
```

Consider route/component-level lazy loading and reviewing Vite `manualChunks` configuration. Preserve the current behavior and verify the resulting build before changing the warning threshold.

### Recharts dependency notice

`npm install` reported that Recharts 2.15.4 is on an inactive major line and recommends Recharts 3. Evaluate the migration against the current chart components and test visual behavior before upgrading.

### Python deprecation warnings

The test run emitted four warnings in these categories:

- Starlette's `TestClient` warns about using `httpx` and recommends `httpx2`.
- FastAPI `@app.on_event("startup")` is deprecated in favor of lifespan handling.
- SQLAlchemy reports that `datetime.utcnow()` is deprecated and recommends timezone-aware UTC timestamps.

Update the backend lifecycle and timestamp defaults, and align the test client dependency with the installed Starlette version. Re-run the complete test suite afterward.

## Integration Gap — Planned Part 2

The current [README](../README.md) states that the React portal is not yet connected to FastAPI. Its overview values and case records are illustrative client-side data, and resolving a case only updates local React state. This is a known roadmap gap, not a failure of the Part 1 build:

- Add a frontend API client and environment-configured API base URL.
- Replace illustrative production-looking metrics and cases with API responses, or clearly label demo mode.
- Add loading, empty, API-error, and retry states.
- Persist case status changes through a backend endpoint; do not display success unless the API confirms it.
- Test API integration and refresh-persistent state.

The `/` HTTP 200 response and backend `/health` response do not verify that React calls the API or that end-to-end UI flows work. No browser-based interaction test was run.

## Local Generated Files

`npm install` and `npm run build` left these untracked local outputs:

- `frontend/web/node_modules/`
- `frontend/web/dist/`
- `frontend/web/package-lock.json`

They were not included in this findings update. Decide separately whether the lockfile should be tracked for reproducible installs; do not commit dependency caches or build output unless the repository intentionally requires them.

## Latest Local Re-verification

**Checked against:** branch `part-1/operations-web-ui`, source baseline `80b0a9e`, plus the source and documentation changes included in this verification update.

### Results

- `python -m pip install -r requirements.txt`: passed; requirements were already installed.
- `python -m compileall -q app.py backend frontend src tests`: passed.
- `python -m pytest -q tests/test_pipeline.py tests/test_frictions.py tests/test_utc_timestamps.py tests/test_api_schema.py`: **10 passed**. These selected tests do not connect to MySQL.
- `npm install` from `frontend/web/`: passed; npm reported 0 vulnerabilities.
- `npm run build` from `frontend/web/`: passed; 1,995 modules transformed. Vite still warns that the main bundle is 610.31 kB minified (171.63 kB gzip), above its 500 kB advisory.
- Browser checks passed for TATA Aura homepage rendering, animation and reduced-motion behavior, responsive widths at 320/390/768/1440 px, two dashboard charts, empty states, customer/order/payment views, sample action and case-status UI flow. Dashboard API responses were mocked, so no database persistence is claimed. No console or page errors were seen in the successful mocked flow.
- A final intercepted-request check recorded **0 API requests on the landing page** and **5 mocked API requests after entering the workspace**. This verifies deferred dashboard loading without contacting the backend or MySQL.
- One browser reload attempt returned `ERR_CONNECTION_REFUSED` because the temporary Vite server had already been stopped; restarting the server and repeating the check succeeded. Earlier UI attempts also needed locator/view-selection corrections; these were test-driver issues, not application failures.
- Full `python -m pytest -q`, FastAPI startup/API checks and MySQL CRUD/persistence were **not run**. The project tests and API lifespan connect to MySQL; this verification explicitly avoided a database connection without owner approval.

### Source Review and Findings

- Tables: `customers`, `sessions`, `journey_events`, `friction_findings`, `recovery_recommendations`; foreign keys connect customers→sessions→events/findings→recommendations. Unique external IDs/event IDs and finding signatures prevent common duplicates; indexes cover session/time, event type, customer and finding queries.
- MySQL DDL initialization uses `create_all()` and there is no Alembic migration history. This does not evolve an existing schema. Proposed plan: add a reviewed Alembic baseline and versioned revisions; review SQL and obtain approval before applying any migration to existing data.
- CORS is restricted to local Vite origins, but there is no authentication or authorization. This does not prevent direct API access; mutation endpoints must remain local-only until protected.
- SQLAlchemy query construction uses bound expressions; database-name interpolation is guarded by an alphanumeric/underscore allowlist. CSV ingestion enforces a 10 MiB limit and validates the event contract.
- Fixed pagination bounds (`limit` 1–250, `offset` non-negative) and completed UTC-naive defaults for MySQL `DATETIME` columns. Added tests for those contracts.
- Dependency installation, frontend production build and DB-independent tests pass. Bundle splitting and full MySQL/API tests remain outstanding.

### Changes Included in This Verification Update

- `frontend/web/src/App.jsx`: defer initial data fetch until user enters the workspace.
- `backend/main.py`: validate pagination bounds on findings and customer list routes.
- `backend/models.py`: use the shared UTC clock for every created/updated timestamp default.
- `tests/test_api_schema.py`, `tests/test_utc_timestamps.py`: DB-independent regression checks.
- Updated `README.md`, `PROGRESS.md`, `IMPLEMENTATION_ROADMAP.md`, this report and `backend/README.md` to reflect evidence and limitations.

The previously untracked `frontend/web/package-lock.json` is included with this requested update to make frontend dependency resolution reproducible. No `node_modules` or build output is included.

## Handoff Requests

For the next implementation/review pass:

1. Obtain owner approval before any local MySQL connection or write.
2. Run full database/API tests and verify persistence after approval.
3. Add a reviewed Alembic migration baseline before schema evolution.
4. Add authentication, role authorization and audit history before non-local deployment.
5. Split the frontend bundle, then rerun the production build.
6. Commit browser-level UI tests so mocked flow verification is repeatable.
