# Architecture and source notes

Version 0.2 is a project/task context system with selective installation, not another agent loop.

## Ownership

- `catalog.py`: local skill metadata discovery; no script execution or provider credentials.
- `storage.py`: constrained managed paths, block merge, conflict preflight, per-file atomic writes.
- `cli.py`: project detection, module selection, binding, diagnostics and command entry points.
- `modules/`: task-specific instruction templates. Project facts are separate user-owned documents.
- `skills/project-harness/`: lightweight native agent entry point.
- `tasks.py`: validated intent/acceptance contracts, capability resolution, concrete prompt rendering and durable records.
- `selection.py`: reviewed skill-role policies and explainable candidates, with static inventory explicitly distinguished from semantic review.
- `context.py`: active-task read recipe, byte budget, explicit read receipts and changed-content detection scoped to a caller-chosen chat session.
- `tools.py`: session-local observations; registration never implies authentication or permanent availability.
- `checks.py`: preview/execute one-shot verification with explicit exit statuses; no server supervision or tool installation.

The existing agent owns model calls, tool execution, approvals and chat history. A project manifest records installed module IDs and managed hashes. Machine-local bindings are ignored by Git; a portable manifest stores skill names/reasons only. Plugins are recorded as required capabilities, not treated as connected accounts.

## Informed by OhMyGame

Inspected upstream commit `12f7e671c7db48ec2e55f2d1d1e81435d21e82ed` on 2026-12-08. No upstream application implementation or third-party skill library is copied into this repository.

- [Skills](https://github.com/WhiteTowerAI/ohmygame/blob/12f7e671c7db48ec2e55f2d1d1e81435d21e82ed/docs/skills.md): project scope, metadata, source ownership.
- [Plugins](https://github.com/WhiteTowerAI/ohmygame/blob/12f7e671c7db48ec2e55f2d1d1e81435d21e82ed/docs/plugins.md): activation from project files and project-specific contributions.
- [External agents](https://github.com/WhiteTowerAI/ohmygame/blob/12f7e671c7db48ec2e55f2d1d1e81435d21e82ed/docs/external-agents.md): keep the external agent's loop, expose capabilities separately.
- [Agent prompts](https://github.com/WhiteTowerAI/ohmygame/blob/12f7e671c7db48ec2e55f2d1d1e81435d21e82ed/src/daemon/agent-prompts.ts): common vs domain instructions; real playtesting.
- [Runtime integration](https://github.com/WhiteTowerAI/ohmygame/blob/12f7e671c7db48ec2e55f2d1d1e81435d21e82ed/docs/agent-runtimes.md): provider/runtime distinction; preserve owners of session state.

Domain inference, a global taxonomy and automatic semantic skill installation were not established as existing OhMyGame behavior. They are not claimed here. Fixtures in upstream tests are not treated as complete production skill implementations.

## Current design-skill findings

An installed design suite may coordinate other libraries selectively, while individual taste/redesign skills can contain conflicting aesthetic constraints. The design module therefore chooses a lead, verifies references and preserves project decisions. Names and successful catalog discovery do not prove a suite's sibling paths exist. Doctor detects literal relative SKILL.md links, not every possible instruction or script path.

## Follow-up work requiring evidence

Measure actual agent input/output/cached token usage on comparable tasks before claiming savings. Add routing rules only for demonstrated misses. Consider portable vendoring only with license and dependency preservation; current bindings intentionally avoid copying third-party content. Add full transaction recovery or native runtime adapters only when a real workflow needs them.
