# Architecture and source notes

Project Harness 0.5 is a project/task context system with selective installation. The active agent owns execution.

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
- `checks.py`: preview and execute one-shot verification from validated project-relative working directories, with explicit exit statuses.
- `processes.py`: Windows Job Object containment with a gated launcher; POSIX process-group cleanup. Checks are noninteractive, not a security sandbox.
- `artifacts.py`: opt-in, non-overwriting evidence/game scaffolds and a read-only handoff snapshot. Task hash matching detects changed contracts, not changed source or truthful evidence.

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

## Measuring a workflow change

Start with a fresh chat for each arm of the same task, the same source snapshot, model, effort, browser and tool availability. Keep acceptance criteria identical. Run the arms sequentially when resources are constrained. Count runtime-reported usage from the task chats from discovery through setup, implementation, retries and verification. Record cached input, model call count and which criteria actually ran. Exclude the separate monitoring and calculation chat. A fixture context byte count can isolate a prompt change; it does not measure end-to-end token cost or replace the task checks.

Use demonstrated misses to refine routing. Keep external skills with their owners and verify licenses before any portable vendoring. Add native runtime adapters when a real host workflow requires one.
