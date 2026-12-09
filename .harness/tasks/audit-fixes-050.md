# Task audit-fixes-050 (fix)

Fix all four confirmed review bugs and bring useful AI Harness workflows into Project Harness; verify all tests.

## Constraints
- Preserve user content and AI Harness source
- No new runtime dependencies
- Keep context selective; no global skill edits

## Unknowns
- POSIX process group behavior not executed on this Windows host

## Acceptance
- Timeout and normal exit clean up owned child processes on Windows
- Context preserves skill roles and reasons across sessions and budgets
- Explicit invocation accepts boolean values only
- Report path failures prevent execution; late failures disclose executed results
- Optional evidence and game scaffolds preserve existing user files
- Read-only handoff reports task, notes and evidence without claiming completion
- Full Project Harness and AI Harness test suites pass

Modules: `engineering.md`, `architecture.md`, `verification.md`.
