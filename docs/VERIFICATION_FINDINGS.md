# Verification Findings — Operations Web UI

**Date:** 2026-12-14
**Branch:** `part-1/operations-web-ui`
**Tested checkout:** `6a233ac` (the remote branch advanced after these checks)
**Purpose:** Record the actual local verification results and follow-up work for the Part 1 UI branch.

This report is a verification snapshot for the tested checkout above. Re-check the current branch before treating the integration notes or warnings as unresolved.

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

## Handoff Requests

For the next implementation/review pass:

1. Address the Python deprecation warnings without changing API behavior.
2. Reduce or split the frontend bundle and inspect the resulting build output.
3. Decide and document the Recharts upgrade path.
4. Implement the Part 2 React-to-FastAPI integration with visible failure states and persisted updates.
5. Add browser-level tests for the critical user flows; retain separate API and unit tests.
