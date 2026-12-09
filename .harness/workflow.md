# Task and capability maintenance

Read when preparing/changing a task or maintaining the CLI, not for every execution.

1. `draft ID --request ...` creates a local plan. The agent fills objective, mode, acceptance, constraints, assumptions, unknowns, modules, skills, tools and read_files. Preserve the user's actual request; do not invent scope. `apply-task <plan.json>` validates and installs missing built-in guidance. Reapply saved task JSON to update its rendered prompt.
2. Select by the current action, not just project domain. Use engineering for code changes, verification for checks, and specialized modules only when needed. `status` lists installed modules; installation does not require reading them all.
3. Search metadata with `catalog` or `recommend`; candidates are not decisions. Read selected entry points. Use at most one lead skill and justified support; no external skill is valid. `bind-skill NAME` binds an installed skill; resolve machine paths in local/bindings.json. Read tools.md/capabilities.md only when changing capabilities. Verify runtime availability and authentication; registration does not install or authorize services.
4. `add MODULE` installs known built-in modules. Unknown specialties need a focused skill through its owner workflow, not invented CLI options. Respect existing authorization for external installs.
5. Use `context --session <new-id>`; read required deferred files using sufficient --budget or --only. Acknowledge exact receipts only after reading. New chat/compaction requires a new session or --reset. Never treat disk receipts as model memory.
6. `record decision|progress|evidence|source KEY --text ... --evidence ...` updates records by key. Only confirmed decisions go into the routine context view; the full ledger is `records.json`. Keep confirmed facts in project.md, source ownership in source-map.md and current progress in handoff.md. Label assumptions, reconcile changed decisions and replace obsolete entries.
7. `update` refreshes managed templates and the active task prompt; `doctor` checks integrity, not live tool access. Managed-file conflicts stop writes: inspect and reconcile, never overwrite customizations blindly. Put custom instructions in user-owned project documents or outside the AGENTS.md managed block.

Use the installed launcher or absolute harness.py path. The CLI is an instruction layer; the agent must execute and verify the requested work.

## Optional evidence and handoff

`scaffold evidence` creates criterion-level evidence for the active task; `scaffold game` creates game design and asset inventory documents. Both preserve existing files. Fill actual dates, source revision, environment, steps and results; never infer success from a template. Update user-owned handoff.md with completed work, changed paths, unverified areas and next action. `handoff` reads those notes and the active task's evidence without changing files or claiming completion. Select these files explicitly when needed in context.

## Source excerpts

For a new task, search once for needed boundaries. Put `path`, `start`, `end`, `reason` in `read_ranges`. Run `apply-task PLAN --pin-ranges --session NEW-ID` to save the task and emit its initial context in one call. Use `tools: []` if no binding is needed; otherwise `kind` is `cli` for a terminal tool, `plugin`, or `mcp`. Existing pins are never refreshed. For a selected follow-up read use the exact recipe key, e.g. `.harness/verification.md`.

Use targeted search to locate functions, then `excerpt PATH --start N --end M --reason "criterion covered"` to read inclusive lines and obtain a selection with the whole-file SHA-256. Put reviewed selections in task `read_ranges`; keep small files or unclear boundaries in `read_files`. Do not list the same file in both or overlap ranges. Never truncate instructions into source excerpts.

Ranges from one path are emitted together with explicit line-boundary markers to avoid repeating paths/hashes. The grouped --only key is e.g. `src/file.js#L1-L10,L40-L50`; copy the exact emitted key. These markers are not source code.

Read callers, imports, state and cleanup needed to evaluate each criterion; a selected function is not proof that omitted code is irrelevant. Expand the selection or use a full file when uncertain. Source changes anywhere invalidate its pinned excerpts, including acknowledged ones. Review ranges and dependencies before repinning; do not blindly refresh hashes. `context` fails on stale/out-of-bounds ranges instead of silently moving lines. `--only` accepts the emitted `path#LN-LM` key; normal budget and receipt rules still apply. CLI reads/hashes full files locally but only emits chosen lines to the model: this reduces prompt payload, not filesystem I/O. Setup/search output is additional cost.

## Node runner launch failures

If `node --test` reports `spawn EPERM` before any assertion, confirm the failed subprocess is the test-file runner. Review the test and imports. If `node --help` confirms support and the test can safely share the runner process, retry once with `--test-isolation=none`, keeping cwd, file and name filter. Preserve process isolation for checks that need separate state, startup flags or process boundaries. Diagnose assertion failures and subprocess failures inside tests separately. Record the original failure, retry command, isolation mode and whether assertions actually ran. [Node CLI reference](https://nodejs.org/api/cli.html#--test-isolationmode)
