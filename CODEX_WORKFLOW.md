# Copilot / Codex Workflow — VS Code

## 1. Read before work

Read:
1. `README.md`
2. `PROJECT_CONTEXT.md`
3. `HACKATHON_PLAN.md`
4. `TEAM_TASKS.md`
5. `PROGRESS.md`
6. This file and the current assigned task.

## 2. Pre-change inspection

Before editing, confirm repository root, branch, `git status --short --branch`, recent commits, existing source, dependencies, and tests. Preserve all pre-existing user changes. Never reset, overwrite, or discard unrelated changes.

## 3. Current authorization

The project owner has authorized implementation of the first MVP vertical slice:
- normalized CSV event loading and validation;
- session journey summary;
- observable payment-failure and cart-abandonment signals;
- evidence and limitations for every finding;
- recovery-action mapping;
- Streamlit dashboard;
- focused pytest tests.

Do not expand scope into real customer outreach, payment/order integrations, complex ML, or credential-dependent LLM features without approval. Organizer-specific restrictions and judging criteria remain to be confirmed.

## 4. Engineering rules

- Work only within the assigned scope and coordinate file ownership using `TEAM_TASKS.md`.
- Keep the baseline deterministic and runnable without API keys.
- Use pseudonymous customer identifiers; do not commit real customer data or secrets.
- Distinguish observed signals from inferred causes and trained-model predictions.
- Never claim causal proof, recovered revenue, or conversion uplift without evidence.
- Handle invalid input deliberately and report rejected-row counts.
- Add tests for changed behavior.
- Do not commit or push unless the project owner explicitly approves.

## 5. Verification

Run actual checks and report exact commands, results, and relevant output. At minimum, where dependencies are available:
- `python -m pytest -q`
- `python -m compileall -q app.py src tests`
- `streamlit run app.py` (manual launch check; report if not run)

Do not mark a check passed if it was not executed. If dependencies or environment prevent execution, state that clearly.

## 6. Required handoff report

Include:
- summary and files changed;
- exact commands and pass/fail results;
- acceptance criteria status;
- known risks/limitations;
- current branch and working-tree status;
- whether a commit or push occurred;
- next recommended task.

Update `PROGRESS.md` after approved work. Do not claim direct communication with ChatGPT; use GitHub commits and reports for handoff.
