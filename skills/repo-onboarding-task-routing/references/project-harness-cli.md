# Optional Project Harness 0.5.0 integration

This package is a standalone Markdown skill. The Project Harness CLI is a separate optional Python 3.10+ tool; do not claim it is included or install it without the user's scope. Verify the available CLI version/options before use. Reuse .harness when the project already has it; avoid parallel .repo-route notes.

In an available 0.5.0 checkout or installed CLI:
- `project-harness --project <root> scaffold evidence` creates `.harness/evidence/<active-task>.json` with criteria initially Not run and preserves existing files.
- `project-harness --project <root> scaffold game` creates optional game-design.md and assets.json without overwriting.
- Update user-owned `.harness/handoff.md`, then `project-harness --project <root> handoff` emits a read-only task/notes/evidence snapshot.
- `context --session <new-id>` retains skill roles/reasons and required tools. Read relevant deferred files; acknowledge only consumed content. Reset sessions after a new chat or compaction.
- `check <spec.json>` previews; `check <spec.json> --execute` executes one-shot commands after report storage preflight. Read every command first. A running report is incomplete. A final-save failure explicitly says commands already executed.

CLI 0.5.0 uses Windows Job Objects and POSIX process groups to clean up owned children on timeout/parent exit. This is not a sandbox; POSIX processes deliberately leaving the group are outside that boundary. Do not run servers as checks. The separate CLI was tested on Windows/Python 3.14; POSIX and Python 3.10-3.13 were not run in that release validation. These runner guarantees do not apply to arbitrary native terminal tools or to this Markdown package alone.

The CLI's boolean explicit_invocation field is true only for actual user invocation; strings such as "false" are rejected. Skill role and reason remain task-specific. Capability registration does not prove authentication or live availability.
