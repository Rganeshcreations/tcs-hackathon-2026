# Team Task Board — 3-Hour Hackathon

## Team assumptions

All three team members are comfortable with Python. Internet access is available during the event. Confirm actual names and availability before assigning.

## Work allocation

### Member 1 — Data pipeline and journey analytics
**Owns:** `data/`, `src/data_pipeline.py`, and data-pipeline tests.

Tasks:
- Define and document the event schema with the team before coding.
- Create a small synthetic dataset with realistic customer/session event sequences.
- Load CSV input, validate required columns/types, handle missing or malformed rows safely.
- Aggregate events into customer sessions/journey stages.
- Provide summary metrics and test fixtures.

Acceptance:
- Sample data loads without manual edits.
- Invalid rows are handled and counted/reported, not silently hidden.
- Journey summaries are reproducible and tested.
- Synthetic data is clearly labelled.

### Member 2 — Streamlit dashboard and user experience
**Owns:** `app.py`, `src/dashboard/`, and dashboard styling/assets.

Tasks:
- Build the Streamlit page layout and sample-data loading flow.
- Display KPI cards and journey-stage/drop-off visualizations.
- Display friction findings, evidence, and recommended actions returned by the integration layer.
- Add clear empty/error states and a short demo path.

Acceptance:
- App launches using the documented command.
- Dashboard renders from the agreed data contract.
- Metrics and charts use actual computed results, not hard-coded demo numbers.
- No unsupported claims are displayed.

### Member 3 — Friction logic, explanations, and integration
**Owns:** `src/friction_engine.py`, `src/recovery.py`, and integration tests.

Tasks:
- Implement transparent detection for payment failure and cart/checkout abandonment first.
- Add delivery and feedback signals only if the agreed data includes reliable fields.
- Return structured findings with type, affected journey stage, evidence, severity/risk indicator, and explanation.
- Map each friction type to a practical recovery action.
- Integrate Member 1's pipeline with Member 2's dashboard.
- Add unit tests for detection and recovery mapping.

Acceptance:
- Every finding includes the data evidence that triggered it.
- Rules and thresholds are documented.
- Recovery actions map to the detected friction.
- Missing evidence is reported as unknown; causes are not fabricated.

## Shared integration contract

Agree this before parallel implementation. Prefer a normalized event table with fields such as:
- `event_id`
- `customer_id` (pseudonymous demo identifier)
- `session_id`
- `event_time`
- `event_type`
- `product_id` (optional)
- `payment_status` (optional)
- `order_status` (optional)
- `feedback_text` (optional)

The exact schema must be agreed after checking available data. Do not force fields that the source data does not contain.

Suggested friction finding object:
- `friction_type`
- `customer_id` / `session_id` (pseudonymous)
- `journey_stage`
- `severity`
- `evidence` (list of source fields/events)
- `explanation`
- `recommended_action`
- `confidence_or_limitations`

Use one agreed function boundary, for example:
- data pipeline returns a cleaned DataFrame and journey summary;
- friction engine accepts cleaned events and returns findings;
- recovery mapper enriches findings with actions;
- dashboard consumes those outputs and does not duplicate business logic.

## Coordination rules

1. Spend the first 10–15 minutes agreeing schema, function signatures, and file ownership.
2. Work in separate owned files to reduce merge conflicts.
3. Do not edit another member's owned files without coordination.
4. Integrate early with a tiny sample; do not wait until the end.
5. If a task is blocked, report the blocker and offer a smaller working fallback.
6. Keep the baseline deterministic and runnable without API credentials.
7. Do not add ML/NLP until the evidence-backed baseline works.
8. Do not commit secrets or real customer personal data.

## Final integration checklist

- [ ] All members pull the same latest `main` before work.
- [ ] Shared schema and function signatures agreed.
- [ ] Each member reports owned files and completed acceptance criteria.
- [ ] App launches from documented command.
- [ ] Sample data loads and produces findings.
- [ ] Findings show evidence and recovery actions.
- [ ] Core tests pass.
- [ ] Demo and limitations are rehearsed.
- [ ] Owner approves final commit/push/submission.
