# Verification and evidence

- Translate acceptance criteria into observable checks. Prefer existing targeted tests; add regression coverage for meaningful failure modes rather than assertions that mirror implementation.
- Run applicable type/lint/build checks. For UI or games, exercise the real changed flow. For CLI installers, verify repeatability, preservation of user edits, failure paths and portability.
- An old passing report describes that run only. Rerun checks affected by later changes; do not rerun unrelated passed suites without a reason.
- Record the smallest runnable command, working directory, checked prerequisites, relevant source state and what it covers. Label each criterion `Ran`, `Source only` or `Not run`. Keep lengthy logs outside the prompt.
- When structured acceptance evidence is useful, run `scaffold evidence` and fill the active task's `.harness/evidence/<id>.json`. Existing evidence is preserved. Record actual pass/fail separately from whether a check ran; reconcile changed criteria and source revisions before reusing evidence. `handoff` exports notes and evidence without certifying completion.
- If a Node test fails to start with `spawn EPERM`, see [Node runner launch failures](workflow.md#node-runner-launch-failures).
- Stop repeating the same failed approach. After several materially different attempts fail, state the evidence and missing decision/dependency, and continue independent work.
- Token optimization must preserve correctness. Measure runtime-provided input/output/cached usage when available; otherwise report bytes/reads only as proxies. Do not claim percentage savings from file count.
