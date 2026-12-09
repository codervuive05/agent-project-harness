# Agent-owned task workflow

Use the absolute launcher in local-install.md, or project-harness if installed. The CLI does not call another model: you perform interpretation and implementation with your existing tools.

## 1. Understand and choose

Inspect the project and relevant existing decisions. Classify discussion, new feature, bugfix, refinement, redesign, architecture or audit before choosing capabilities. User requirements, source evidence, assumptions and unknowns must remain distinguishable.

Use `recommend --facets ui --mode refine --brief` (or marketing, mobile, expo, skills, game, game-ui, image-design) for reviewed candidates. Use `catalog --query <narrow term>` for other capabilities. `inventory` generates a local static inventory on demand. Read selected entry points and prerequisites. Skill names can collide: project scope wins; use a local explicit path when ambiguous.

For broad UI work select a suitable coordinator, for a specific form issue use focused UX guidance, for gameplay use game specialists, and for backend-only tasks avoid design skills. Existing user instructions may require a specific skill. Image-only skills cannot fulfill implementation tasks. A broken suite needs a verified alternative or a separately authorized repair, not silently rewritten global files.

| Work in scope | Load when applicable | Cheapest useful runtime evidence |
| --- | --- | --- |
| Browser UI or upload | `design` for visible UX; use one existing browser capability for interaction | Changed user flow and recovery at a relevant viewport, using isolated synthetic data |
| Game logic or HUD | `game` for gameplay; add `design` only for actual interface work | One live input loop, affected transition and reset; use deterministic state where practical |
| Native app | Match the confirmed runtime. For Expo/EAS use `expo-overview` and its selected specialist. For another stack use its native guidance | Changed flow on an available target or documented simulator; cover permission, resume or offline only where affected |
| API, data, CLI or build | `engineering`; add `architecture` when a boundary changes | Start with a focused contract or command check. Cover the relevant failure, retry, migration or compatibility boundary with local fixtures |
| Model feature | `ai` for model behavior; `design` only for affected UI | Check adapter success and failure independently of model-quality evaluation; use held-out data to support quality claims |

## 2. Write a concrete contract

`draft <id> --request "<actual request>"` creates `.harness/local/plans/<id>.json`. Edit this file yourself. Required fields:

```json
{
  "schema": 1,
  "id": "upload-feedback",
  "request": "Fix missing upload feedback; keep the existing design",
  "objective": "Show a recoverable error and focus the affected input",
  "mode": "fix",
  "acceptance": ["Empty upload gives an accessible error", "Valid upload still works"],
  "constraints": ["Preserve existing design and stack"],
  "assumptions": [],
  "unknowns": [],
  "modules": ["engineering", "design", "verification"],
  "skills": [{"name": "ui-ux-pro-max", "role": "lead", "reason": "Targeted upload feedback research"}],
  "tools": [{"name": "browser", "kind": "mcp", "reason": "Exercise input and inspect visible errors"}],
  "read_files": ["src/upload.ts"]
}
```

Modes: new, fix, refine, redesign, architecture, audit, discussion. Skill role: lead/support (at most one lead); no skill is also valid. Optional skill `path` resolves ambiguity and stays in local bindings, not the portable task. User-only skills require `explicit_invocation: true` only when actually invoked by the person. Do not falsely set it to bypass their scope.

`apply-task <file>` validates, checks selected skills, adds missing built-in modules and references, and writes a task-specific prompt. It preserves prior project modules but only the active task determines reads. It stops on local managed-file conflicts. External installers, paid services and account changes remain with the native runtime and authorization already provided. Missing specialized knowledge should be researched or installed through the actual owner workflow, not invented as a module.

## 3. Consume only needed context

`context --session <new-chat-id> --budget 18000` emits required context up to a byte budget and lists deferred files. Increase budget or request `--only <key>` to read a large required file. Do not implement before consuming relevant deferred instructions.

After you actually read emitted content, use `--ack '<key>@<sha256>'` for its receipt. This only suppresses unchanged content in that explicitly named session. Never acknowledge unread content. New chat or compaction requires a NEW session or `--reset`; disk state is not model memory. External tools may still inject their own context outside harness control. Bytes are not actual token cost.

For source excerpts (CLI 0.3.0+), search function locations, then use `excerpt PATH --start N --end M --reason ...`. Add its reviewed `selection` to optional task `read_ranges`, removing the same path from `read_files`. Inspect relevant callers/state/cleanup and expand when insufficient; small files may remain full reads. Excerpts pin the whole-file hash: any source change requires reviewing ranges/dependencies before repinning. The CLI stores excerpt tasks as schema 2 so old versions reject them. Multiple ranges in one file are grouped with line markers; use the exact emitted key for --only. Read project instructions in full. Account for discovery and metadata overhead as well as source bytes.

If you already reviewed the applicable instructions and source, save or apply the contract without requesting that payload again. Pin useful excerpts for a later chat without printing them using `--pin-ranges`. Use `--session` when the caller needs the initial payload now.

## 4. Work, verify and maintain

Use the selected skills and tools to do the task. Discover the real plugin/MCP interface; do not infer connection from installation. After actual discovery/test, `observe-tool <name> --session <id> --status available|unavailable|needs-auth --evidence "<observed result>"` records a caller observation only for that session. Never include credentials. An unavailable tool may require another workflow; do not manufacture success.

Run project tests through your native terminal or a checks JSON (`id`, nonempty `checks` array; each has `name`, `argv`, optional `cwd` relative to the repo root and `timeout`). `check <file>` previews; `check <file> --execute` runs. Use noninteractive one-shot commands; owned Windows jobs/POSIX groups are stopped on timeout or parent exit. Do not configure persistent services. POSIX processes that deliberately leave the group are outside this cleanup boundary. Use an existing runtime tool to exercise the changed user flow when acceptance depends on interaction.

Use `scaffold evidence` for a user-owned criterion-by-criterion evidence template, and `scaffold game` when game design/asset tracking is needed. Existing files are preserved. Fill actual observations; `Ran` does not mean passed. Update `.harness/handoff.md`, then `handoff` exports a read-only task/notes/evidence snapshot. A matching evidence task hash is not proof that current code was tested. These documents enter context only if explicitly selected.

`record <decision|progress|evidence|source> <key> --text ... --evidence ...` replaces a transient entry by key rather than appending duplicates. A conflicting confirmed decision is rejected: inspect the user's revised intent before recording a distinct superseding decision. Keep records concise and update user-owned project.md/source-map.md/handoff.md only where needed. Do not make new speculative global rules.

At handoff, report implemented behavior, actual evidence, changed files and unverified areas. Draft/apply/context commands alone do not complete the user's product task.
