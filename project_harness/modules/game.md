# Game production

Read for gameplay, engine, production assets or playtesting. Preserve the selected engine and platform.

- Establish the core interaction, controls, win/loss, restart and smallest representative playable slice before scaling content.
- Use `scaffold game` when a design/asset inventory is needed; fill user-owned `.harness/game-design.md` and `.harness/assets.json`. Existing files are preserved. Add them to task reads only when relevant. Measure performance with device, workload and method; never invent FPS.
- Use existing suitable assets or available generation tools according to the user's brief. Track source, credits/license and shipped path; generated media is not integrated until the game imports and renders it.
- Test launch, actual input, core interaction, success/failure and restart. Include touch, resize, persistence, audio and multiplayer behavior when affected.
- Capture observed results through real engine/browser tools. Build success is not a playtest; a screenshot alone does not verify input behavior.
- Use deterministic reset/seed/state instrumentation when needed for repeatable checks; normal gameplay must not depend on test-only privileges.
- OhMyGame is optional. Use its documented MCP capabilities only if installed, enabled and actually exposed by the runtime. Do not invent private endpoints or assume its preview lifecycle applies outside the studio.
