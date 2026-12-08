# Acceptance evidence — 2026-12-08

## What was exercised

1. Actual installed library: local inventory and reviewed-candidate selection. The second run found 118 entries and 17 entries with curated policies. Counts are a machine snapshot, not a fixed product requirement. Missing `design-suite` sibling links were surfaced; `ui-ux-pro-max` was used as the focused available lead.
2. Actual skill script: UX search for `file upload error feedback`, explicit `ux` domain. Returned recovery and near-input error guidance; those results informed the upload fixture's visible message and focus behavior.
3. CLI against separate local project folders: apply scan and game task contracts; automatically install task modules, bind the chosen installed skill, register browser capability, preserve a palette decision, and pass doctor.
4. Browser interaction against a local HTTP server, not a static code assertion. Scan fixture: empty submit gives message/focus; text file rejected; PNG accepted with explicit no-model/no-diagnosis status; no horizontal overflow at 390px. Four checks passed.
5. Game fixture: three real clicks complete the loop; input disabled at completion; restart restores score/input; subsequent click starts from zero; no mobile overflow. Five checks passed.
6. CLI subprocess regression test: a deliberately broken restart function failed its actual command check, then the corrected implementation passed. Preview did not execute the check. This is installer/workflow integration evidence, not an autonomous model benchmark.
7. Context receipt experiment: 10 selected files, 31,837 content bytes emitted initially; after explicit acknowledgements, unchanged content emitted 0 bytes; a fresh session emitted all 31,837 bytes again. Later task/record changes can change these numbers. Budget deferral, changed files and reset are covered separately by tests.

## Reproduction

Use `examples/scan-task.json` and `examples/game-task.json` against copies of `examples/browser-fixtures/`. The scan example needs the existing ui-ux-pro-max skill; missing it is a reported dependency, not silently substituted. Serve the copies locally and follow the acceptance criteria in those task files. The browser package is not a runtime dependency of the harness; this run used the host's existing Playwright tool.

Run automated cases with `python -m unittest discover -s tests -v`. These include separate CLI processes, task changes, project skill precedence, duplicate/invalid plans, missing references, context acknowledgement, fresh session reset, durable decision preservation and session-specific tool observations.

## Boundaries

These are small, purpose-built workflow fixtures. They do not prove production agriculture diagnosis, game enjoyment, large-project performance or independent fresh-model decision quality. A new context session tests rehydration mechanics; it is not an independent AI chat experiment. The same assistant chose and implemented the acceptance scenarios.

Content bytes are not model tokens. JSON framing, native host instructions, tool schemas, cached tokens, reasoning and model output are outside this measurement. No percentage token-cost savings is claimed. The host can still preload global skills outside harness control.

The local server reported one harmless missing favicon request; tested app interactions passed. The server was stopped after testing. Browser logs/recordings and local inventory remain local; no account credentials or machine skill paths are published.
