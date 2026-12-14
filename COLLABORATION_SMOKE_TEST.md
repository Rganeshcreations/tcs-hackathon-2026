# Collaboration Smoke Test

Purpose: verify the ChatGPT → GitHub → local VS Code/Copilot → GitHub handoff before hackathon implementation begins.

## Test rules

- This is a documentation-only test. Do not create application code.
- Do not modify existing project files.
- Do not commit or push from the local IDE during this test.
- Do not expose secrets, credentials, or personal data.

## Task for GitHub Copilot

1. Confirm this file and the four core project documents are readable in the local workspace:
   - README.md
   - PROJECT_CONTEXT.md
   - CODEX_WORKFLOW.md
   - PROGRESS.md
   - COLLABORATION_SMOKE_TEST.md
2. Report the repository root, current branch, configured remote name and URL (redact any embedded credentials), and `git status --short --branch`.
3. Summarize the collaboration roles from PROJECT_CONTEXT.md in one sentence each.
4. State whether the working tree is clean.
5. Do not edit any file, run destructive commands, commit, or push.

## Expected handoff report

Return:
- Files successfully read / files missing
- Repository and branch
- Remote connectivity/configuration evidence
- Git status and clean/dirty result
- One-sentence role summary
- Any errors or limitations

A successful report proves local document access and local Git configuration only. It does not prove application code works, tests pass, or that Copilot can push changes.
