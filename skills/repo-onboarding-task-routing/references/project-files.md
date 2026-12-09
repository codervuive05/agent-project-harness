# Compact project notes

Reuse team conventions. Update affected information instead of creating another system. Only add an entry-point block when new notes would otherwise be hard to discover:

```markdown
<!-- repo-route:start -->
For substantial work, consult `.repo-route/project.md` if present and the task note matching the current request. Follow project and nested instructions.
<!-- repo-route:end -->
```

Preserve surrounding instructions. Append if no markers exist; replace only one well-formed pair. Conflicting markers require reconciliation, not forced replacement.

A project map, when useful, needs only purpose, source ownership, check entry points and stable decisions. Keep progress in the matching task note. A single note can be sufficient:

```markdown
# <task> — <current status>
Objective/scope: <request and acceptance; meaningful exclusions>
Read first: <affected paths/symbols and necessary dependencies>
Changes: <current implementation and relevant decisions>

Verification — <date, runtime, source revision or affected-file checkpoint>:
| Criterion | Status | Check/result or gap |
| --- | --- | --- |
| <behavior> | Ran / Source only / Not run | <command/test, result and limit> |

Run from <relative cwd>: `<exact command>`.
Prerequisites: <checked environment or missing requirement>.
Failures/retries: <when present; cause, resolution and final outcome>.
Next: <unresolved action, or completion and remaining limits>.
```

Add lead/support roles with reasons and required-tool availability only when needed; never infer availability from registration. Preserve actual explicit invocation when required. Omit unused fields. Link detailed logs or existing tests instead of copying them. A source checkpoint can identify tested files and working-tree state; do not hash the entire repository by default. Preserve old results with their date/scope when adding a new checkpoint.
