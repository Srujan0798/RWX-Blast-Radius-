# 20 — Unresolved Engineering Decisions
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

None of these is hidden inside the design. Each has a default that Phase 2 starts with, the evidence that would resolve it, and an owner.

| ID | Decision | Default for Phase 2 (safe side) | Resolved by | Owner |
| --- | --- | --- | --- | --- |
| UE-01 | adopt XC-lite (K22)? | OFF | X-01 | A1 |
| UE-02 | slack-fill pool: which tests may fill idle worker time (all selected-adjacent vs only L1 users) | L1 users of the changed files only | X-10 cost/benefit on dev | A4 |
| UE-03 | hub threshold for name readers and the def-BFS node budget | widen to `users(C)` when readers > 200 or BFS > 5,000 nodes (placeholder values) | X-09 fallback share + X-02 | A4 |
| UE-04 | cost policy for unmapped tests (6 tests, 0.494 s measured locally) | always include (D-60) | X-11, if new unmapped tests appear | A4 |
| UE-05 | can trace absence justify EMPTY for docs/new non-imported files (T1 rule 7)? | **no**: such commits use L1 | X-06 with an injected stratum | A4 / A6 |
| UE-06 | completeness of memoized/order-dependent detection | flags from the shuffled pass + `lru_cache`/`cache` decorators; others unknown | X-07 | A5 |
| UE-07 | map staleness threshold (share of tests.json ids absent from the maps) | > 5% unknown ids → DEGRADED_NO_MAPS → RUN_ALL | X-15 + a synthetic drift test | A7 |
| UE-08 | how sqlglot source reaches the image: clone the pinned commit vs vendor 9.5 MB | clone at the pinned commit + hash verify. Vendoring is the fallback if R-55 materialises. | the official build rules (S-186), re-read at G3 | A7 |
| UE-09 | wall-clock safety valve (120 s → RUN_ALL for the remaining commits) vs D-13 (no runtime timing) | enabled; it is an exception for error containment only (D-64) | A2 review at G1 | A1 |
| UE-10 | is "2 MB" 2,000,000 or 2,097,152 bytes? | guard at 2,000,000 | an official clarification, if any | A7 |
| UE-11 | handling of malformed tests.json entries (missing ms, duplicate ids) | missing ms → cost = max observed; duplicate → keep the first + stderr note; never crash | X-15 | A7 |
| UE-12 | 0.5 h schedule shortfall at cap 3 | mitigations in 17 §3 | progress at G1 | A1 |
| UE-13 | N-2 heavy-test fine evidence | deferred (K20 optional) | X-03 | A5 |
| UE-14 | which code-object fields to compare for the T1 bytecode-equality check on Python 3.13 (`co_code`, `co_consts`, `co_names`; exclude line tables) | compare everything except position/line tables | X-06 on 3.13 in the image (the sandbox ran 3.14.8, E-P8-1) | A4 |
| UE-15 | do the audit traces separate "import loader read" from "test reads file as data"? | treat any read of a .py under `sqlglot/` by a non-import frame as a source read (T1 condition 4) | X-02 R3 stratum + manual audit | A3 |
| UE-16 | may Phase 2 run the kit (`make sample`)? P02 forbade executing the starter archive in Phase 1. | not run until A1 lifts the boundary explicitly | user/orchestrator decision | A1 |

## Missing evidence (P08 §19 requirement)
- **Consolidated P01–P07 package from the central orchestrator:** not received. P08 is based on Agent CPX's own dossier only.
- **Other agents' P08 architectures:** none received. No comparison or consensus is claimed.
- **Measurements on linux/amd64 in the official image:** none. Every runtime number in 12 comes from this sandbox (Python 3.14.8) and is labelled as such.
- **Leaderboard:** last read at 12:53:21Z on 2026-11-21 (E-P7-0). Not re-read during P08; no rank implication.
