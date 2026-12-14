# Implementation Roadmap — Northstar Commerce

The application will be delivered in three parts. Each part has a clear boundary and acceptance criteria. The React website is the product interface; FastAPI and MySQL provide application services and persistence.

## Part 1 — Product website foundation

**Goal:** Establish the look, navigation and primary user experience of a conventional commerce operations platform.

Scope:
- Responsive application shell with store switcher, sidebar navigation, profile and notification area.
- Overview page with store KPIs, traffic/order trend, journey progression and latest customer issues.
- Friction queue with search, priority filter and case status interaction.
- Navigation structure for customer directory, orders/delivery, payments, reports and settings.
- Consistent typography, spacing, color tokens, tables, status indicators and responsive behavior.

Acceptance:
- React app starts locally through Vite.
- Production build completes without errors.
- Desktop and mobile layouts render without overflow.
- Demo values are clearly identified as illustrative.
- No action falsely claims to persist to the backend.

**Current result:** UI source files have been added on this branch. npm build and browser verification remain outstanding.

## Part 2 — Live backend and database integration

**Goal:** Replace static frontend demo data with real API responses and persistent workflows.

Scope:
- Define stable request/response schemas and API error contracts.
- Add frontend API client, loading/empty/error states and environment-based API URL.
- Connect overview metrics and journey chart to backend aggregation endpoints.
- Connect customer directory, order/delivery and payment views to validated backend endpoints/data.
- Connect friction queue to persisted findings and evidence.
- Add case detail view and controlled status/recovery workflow with database persistence.
- Add pagination, sorting, date filters and server-side search where appropriate.
- Keep synthetic/demo data visibly separated from real imported data.

Acceptance:
- UI uses API responses rather than hard-coded production-looking values.
- A test upload/import can be traced from validation to findings and persisted records.
- Refreshing the browser preserves database-backed case state.
- API failures are visible and recoverable; no silent fake success.
- Tests cover API contracts, persistence and key user flows.

## Part 3 — Production readiness and delivery

**Goal:** Make the application safe, testable, supportable and demo/deployment ready.

Scope:
- Authentication and role-based authorization.
- Protect customer and operational data; validate all inputs and enforce upload limits.
- Remove unsafe unauthenticated mutation routes or protect them with permissions.
- Add audit history for operational actions and timestamps/actor identity.
- Add structured logging, request IDs, health/readiness checks and consistent error handling.
- Add frontend component/integration tests and backend/database tests.
- Add deployment configuration, environment documentation, database migration strategy and backup guidance.
- Accessibility, responsive QA, performance checks and final demo script.

Acceptance:
- No secrets in source control.
- Protected routes enforce roles and permissions.
- Automated test suite passes in a clean environment.
- Build/deployment steps are reproducible.
- Demo clearly distinguishes measured data, imported data and synthetic examples.
- Known limitations and operational risks are documented.

## Engineering rules

- Frontend and backend remain separate top-level concerns.
- The frontend must not connect directly to MySQL; all data access goes through the backend API.
- Never put credentials in frontend code or commit `.env`.
- Do not expose customer records or mutation endpoints publicly without authentication and authorization.
- Do not label heuristic signals as trained ML predictions or imply causal certainty.
- Never claim a user action succeeded unless the backend confirms it.
- Keep the application usable with documented synthetic demo data when no external store integration is configured.
