# Source architecture

Read for a new structure, cross-boundary feature or refactor, not every small edit.

- Inspect framework conventions, entry points, data owners and current public contracts first. Preserve the stack unless the task calls for a change.
- Organize by cohesive responsibility and reason to change. Separate presentation, domain decisions and external adapters where that separation serves the project. Avoid a universal folder tree, one-function-per-file rule or speculative abstraction.
- For a new project, select the smallest viable structure for its actual flows. Record ownership and dependency direction in project.md; put file locations in source-map.md.
- Make persistent data migrations explicit. Do not overwrite unreadable future formats. Keep local credentials and machine bindings outside versioned project configuration.
- Validate at boundaries; test the behavior most likely to break when those boundaries change.
- Update only the affected source-map entries. A map is a lookup aid, not proof that source has not changed.
