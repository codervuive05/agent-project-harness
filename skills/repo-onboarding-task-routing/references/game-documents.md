# Optional game production documents

Reuse existing design and asset records. If absent and relevant, create user-owned `.repo-route/game-design.md` and `.repo-route/assets.json`; never overwrite them with a blank scaffold.

Design records should cover player fantasy, core loop, controls, win/loss and restart, first playable slice, visual/audio direction, target devices and performance budget. Keep unknowns explicit. Record measured performance with device, workload and method, never invented FPS.

An asset inventory can start as `{"schema": 1, "assets": []}`. Each real entry records id, source, license/credit, original path, shipped path and integration status. Do not invent licenses or mark generated media integrated until the engine imports it and it appears in the built game.

Verify launch, real input, core interaction, success/failure and restart; include touch, resizing, persistence, audio or multiplayer when affected. Record evidence using the evidence guidance. A build is not a playtest. Test-only reset/seed controls must not become normal-play dependencies or expose privileged production controls.
