# TCS Hackathon 2026 — Customer Journey Friction Assistant

A Python MVP for **Problem Statement 4: AI-Powered Customer Journey Friction Detection and Recovery Assistant** (Retail / E-commerce).

The app analyzes timestamped customer journey events, detects observable payment-failure and cart-abandonment signals, displays supporting evidence, and suggests practical recovery actions.

## Current implementation

- CSV event loading and validation.
- Session-level journey stage summary.
- Evidence-backed rule detection for payment failure and cart abandonment.
- Recovery recommendations mapped to detected friction.
- Streamlit dashboard with KPIs, charts, findings, and data-quality report.
- Synthetic sample dataset and pytest tests.

**Important:** The included sample data is synthetic. Rules are transparent heuristics, not trained ML predictions. A cart-add session without a purchase event is only an observed session-level abandonment signal; it does not establish the reason or rule out a later purchase.

## Quick start

Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

python -m pip install -r requirements.txt
streamlit run app.py
```

The dashboard opens with `data/sample_events.csv`. Use the sidebar to upload another CSV.

## CSV contract

Required columns:
- `event_id`
- `customer_id` (use pseudonymous identifiers)
- `session_id`
- `event_time` (parseable timestamp)
- `event_type`

Optional columns:
- `product_id`
- `payment_status`
- `order_status`
- `feedback_text`

Recognized event names include `product_view`, `add_to_cart`, `checkout_started`, `payment_failed`, and `purchase`. Payment failure can also be indicated by `payment_status=failed`.

## Tests

```bash
python -m pytest -q
```

## Project documents

- [Project context](PROJECT_CONTEXT.md)
- [Hackathon plan](HACKATHON_PLAN.md)
- [Team tasks](TEAM_TASKS.md)
- [Codex workflow](CODEX_WORKFLOW.md)
- [Progress tracker](PROGRESS.md)

## Collaboration

- Project owner: scope, requirements, approval, and final submission.
- ChatGPT: architecture, scoped tasks, and review of repository evidence.
- Copilot: local implementation assistance and test execution in VS Code.
- GitHub: shared source of truth and asynchronous handoff.

Do not commit or push without the project owner's approval. Confirm organizer-specific restrictions and submission requirements before final submission.
