# Project facts

## Confirmed goal and acceptance criteria
Build a reusable CLI that installs only relevant Markdown guidance and references existing skills/tools per project. Agents select task-relevant context and maintain missing guidance as work evolves. Preserve user content, avoid credential copying, and do not claim unmeasured token savings.

## Stack and architecture
Python 3.10+ standard library CLI; existing coding agents own inference, permissions and conversation history. Modules are portable templates. Machine skill paths live only in ignored local bindings. No custom model loop or dependency auto-installation.

## Design direction
CLI only in this release; no frontend design skill is needed for implementation.

## Constraints, assumptions and unknowns
Automatic semantic routing is agent judgment supported by a short router. CLI routing is a keyword hint. Plugin registration is not authentication. Updates use conflict preflight and per-file atomic writes, not full multi-file transaction recovery.
