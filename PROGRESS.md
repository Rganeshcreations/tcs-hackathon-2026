# Project Progress

## Overall status

**Phase:** Challenge analysis and MVP planning  
**Challenge:** Problem Statement 4 — AI-Powered Customer Journey Friction Detection and Recovery Assistant  
**Domain:** Retail / E-commerce  
**Hackathon duration:** 3 hours  
**Team size:** 3 members  
**Python readiness:** All three members are comfortable with Python  
**Internet:** Available during the event

## Completed

- [x] Created GitHub repository and collaboration documents.
- [x] Verified ChatGPT-to-GitHub document creation.
- [x] Verified GitHub-to-local VS Code synchronization.
- [x] Verified Copilot can read project documents and inspect Git state.
- [x] Received and analyzed the supplied Problem Statement 4 image.
- [x] Prepared a proposed MVP architecture and three-person work allocation.

## Proposed technical direction

Single Python application using Streamlit, pandas, NumPy, and Plotly. Start with transparent, evidence-backed friction rules. Add scikit-learn or lightweight NLP only if the available data and remaining time justify it. CSV is sufficient for the first demo; SQLite is optional.

This is a proposed stack, not an organizer mandate. Confirm any separate rules, judging rubric, and submission/deployment requirements.

## Team allocation

- Member 1: data pipeline and journey analytics.
- Member 2: Streamlit dashboard and UI.
- Member 3: friction detection, recovery recommendations, and integration.

See `TEAM_TASKS.md` for ownership, acceptance criteria, and the shared data contract.

## Open questions / risks

- Organizer-specific technology restrictions, submission format, deployment requirements, and judging rubric have not yet been provided.
- Actual datasets are not yet available; synthetic data is permitted by the supplied statement but must be clearly labelled.
- A trained abandonment model is not justified until usable labels and representative data are inspected.
- The system must not claim a definitive cause when the evidence only shows a possible contributing factor.

## Next actions

1. Confirm event rules and judging criteria with organizers.
2. Confirm actual member names and who owns each role.
3. Agree the event schema and function interfaces before parallel coding.
4. Build the smallest end-to-end sample: load events → detect friction → show evidence/action in dashboard.
