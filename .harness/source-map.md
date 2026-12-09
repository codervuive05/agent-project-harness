# Source map

- `harness.py`, `project_harness/__main__.py`: launchers.
- `project_harness/cli.py`: command parsing, detection, installation, routing, bindings and diagnostics.
- `project_harness/catalog.py`: metadata-only skill discovery including plugin skill roots.
- `project_harness/storage.py`: managed paths, block merging, hash conflict checks and atomic file writes.
- `project_harness/modules/`: focused instruction templates.
- `skills/project-harness/SKILL.md`: native agent discovery entry point.
- `tests/test_harness.py`: regression tests; run `python -m unittest discover -s tests -v`.
- `project_harness/tasks.py`: task validation, skill resolution, task prompt and project records.
- `project_harness/selection.py`: curated candidate policies and static inventory.
- `project_harness/context.py`: selective task context, explicit receipts and session reset.
- `project_harness/tools.py`: session-specific observed tool status.
- `project_harness/checks.py`: explicit one-shot verification commands.
- `project_harness/processes.py`: gated Windows Job Object launcher and POSIX process-group cleanup.
- `project_harness/artifacts.py`: optional evidence/game scaffolds and read-only handoff view.
- `tests/test_audit_fixes.py`: timeout descendants, skill roles/boolean validation, report failures, preservation and handoff regression tests.
- `tests/test_workflows.py`: task evolution, context, capability selection and actual CLI subprocess regression.
- `examples/`: portable task contracts and browser fixtures; `docs/acceptance-2026-12-08.md` records observed acceptance evidence and limits.
