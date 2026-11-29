# 13 — Fallback and Error Handling
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

## 1. Two different things
| Class | Meaning | Example | Handler | Output effect |
| --- | --- | --- | --- | --- |
| **Dependency uncertainty** | the code works, but the evidence model cannot bound the impact | dynamic `setattr`, a hub name, an unknown file type, a BFS budget hit | M7 policy (tiers, widening) | a larger but *reasoned* selection; cause code in `Selection.cause_codes` |
| **Internal error** | our program is wrong or an input or artifact is corrupt | an exception in M3, an invalid `Assignment`, a map hash mismatch | M0 error boundary + M10 | RUN_ALL line for that commit (or a degraded mode for the batch) plus a stderr `E-INT-*` diagnostic |

Internal errors are **never** turned into "uncertainty" silently. They carry distinct codes (`E-*` vs `U-*`), and the evaluation harness counts them separately. Any `E-INT-*` on the corpus fails the K18 acceptance test.

## 2. Decision table (M7), economics-justified
Costs are from the sample `tests.json`: run-all C_all = 36.817 s; miss = 300 s; non-empty floor = 2 s + d.

| # | Condition | Decision | Justification (scoring economics) |
| --- | --- | --- | --- |
| 1 | T1 proof holds (09 §3) | EMPTY | saves ≥ 2 s + d. Allowed only with a proof, because one false EMPTY (300 s) outweighs ≥ 150 correct ones. |
| 2 | any R8 issue (unsupported file, apply failure, post syntax error, deleted or renamed SRC_PY, `__all__`, registry, runner config, build file, binary) | RUN_ALL | no model: any omission risks 300 s, while run-all costs 36.8 s, so run-all is cheaper whenever P(miss \| narrower guess) > 12.3%. Without a model that probability cannot be bounded (D-46). |
| 3 | `WidenRequest(L2)` (module-level dynamic code, import-time machinery) | S ∪ package users | local widening has a smaller premium than run-all; package users ⊇ the plausible reach of import-time effects in that package |
| 4 | `WidenRequest(L1)` (dynamic flags in a function, BFS budget, unresolved span) | S ∪ file users | same reasoning, one level narrower |
| 5 | only T2/T3 evidence | SELECT S | evidence-backed |
| 6 | after 3–5: packed cost(S′) ≥ cost(ALL) | RUN_ALL | a superset at ≤ cost dominates (11 §5) |
| 7 | S empty after evidence, but the change is not T1 (for example a docs file with no reader) | EMPTY **only if** the R3 trace has no reader *and* the file is OTHER/FIXTURE; else rule 4 | evidence of absence from a full audit trace [HY, X-02 stratum "unread file"]. Until X-02 passes, Phase 2 runs with rule 7 → L1 (UE-05). |

**Widening premium framing.** Moving from S to a superset S′ costs Δ = cost(S′) − cost(S) and avoids a miss with some unknown probability p. It pays iff p > Δ/300 s. P08 does not estimate p (D-46). The rules instead place widening only where the evidence type is known to be incomplete, and the per-stratum misses on the blind corpus (X-02/X-09) decide whether a trigger is too narrow or too broad. E-P8-3 gives the scale: a median random-subset Δ to run-all of 34.2 s corresponds to a break-even p ≈ 11.4%.

## 3. Failure cases required by P08 §12
| Case | Detection | Behaviour | Code |
| --- | --- | --- | --- |
| **artifact missing** (map file, MANIFEST) | M1 file check | batch mode DEGRADED_NO_MAPS → RUN_ALL for every commit | `E-ART-MISSING` |
| artifact corrupt (sha mismatch, decode error) | M1 sha256; M4 decode | same as missing | `E-ART-CORRUPT` |
| artifact stale (test ids mismatch beyond the threshold) | M1 compatibility | same as missing | `E-ART-STALE` |
| pinned source tree missing or altered | M1 hash vs MANIFEST | DEGRADED_NO_SOURCE → RUN_ALL | `E-SRC` |
| **patch cannot be parsed** (garbage, empty, truncated) | M2 issues | T4 → RUN_ALL for that commit | `U-PARSE` |
| patch does not apply to the pre-image | M3 `ApplyError` | T4 → RUN_ALL | `U-APPLY` |
| post-image syntax error | M3 | T4 → RUN_ALL (import of the module fails for its users; the user set may be everything) | `U-SYNTAX` |
| **symbol cannot be resolved** (line outside known spans; base class unresolved `?name`) | M3/M5 | L1 widen (file users) | `U-SYMBOL` |
| **dependency unknown** (path not in the pinned tree, unknown name in R2) | M4 `known()` false | unknown file → T4; unknown name in a known file → that file's users (L1) | `U-UNKNOWN-DEP` |
| **static analysis incomplete** (dynamic flags, hub names, BFS budget) | M3 flags, M5 limits | L1 (function scope) / L2 (module scope) | `U-DYNAMIC`, `U-BFS` |
| **graph contains cycles** | normal in G-DEF/G-CLS/G-IMP | BFS with a `visited` set terminates; cycles are not errors (10 §3) | — |
| **test mapping ambiguous** (catalog id absent from maps; duplicate ids; ids in `skipped`) | M1/M6 | absent → include as unmapped (D-60); duplicate number → FATAL; skipped → never emitted | `U-UNMAPPED`, `E-ENV-DUP` |
| **scheduling fails** (assertion in M8, missing duration) | exception / guard | precomputed RUN_ALL line | `E-INT-PACK` |
| **JSON validation fails** (`check_line`) | M10 | replace with the RUN_ALL line. If that also fails → exit 3 with no further output (13 §4) | `E-INT-EMIT` |
| any other exception in M2–M9 | M0 `try/except Exception` per commit | RUN_ALL line for that commit | `E-INT-<stage>` |
| `tests.json` absent or unparseable | M1 | FATAL: exit 2, nothing on stdout | `E-ENV-TESTS` |
| `MemoryError` / `RecursionError` (pathological patch) | M0 boundary (`RecursionError` is an `Exception`; `MemoryError` likewise) | RUN_ALL line | `E-INT-RESOURCE` |

## 4. Why nothing invalid is ever printed
1. The RUN_ALL line is computed and validated by `check_line` **before** the first commit is processed. If it is invalid, the catalog is unusable, and M0 exits 2 before printing anything.
2. Each commit's line is validated before it is appended to the stdout buffer.
3. The buffer is written once at the end. A crash before that point loses the output entirely, which the scorer rejects as `missing_commit`, rather than emitting a half-valid stream. Writing per line instead would give a truncated stream with the same rejection, so buffering costs nothing and gives atomicity.
4. Exit codes: 0 = all lines written; 2 = FATAL input; 3 = an impossible guard failure. Non-zero exits always carry a stderr diagnostic. P08's directive "Do not conceal errors by silently producing invalid output" holds.

## 5. Wall-clock safety valve (only clock use) [AD, UE-09]
- If the elapsed process time exceeds 120 s (practice limit 180 s; the final limit of 270 s is not detectable from inside), every remaining commit gets the precomputed RUN_ALL line without analysis. Emitting those lines takes about 1 ms each.
- This trades determinism for validity in a pathological run only. In normal runs (plan ≪ 30 s) it never triggers, so the outputs stay deterministic (X-10 verifies).
- Conflict with D-13: it is recorded as an exception rather than hidden (D-64).
