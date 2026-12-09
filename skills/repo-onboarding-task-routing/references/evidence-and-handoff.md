# Evidence for several acceptance criteria

Keep evidence in the task note unless a separate artifact makes it easier to inspect or reuse. Link an existing report; do not duplicate it. Map each criterion to a check and actual result, with date, source checkpoint, environment and exact command/cwd. Group criteria verified by the same check while keeping failures and gaps distinguishable.

- **Ran:** pass/fail or observed outcome, expected behavior, and mock/synthetic/live scope.
- **Source only:** source pointer and what remains unconfirmed at runtime.
- **Not run:** missing prerequisite, skipped check or blocker; never imply success.

Preserve failed attempts and reasons for retry; test launch errors are not failed assertions. Changed source or criteria require reconciling prior evidence. A matching task hash does not establish current source correctness. Reference this evidence from the task note and name the next unresolved action; do not create another summary containing the same facts.
