---
name: repo-onboarding-task-routing
description: Onboard a repository, route substantial coding or audit work to relevant source and checks, and leave evidence a new coding chat can resume. Ordinary edits can follow existing project guidance directly.
metadata:
  version: "1.0.0"
  project-harness-baseline: "0.5.0"
---

# Repo Onboarding & Task Routing

Standalone Markdown workflow using the agent's existing tools; no CLI or companion skill is required.

## Select the route

- **Onboard:** inspect applicable instructions, build metadata and entry points. Reuse existing guidance; add a small source/check map only when it helps future navigation. Read [project files](references/project-files.md) when creating guidance.
- **Work:** locate affected definitions, callers and tests. Expand reads where dependencies are unclear. Keep audit/discussion work within the requested scope.
- **Resume:** read the matching task note and relevant source, compare its checkpoint with the workspace, and treat prior results as historical until rechecked. Do not load unrelated history or all references.

Use the project's existing note convention, including `.harness` when present; otherwise use `.repo-route`. For substantial work, keep one task note containing results and the next action. Do not duplicate those facts into separate project, evidence and handoff files by default. Update a stable map only when source ownership or check commands change. Preserve historical outcomes; add a short current checkpoint rather than repeating the full history.

## Verify and hand off

Choose checks by acceptance criteria and risk, including affected prior behavior. Record exact command, working directory, environment, result and limits. **Ran** includes actual pass/fail; **Source only** and **Not run** remain distinct. Separate mocked/synthetic evidence from real CLI/UI behavior. Builds and source review do not prove interaction or persistence. Once adequate checks pass, repeat only for changed code, failures or unresolved risk.

Keep failures and retries visible, distinguishing product defects, test mistakes and environment blockers. Never weaken assertions or bypass host permissions to force a pass. On handoff, retain the objective, changed source pointers, criterion-to-check evidence, source checkpoint, unresolved work and one next step. Use [evidence guidance](references/evidence-and-handoff.md) only when acceptance spans several checks or needs a separate artifact.

Record chosen lead/support skills and reasons when relevant; explicit-only skills need an actual user request. Record required tools separately from observed availability, and recheck availability/authentication in a new chat. Omit empty capability sections and repeated tool inventories.

## Preserve boundaries

Respect parent/nested instructions and project boundaries. Preserve user edits and text outside this workflow's well-formed managed block; stop conflicting writes if markers are damaged or ownership is unclear. Keep private data out of notes.

Inspect commands before executing. Establish report storage before side-effectful commands; a report-save failure after execution is not a reason to blindly rerun. Use one-shot checks and runtime-supported process cleanup; this skill cannot enforce cleanup.

Conditional references: [Node test launch failure](references/node-test-launch.md) only for runner `spawn EPERM`; [game documents](references/game-documents.md) only for game work; [CLI integration](references/project-harness-cli.md) only for an already available Project Harness CLI. Do not install the CLI implicitly.
