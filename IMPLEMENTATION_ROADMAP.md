# Implementation Roadmap — TATA Aura

The application is delivered in three parts with clear boundaries and acceptance criteria. React is the user interface; FastAPI owns application APIs; MySQL owns persistence.

## Part 1 — Product website foundation

**Goal:** Build a conventional, responsive commerce operations website.

Scope:
- Responsive application shell, TATA Stores identity, store switcher, navigation and profile.
- Overview layout, business metric cards, journey progression and latest issues.
- Friction queue, filters and page structures for customers, orders, payments, reports and settings.
- Responsive desktop and mobile styles.

Acceptance: Vite development server starts; production build succeeds; illustrative data is labelled; no UI action pretends to persist.

**Status:** Implemented. Project owner reports `npm install`, `npm run build` and Vite HTTP 200 passed.

## Part 2 — Live backend and database integration

**Goal:** Replace static UI figures and case records with API responses and persistent workflows.

Implemented scope:
- FastAPI CORS limited to local Vite origins.
- Dashboard summary and distinct-session journey stage aggregation.
- Persisted friction finding list with search, priority/status filters and pagination.
- Recovery recommendation status update persisted in MySQL.
- Customer directory based on pseudonymous IDs.
- Order and payment event views derived from recorded journey events.
- Sample event ingestion and CSV upload (10 MB limit), validation, analysis and persistence.
- React API client with loading, empty, error and retry states.
- Dashboard, queue, customer, order and payment views consume API responses.
- CSV export of the loaded case list.
- Existing GET sample preview preserved; POST sample route persists sample data.
- Database creation now respects configured `MYSQL_DATABASE` and validates its identifier.

Acceptance:
- Backend health reports database connected.
- Dashboard values match database aggregates.
- Sample or CSV events appear in customers, journey metrics and friction queue.
- Case status changes survive page refresh.
- API errors are shown instead of silently fabricating success.
- Frontend build and backend tests pass.

**Status:** Source implementation committed on this branch. Local backend/API/browser end-to-end verification remains pending.

## Part 3 — Production readiness and delivery

**Goal:** Make the application safe, testable and deployable.

Scope:
- Authentication and role-based authorization.
- Protect customer and operational data; remove/protect mutation routes.
- Audit history for status changes and actor identity.
- Stronger validation, upload quotas, request limits and safe error handling.
- Database migration strategy and schema versioning.
- Automated backend, database and frontend tests.
- Structured logs, readiness checks, deployment configuration and backup guidance.
- Accessibility, responsive QA, performance checks and final demo rehearsal.

**Status:** Partially implemented. Current branch adds CI, lifespan startup and UTC timestamp defaults. Authentication/roles, audit history, migrations, deployment and full browser-level verification are still open.

## Engineering rules

- Keep frontend and backend separate.
- Frontend calls FastAPI; only backend connects to MySQL.
- Never put database credentials in frontend configuration or commit `.env`.
- Do not expose unauthenticated APIs publicly.
- Use pseudonymous customer identifiers and synthetic demo data where appropriate.
- Distinguish observed evidence from inferred causes; do not claim causal proof or trained ML predictions without validation.
- Do not claim an operational change succeeded until the API confirms persistence.
