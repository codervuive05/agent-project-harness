# Verification and evidence

- Translate acceptance criteria into observable checks. Prefer existing targeted tests; add regression coverage for meaningful failure modes rather than assertions that mirror implementation.
- Run applicable type/lint/build checks. For UI or games, exercise the real changed flow. For CLI installers, verify repeatability, preservation of user edits, failure paths and portability.
- An old passing report describes that run only. Rerun checks affected by later changes; do not rerun unrelated passed suites without a reason.
- Record commands, result, revision or relevant source state, environment and unverified behavior in handoff.md. Keep lengthy logs outside the prompt; inspect the relevant failure and expand if necessary.
- Stop repeating the same failed approach. After several materially different attempts fail, state the evidence and missing decision/dependency, and continue independent work.
- Token optimization must preserve correctness. Measure runtime-provided input/output/cached usage when available; otherwise report bytes/reads only as proxies. Do not claim percentage savings from file count.
