# Handoff

## Current state
Version 0.2 adds validated task contracts, concrete prompts, reviewed skill selection, project-scope precedence, automatic task module/binding additions, selective context receipts and session reset, durable records, tool observations and executable checks. Native agents own interpretation and execution. This repository uses engineering, architecture, verification and tools with skill-creator as its selected authoring capability.

## Verification
Twenty-six local tests passed on Python 3.14 / Windows, including CLI subprocess failure→fix→pass, task/context evolution and session-specific observations. Skill validator passed. Actual browser checks: four upload checks, five game-loop checks. Installed ui-ux-pro-max research script was used. Update from v0.1 succeeded; skill-creator drift was detected, reviewed and rebound. Wheel build passed. CI for the latest commit must be checked before claiming cross-platform pass.

## Limits / next action
No measured model-token savings or independent fresh-model benchmark. Recorded byte experiment measures context delivery only. Browser scenarios are purpose-built fixtures, not production model validation. External plugin installation/authentication stays with the native runtime; CLI registers needs and records observed session availability. No full multi-file crash rollback. Keep native chat history with its runtime; do not install speculative capabilities. See acceptance report for reproduction and exact scope.
