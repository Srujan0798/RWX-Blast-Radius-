# P08 — Fallback and Error-Handling Architecture

## Two failure classes

1. **Global input/environment error:** valid commit/test inventory cannot be established. Log to stderr and exit nonzero; do not fabricate identifiers.
2. **Per-commit uncertainty/error:** inventory is valid but one patch/map lookup cannot be safely analyzed. Use all-tests fallback for that commit and continue.

## Fallback table

| Condition | Response | Reason |
|---|---|---|
| `tests.json` malformed or invalid test numbers | Fatal startup error | Cannot emit valid IDs safely |
| Commit directory unreadable / IDs not enumerable | Fatal startup error | Cannot satisfy one output per commit |
| Missing/corrupt metadata manifest | All tests for every commit | Stale metadata cannot narrow |
| Pinned source/hash mismatch | Fail build or all-tests fallback | Maps invalid for base |
| Patch read failure | All tests for that commit | Scope unknown |
| Parser failure / unsupported diff syntax | All tests for that commit | Paths/hunks unknown |
| Unmapped/absolute/traversal path | All tests for that commit | Path index untrustworthy |
| Add/delete/rename without baseline element match | File/module widening; all if scope unresolved | Baseline element absent |
| `conftest.py`, pytest config, autouse/plugin/fixture registry | Fixture/package expansion or all if global | Shared test semantics |
| `__init__.py`, package registration/import-time global effects | Package or all-tests fallback | Broad import impact possible |
| Dynamic import, reflection, eval, monkey patch, metaclass/callback risk | Broaden module/package; all if unresolved | Static relation incomplete |
| Graph limit or internal inconsistency | All tests | No silent truncation |
| No positive candidates | All tests by default | Missing edge is not proof of no impact |
| Scheduler exception | Deterministic one-worker assignment of fixed valid selection; if selection invalid, all tests | Scheduling must not alter safety |
| Invalid selected number | All tests for commit | Internal metadata mismatch |
| Output validation failure | Retry once with all-tests record; if still invalid, fatal exit | Preserve strict contract |

## Monotone widening

Fallback may only add tests, never remove positive evidence. Scope ordering: `NONE < FILES < MODULE/PACKAGE < ALL`. Additional risk flags move scope upward only.

## Diagnostics

- Write reason-coded logs to stderr only.
- Do not log patch body or secrets.
- Local traces can include commit id, flags, candidate count and fallback reason, but not sample failure labels.
- No runtime telemetry/network.

## Output recovery

Build one validated record per commit. Track emitted IDs. Ensure every input commit occurs exactly once. Sort records deterministically. A per-patch exception falls back to all tests if global input is sound. A global inventory error aborts.
