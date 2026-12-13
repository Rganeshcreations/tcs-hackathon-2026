# Codex Workflow — VS Code

## 1. Read before work

At the beginning of every task, read:
1. `README.md`
2. `PROJECT_CONTEXT.md`
3. `PROGRESS.md`
4. This file
5. Any task-specific instructions supplied by the project owner or recorded in the repository

## 2. Pre-change inspection

Before editing:
- Confirm the current working directory is the repository root.
- Run `git status --short --branch` and preserve all pre-existing user changes.
- Inspect the top-level files and relevant source files.
- Identify the language, framework, package manager, build system, and existing test commands from actual files.
- Check the current branch and recent commit history.
- Identify relevant existing tests and conventions.
- If the working tree contains unrelated changes, do not overwrite, reset, stash, or discard them. Report them and work around them safely.

Do not assume a file, endpoint, dependency, command, or service exists without checking.

## 3. Task authorization

Implement only a task that has been explicitly approved by the project owner or clearly assigned in the current project task record.

Every implementation task should specify:
- objective and user value;
- scope and out-of-scope items;
- files or modules likely to be affected (if known);
- acceptance criteria;
- required tests and verification;
- dependencies or blockers.

If requirements are ambiguous or conflict with existing behavior, stop and ask one focused clarification rather than guessing.

**Current authorization:** repository documentation setup only. Do not implement hackathon product features until the official problem statement, constraints, and scope are supplied and approved.

## 4. Implementation rules

- Follow the existing project structure and coding conventions.
- Make the smallest maintainable change that satisfies the acceptance criteria.
- Avoid unrelated refactoring and speculative features.
- Use clear names and simple, maintainable code.
- Handle errors and invalid inputs deliberately.
- Add or update automated tests for changed behavior where practical.
- Do not weaken or delete tests merely to make a build pass.
- Do not add secrets or real credentials to source control. Use documented environment-variable placeholders and update an example environment file when appropriate.
- Do not run destructive database, filesystem, deployment, or account operations without explicit approval.
- Do not commit or push unless the project owner explicitly asks.

## 5. Verification

Discover the correct commands from repository files and use the project's actual toolchain. Run the most relevant checks, such as:
- unit and integration tests;
- linting and formatting checks;
- type checks;
- build or compilation;
- targeted manual/API checks where required.

For every check, report:
- exact command;
- whether it ran;
- pass/fail result;
- important output or failure summary;
- anything not tested and why.

Never report a test as passed if it was not executed. If a check cannot run because of missing services, credentials, dependencies, or environment setup, state that limitation clearly.

## 6. Documentation and handoff

After implementation:
- Update relevant README/project documentation if behavior, setup, architecture, or commands changed.
- Update `PROGRESS.md` with completed work, current status, blockers, and next task.
- Review `git diff --check` and `git diff`.
- Run `git status --short --branch`.
- Do not include generated files or local secrets unless explicitly required.

## 7. Required completion report

Return a concise report using this structure:

### Summary
What was implemented and why.

### Files changed
List each changed file and its purpose.

### Verification
| Command/check | Result | Evidence or notes |
|---|---|---|

### Acceptance criteria
For each criterion, mark Pass, Fail, or Not verified, with evidence.

### Risks and limitations
List unresolved defects, assumptions, environment constraints, and untested paths.

### Git state
- Current branch:
- Working tree:
- Commit created: yes/no (do not commit unless authorized)
- Push performed: yes/no (do not push unless authorized)

### Next action
State the single most useful next step.

## 8. Handoff back to ChatGPT

The project owner should push the reviewed changes to GitHub when ready. ChatGPT can then inspect the committed repository state and review the available code and evidence. ChatGPT cannot see unpushed local changes through GitHub.

Do not claim direct communication with ChatGPT or another agent. Use repository documents, commits, and task reports as the handoff mechanism.
