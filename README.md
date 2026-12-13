# TCS Hackathon 2026

This repository is the shared workspace for the TCS Hackathon 2026 project.

## Current status

**Setup phase.** The official problem statement, judging rubric, team details, and technical constraints have not yet been recorded here. No product domain, feature set, architecture, or technology stack is assumed.

## Collaboration model

- **Project owner (Ganesh):** supplies the official problem statement and constraints, approves scope and major decisions, and makes final project decisions.
- **ChatGPT:** helps analyze requirements, propose architecture, break work into tasks, maintain project documentation, and review implementation evidence.
- **Codex in VS Code:** inspects the local repository, implements approved tasks, runs checks, fixes issues, and reports exact results.
- **GitHub:** shared source of truth for code, decisions, tasks, and progress.
- **GitHub Copilot:** optional in-editor coding assistance; its suggestions must be reviewed and tested.

## Working cycle

1. Record requirements and decisions in this repository.
2. ChatGPT prepares a small, explicit implementation task.
3. The owner syncs the repository locally and asks Codex to read `PROJECT_CONTEXT.md` and `CODEX_WORKFLOW.md`.
4. Codex inspects the codebase, implements only the approved task, and runs relevant checks.
5. Codex updates documentation and reports changed files, commands, results, and remaining risks.
6. The owner reviews and pushes the changes to GitHub.
7. ChatGPT reviews the committed state before the next task is started.

This is an asynchronous handoff workflow, not a live agent-to-agent connection. Local changes are not visible to ChatGPT through GitHub until they are pushed.

## Project documents

- [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md) — project context, roles, engineering rules, and decisions.
- [CODEX_WORKFLOW.md](CODEX_WORKFLOW.md) — instructions for Codex implementation and verification.
- [PROGRESS.md](PROGRESS.md) — current status, blockers, and next actions.

## First required input

Add the official hackathon problem statement and all available rules, constraints, evaluation criteria, and submission requirements before selecting features or designing the solution.
