# Project Context — TCS Hackathon 2026

## 1. Purpose

This repository will contain the team's TCS Hackathon 2026 solution. At the time this document was created, the official problem statement and project domain had not been supplied. Therefore, this document intentionally does not assume a solution, feature list, architecture, framework, or database.

## 2. Source of truth

GitHub is the shared source of truth for:
- requirements and acceptance criteria;
- architecture and technical decisions;
- implementation tasks and their status;
- source code, tests, and documentation;
- verification evidence and known limitations.

If a decision changes, update the relevant document in the same change as the implementation where practical.

## 3. Collaboration roles

### Project owner — Ganesh
- Supplies the official problem statement, rules, constraints, and team context.
- Approves project scope, major architecture choices, and externally visible actions.
- Reviews changes and coordinates local execution and submission.
- Makes final decisions when recommendations conflict.

### ChatGPT — planning and review assistant
- Analyzes the problem statement and converts it into clear requirements.
- Identifies assumptions, risks, edge cases, and unanswered questions.
- Proposes architecture only after requirements are understood.
- Creates small, testable implementation tasks.
- Reviews code and test evidence available in the committed repository.
- Updates project documentation through approved GitHub operations when available.
- Must not claim to have run local tests or inspected local files unless actual tool evidence supports that claim.

### Codex in VS Code — local implementation agent
- Reads this document and `CODEX_WORKFLOW.md` before starting work.
- Inspects the actual local repository, existing conventions, and git status.
- Implements only the currently approved task.
- Runs relevant tests, builds, linters, and manual checks where possible.
- Reports exact commands, outputs, changed files, and unresolved issues.
- Does not invent test results or silently expand scope.

### GitHub — shared workspace
- Stores the project source, documentation, issues/tasks, and reviewed changes.
- Changes pushed to GitHub make local work available for remote review.

### GitHub Copilot — coding assistant
- May suggest code while editing.
- Suggestions are not treated as verified implementation until reviewed and tested.

## 4. Engineering rules

1. Understand the requirements before implementation.
2. Inspect the repository before changing files; do not assume its structure.
3. Prefer small, focused changes over broad rewrites.
4. Preserve existing working behavior unless the task explicitly changes it.
5. Do not add dependencies without explaining why they are needed.
6. Never commit secrets, API keys, passwords, private credentials, or personal data.
7. Validate inputs and handle errors at appropriate boundaries.
8. Add or update tests for changed behavior.
9. Report what was actually tested and what was not tested.
10. Keep documentation synchronized with meaningful code or design changes.
11. Do not fabricate requirements, data, APIs, performance results, or completion status.

## 5. Architecture and technology decisions

**Status: not decided.** Select these only after reviewing the official problem statement, judging rubric, team skills, deployment requirements, and constraints.

Record approved decisions here using this format:

| Decision | Selected option | Reason | Date | Status |
|---|---|---|---|---|
| Application architecture | Pending | Awaiting requirements | — | Open |
| Frontend | Pending | Awaiting requirements | — | Open |
| Backend | Pending | Awaiting requirements | — | Open |
| Database/storage | Pending | Awaiting requirements | — | Open |
| AI/ML components | Pending | Awaiting requirements | — | Open |
| Deployment platform | Pending | Awaiting requirements | — | Open |

## 6. Requirements to capture

Before solution design, record:
- exact official problem statement and problem ID/title;
- target users and the problem being solved;
- mandatory features and prohibited approaches;
- judging criteria and scoring weights;
- required technology or platform constraints;
- permitted datasets, APIs, and data-use rules;
- privacy, security, and accessibility requirements;
- expected demo, deployment, and submission format;
- team members, responsibilities, and timeline.

## 7. Repository structure

The actual code structure is **not yet established**. Codex must inspect the repository and update this section when the project structure is created.

Do not create speculative application folders before the project requirements and stack are agreed.
