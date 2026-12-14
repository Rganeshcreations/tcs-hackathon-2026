# Project Context — TCS Hackathon 2026

## 1. Challenge

**Domain:** Retail / E-commerce  
**Problem statement:** 4  
**Title:** AI-Powered Customer Journey Friction Detection and Recovery Assistant

The supplied statement describes hidden e-commerce journey friction (including unclear product information, delivery uncertainty, payment failures, poor recommendations, and post-purchase concerns) that can cause purchase abandonment or lower conversion. Businesses may see drop-offs but lack clear explanations and actionable recovery steps.

The expected solution identifies friction points, connects behavior with likely business causes, explains findings, and suggests practical recovery actions. Potential data includes clickstream events, cart activity, payment logs, product details, customer feedback, support tickets, order status, chat transcripts, and synthetic data.

See `HACKATHON_PLAN.md` for the proposed MVP and architecture. The plan is a team proposal, not additional official requirements.

## 2. Source of truth

GitHub is the shared source of truth for requirements, decisions, tasks, source code, tests, and verification evidence. The supplied problem statement photo is the source for the challenge wording; any further organizer rules or judging rubric must be added when received.

## 3. Team and collaboration roles

### Project owner — Ganesh
- Coordinates the three-person team and supplies organizer rules.
- Approves scope, major decisions, commits, and submission.
- Reviews the demo and final evidence.

### ChatGPT — planning and review assistant
- Analyzes requirements, researches options when needed, proposes architecture, creates scoped tasks, and reviews committed code/evidence.
- Does not claim local execution or test results without evidence.

### GitHub — shared workspace
- Stores project context, plans, task ownership, code, tests, and handoff reports.

### GitHub Copilot — local coding and testing assistant
- Works inside the local VS Code repository, inspects code, implements assigned tasks, runs checks, and reports exact results.
- All generated changes and test claims require review.

### Three-person team
All three members are comfortable with Python and internet access is available during the hackathon.
- Member 1: data pipeline and customer journey analytics.
- Member 2: Streamlit dashboard and user experience.
- Member 3: friction detection, recovery recommendations, and integration.
Replace these role labels with actual member names when known.

## 4. Proposed technology and architecture

**Proposed, subject to organizer rules:** Python, Streamlit, pandas, NumPy, Plotly, pytest; transparent rule-based friction detection as the reliable baseline; scikit-learn and lightweight NLP only if data and time support them. CSV is the initial data interface; SQLite is optional, not required.

Use a single integrated application rather than microservices because the event duration is three hours. The core demo must run without external API credentials.

The implementation uses a FastAPI backend for CSV analysis and MySQL persistence, plus a Streamlit frontend for the dashboard. SQLAlchemy and PyMySQL connect to the local `customer_journey_db`; credentials are loaded from an ignored local `.env`. The frontend preserves local sample and upload workflows and reports backend/database failures clearly.

## 5. Engineering and evidence rules

1. Inspect the repository and preserve user changes before editing.
2. Implement the smallest useful end-to-end solution first.
3. Distinguish observed event evidence from inferred causes and predictions.
4. Do not label a rule-based score as a trained ML prediction.
5. Clearly label synthetic data and anonymize demo identifiers.
6. Do not claim causal proof, recovered revenue, or conversion uplift without suitable evidence.
7. Add tests for core data, friction, and recovery logic.
8. Report actual commands and results; never fabricate verification.
9. Do not commit secrets or real customer personal data.
10. Do not commit or push without the project owner's approval.

## 6. Current documents

- `README.md`: repository overview and collaboration model.
- `PROJECT_CONTEXT.md`: challenge context, roles, and engineering rules.
- `CODEX_WORKFLOW.md`: local implementation and verification workflow.
- `PROGRESS.md`: current status and next actions.
- `HACKATHON_PLAN.md`: proposed MVP, architecture, stack, schedule, and definition of done.
- `TEAM_TASKS.md`: parallel work allocation and integration contract.
- `COLLABORATION_SMOKE_TEST.md`: read-only GitHub/VS Code collaboration test.
