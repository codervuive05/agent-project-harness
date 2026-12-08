# Source map

- `harness.py`, `project_harness/__main__.py`: launchers.
- `project_harness/cli.py`: command parsing, detection, installation, routing, bindings and diagnostics.
- `project_harness/catalog.py`: metadata-only skill discovery including plugin skill roots.
- `project_harness/storage.py`: managed paths, block merging, hash conflict checks and atomic file writes.
- `project_harness/modules/`: focused instruction templates.
- `skills/project-harness/SKILL.md`: native agent discovery entry point.
- `tests/test_harness.py`: regression tests; run `python -m unittest discover -s tests -v`.
