---
name: project-harness
description: Set up or maintain project-local coding guidance, select existing skills and tools for a software or game project, and resume work through a selective context router. Use when initializing this harness or working in a project that has .harness/manifest.json; do not load every module.
---

# Project harness

For an existing harness, read `.harness/router.md` and only its task-relevant links. Existing user instructions and project conventions take precedence. For a bounded fix or audit with clear acceptance, work directly from targeted source and the smallest useful check. Reuse context already read. Start a durable task contract when scope crosses boundaries, needs new capabilities, or must resume across chats.

For setup, locate the CLI checkout from `local-install.md` beside this skill when present. Run its inspect command against the intended project, then select the smallest applicable module set. Inspect does not infer the complete business domain. Use the user's actual request and current source to resolve it; do not invent a stack or training requirement. For substantial work, read [task-workflow.md](task-workflow.md) to create and apply a validated task contract, rather than leaving the project with generic templates.

Initialize with `project-harness --project <folder> init`; use `--modules engineering,verification,tools` or another deliberate subset when default file-based suggestions are insufficient. Existing AGENTS.md content is preserved outside a small managed block. A conflict requires inspection and reconciliation, not a forced overwrite.

Search existing skill metadata, inspect the selected entry points, and bind only relevant skills. Register plugins/tools only when needed; registration does not establish availability or authorize new services. One lead skill per task, with justified supporting guidance.

Automatically maintain confirmed project facts, source ownership and concise handoff while working. Add missing modules or bind needed skills when the current authorized task warrants it. Do not accumulate speculative rules or put transient logs into durable instructions. Keep global libraries unchanged unless that change is explicitly requested.

On a new machine, rebind local skill paths and run doctor. On an update, preserve user edits and report conflicts. This is an instruction and installation layer, not a sandbox, model runtime or guarantee of token savings.

Do not ask the person to fill JSON or run routine setup. You are responsible for translating their request into the task contract, choosing capabilities, applying it, implementing and verifying the work. Ask only for material unknowns. CLI candidate lists are not decisions. Never claim a fresh-chat test from merely reading files in the same model context.
