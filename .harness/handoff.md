# Current handoff — 2026-12-09

The standalone `repo-onboarding-task-routing` skill is version 1.0.0 in `skills/repo-onboarding-task-routing/`. Its workflow is the benchmarked 0.2.1 with release metadata updated. The Project Harness CLI version is 0.5.0. Git includes the invocation metadata and stale tool observation fixes. See the CLI regression suite and the historical follow-up below for verification context.

The standalone skill uses one task note by default, retaining checks, actual outcomes, limits and the next action. The controlled three-stage pilot of the same workflow passed 25 final cumulative checks and both fresh-agent handoffs. The pilot used a small synthetic CLI project and did not establish consistent token savings. Agensi submission is separate from this Git release.

## Historical checkpoints

# Latest follow-up: 2026-12-09

Fixed commented invocation flags and reset invalidation of tool observations. Prior tool evidence is retained; new observations bind to the current session epoch. Added 3 regression tests; 51/51 pass on Windows/Python 3.14. Subprocess CLI lifecycle passes. Details: evidence/review-followup-validation.json.

Standalone skill 0.2.0 task template now records lead/support roles, reasons and current tool availability. Revised ZIP uploaded to Agensi and verified pending review; public listing distinguishes approved 0.1.2 from pending 0.2.0, price $10. No fresh-model benchmark or cross-platform validation was performed. Source changes are local and not committed/pushed in this follow-up.

Next: when Agensi approves 0.2.0, refresh the temporary pending-version copy on the listing.

---

## Historical release handoff (superseded status)

# Handoff

## Current state
Version 0.5.0 implements the four confirmed audit fixes: owned child-process cleanup, skill role/reason context preservation, strict explicit-invocation booleans, and report-write preflight with explicit disclosure of late save failures. Optional `scaffold evidence`, `scaffold game`, and read-only `handoff` bring structured evidence and production documents from the AI Harness workflow. Existing user documents are preserved. AI Harness source is unchanged.

## Changed paths
Core changes: checks.py, processes.py, tasks.py, context.py, artifacts.py and cli.py under project_harness. Updated version metadata, README, architecture and workflow/module guidance. Added tests/test_audit_fixes.py and this task's evidence. Global installed skill files were not changed.

## Verification
2026-12-09: Python 3.14 / Windows. Project Harness: 48/48 tests; AI Harness: 7/7 tests. Windows tests observed child startup and verified it could not write after timeout or normal parent exit. Wheel 0.5.0 built offline and was extracted to an independent fixture: init, apply-task, both scaffolds with repeat/preservation, handoff, check execution and doctor passed. Repository doctor and git diff --check passed. Details: .harness/evidence/audit-fixes-050.json. Sandbox temp ACL errors required running tests/build with approved elevated sandbox execution and temporary data outside OneDrive.

## Limits / next action
POSIX cleanup is implemented but was not executed on this Windows host; detached POSIX sessions are outside its process-group boundary. Python 3.10-3.13 were not run. No new browser/playtest or fresh-model benchmark was performed. Evidence is caller-authored; matching a task hash does not prove current source passed. No full multi-file crash rollback. Next action when preparing cross-platform release: run the existing suite on Linux/macOS and supported Python versions. Changes remain local; no commit, push or global installation was performed.
