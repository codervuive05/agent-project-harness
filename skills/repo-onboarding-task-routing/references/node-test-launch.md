# Node test launch failure

Use only when `spawn EPERM` identifies Node's test-file runner before assertions ran. Check `node --help` for `--test-isolation`. If supported, allowed by project/host rules, and the test does not rely on process separation, try the same targeted command once with `--test-isolation=none`; keep cwd, file and filter. Record the original error and retry outcome.

Do not use this fallback for assertion failures, missing dependencies, or subprocesses launched by the test itself. Shared execution can change global state and startup behavior. If unavailable, unsuitable or still failing, report the blocker. Mark behavior Ran only when assertions executed, recording isolation mode. This fallback grants no extra permissions.
