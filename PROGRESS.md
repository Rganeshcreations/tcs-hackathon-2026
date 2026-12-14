# Project Progress

## Current milestone

**Part 1 — Commerce operations website foundation: implemented on branch `part-1/operations-web-ui`.**

The implementation is intentionally a standard commerce operations portal, not an AI-branded demo. The new React interface is separate from the Python backend.

## Three-part delivery plan

| Part | Scope | Status |
|---|---|---|
| 1. Product website foundation | Responsive React shell, store navigation, overview dashboard, journey funnel, issue queue, basic interactions and page structure | Implemented; local npm build/browser test pending |
| 2. Live application integration | React ↔ FastAPI APIs, MySQL-backed customers/sessions/events/findings, real filters, case details and persistent actions | Not started |
| 3. Production readiness | Authentication/roles, security hardening, audit history, robust validation, automated frontend/API/database tests, deployment and demo rehearsal | Not started |

## Part 1 deliverables

- `frontend/web/package.json`: React/Vite scripts and dependencies.
- `frontend/web/index.html`: browser entry and product metadata.
- `frontend/web/vite.config.js`: local Vite development server on port 5173.
- `frontend/web/src/main.jsx`: React application entry.
- `frontend/web/src/App.jsx`: navigation, commerce overview, performance metrics, journey progression, issue queue, search, priority filter and local resolve interaction.
- `frontend/web/src/styles.css`: responsive desktop/tablet/mobile design system and page styling.
- `frontend/web/README.md`: frontend run instructions and data boundary.

## Part 1 UI behavior

- Conventional store operations identity and navigation.
- Overview with store performance cards, traffic/order trend chart, journey progression and issues needing attention.
- Friction queue with text search and priority filter.
- Local case status interaction for UI demonstration.
- Responsive navigation for smaller screens.
- Placeholder routes for customer directory, orders and delivery, payments, reports and settings.
- Visible labels disclose that figures are illustrative demo data.

## Data boundary and limitations

All React screen data is static illustrative data in Part 1. The interface does not yet call FastAPI or query MySQL. The local resolve action does not persist. No real store/customer activity or production metrics are represented. Part 2 must replace these placeholders with API responses and database-backed workflows.

## Existing backend and analysis implementation

The repository already contains:
- FastAPI application and endpoints in `backend/main.py`.
- MySQL/SQLAlchemy setup in `backend/database.py`, `backend/config.py`, and `backend/models.py`.
- Persistence and analysis services in `backend/services.py`.
- Event validation and aggregation in `src/data_pipeline.py`.
- Transparent evidence-based friction rules in `src/friction_engine.py`.
- Recovery action mapping in `src/recovery.py`.
- Existing tests in `tests/`.

The existing Streamlit UI remains as a legacy prototype until the React portal is integrated and verified.

## Verification status

- GitHub branch created from commit `59fcc994a79d536f7c5873f64edfceb7dcc115d0`.
- Part 1 source files written to that branch.
- Repository content and branch writes verified through GitHub.
- **Not yet verified:** `npm install`, `npm run build`, actual browser rendering, responsive behavior in a browser, or React-to-API integration.
- The earlier Python/MySQL verification claims remain as previously recorded in the repository; they have not been rerun during this Part 1 frontend change.

## Next actions

1. Pull branch `part-1/operations-web-ui` into the local VS Code workspace.
2. Run `npm install` and `npm run build` inside `frontend/web`; fix any compiler errors.
3. Run the UI at port 5173 and inspect desktop/mobile layouts.
4. After Part 1 acceptance, begin Part 2 API integration.
5. Do not expose the current unauthenticated customer update/delete endpoints publicly; add access control in Part 3 before production deployment.
