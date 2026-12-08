# Skills, plugins and tool selection

Skills provide instructions; plugins/MCP/CLIs provide capabilities; prompt templates structure the task. None is a substitute for the others.

1. Search the local catalog by a narrow term (`project-harness catalog --query ...`) or use `recommend --facets ... --mode ...` for reviewed candidates. Only metadata/selection notes are returned. Project skill roots precede global libraries; explicit plugin skill roots are included without scanning credentials. `inventory` is an occasional local diagnostic, not prompt context to read wholesale.
2. Inspect the selected skill's entry point before applying it, including prerequisites, references and permission-sensitive operations. Catalog descriptions alone cannot prove compatibility.
3. Reference a selected local skill with `bind-skill NAME --reason ...`; use `--path .../SKILL.md` if names collide. Do not copy its library or execute install scripts automatically. Each machine rebinds its own paths; doctor detects missing files or content changes.
4. Register a needed plugin/MCP/CLI with `bind-tool NAME --kind plugin|mcp|cli --reason ...`. Registration is a dependency note, not installation or authentication. Discover the live capability through the runtime; verify availability when needed. Do not store tokens or endpoint credentials here.
5. If a built-in module is missing for current work, add only that module using `add NAME`. For an absent external skill, use the host's actual installer workflow when authorized. For a genuinely new reusable workflow, author a focused project skill; do not invent a catalog entry or unverified package.
6. Do not load every selected skill. Choose a lead for this task, use supporting references only with a concrete need, and preserve established project decisions.
7. When a dependency cannot be used, record the limitation and use a suitable available alternative. User instructions and host approvals control external mutations, paid usage and destructive actions.

For substantial tasks, let `apply-task` resolve selected skills and automatically add the missing module set. After actual tool discovery or successful execution, `observe-tool` records evidence for the current session only. A fresh chat must recheck availability. Use the native plugin manager/installer when authorized; do not invent shell install commands from display names.

The harness neither starts a second model loop nor silently enables hooks, plugins or services. Existing coding agents own their tools, permissions and chat history.
