# 18 — Primary and Backup Architecture
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Neither design is benchmark-validated.** Both are ARCHITECTURAL DECISIONS whose safety and cost are HYPOTHESES until X-02/X-06/X-09/X-10 pass on a blind held-out corpus (D-27). Neither is called a winning solution.

## 1. Inputs considered: all P07 candidates
P07 explored eight architectures, A–H (13/01–08), plus hybrids N-1…N-7 (13/14). They are resolved here as follows:

| P07 candidate | Resolution in P08 |
| --- | --- |
| A conservative file-level | kept as the floor: the L1 widening level and the BACKUP baseline |
| B AST static analysis | folded in as M3 region classification + span index; not used as a standalone selector |
| C NameRTS-inspired name graph | simplified to G-NAME readers + G-DEF for import-time state (R2/R5) |
| D coverage + rules R1–R8 | **backbone of both designs** |
| E uncertainty tiers T1–T4 | kept (M7) |
| F scheduling | kept (M8) |
| G incremental hybrid | dropped (D-47: no revision chain) |
| H execute-to-certify (XC-lite) | separate gated variant, off by default (D-43) |
| N-2 heavy-test fine evidence | optional refinement K20 (X-03) |
| N-5 shuffled second coverage pass | kept at build time, as `order_dependent` flags |
| N-3 partial re-import | only within K22 |

Missing input: P08 says "the central orchestrator will provide the consolidated P01–P07 findings". **No consolidated package and no other agent's P07/P08 dossier was received.** This architecture integrates only Agent CPX's own P01–P07 work and the official sources. No other agent's conclusions are claimed or reviewed.

## 2. Evaluation of options A–J (P08 §6)
| Option | Verdict | Retained | Removed | Simplified | Added | Why | Experiment that could reject it |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **A** Conservative file-level selection | SIMPLIFIED | `file_users(p)` as the L1 widening level; the backup floor | file-level as the primary selector | file users derived from function coverage, not static imports | — | E-P8-3: the run-all premium is ≈ 34 s, so a local floor is needed; file level is the cheapest safe local floor | X-05: if function-level R1 misses where file-level does not, R1 is rejected in favour of A |
| **B** Import-based dependency analysis | SIMPLIFIED | G-IMP for test helpers (R4c) and the eager/lazy decision (R6) | the transitive import closure for selection | 1-hop reverse lookup only | eager-closure set measured at build | static imports miss 38/60 runtime files (P05); the closure from `sqlglot/__init__` ≈ everything | X-05 / X-02 R6 stratum: a miss on an import edit not covered by R6 → widen R6 to L2 |
| **C** AST-based changed-symbol analysis | RETAINED | M3 region kinds, span tree, T1 proof | AST-only "unchanged symbol ⇒ safe" claims | — | parse from bytes; bytecode check | needed to choose the right map and to prove no-ops (D-45) | X-06 (false `[]`); X-02 R1/R5 strata |
| **D** NameRTS-inspired names | SIMPLIFIED | name → reader spans (bytecode), def-dependency BFS | full NameRTS port, third-party code (D-26) | only for class/module-level changes (R2) and memoized/added defs (R1b/R5) | hub cut-off; import-time-reader widening | NameRTS (S-181/S-182) [RS] reports safety on other Python projects; applicability to sqlglot's dynamic dispatch (`generator.py:4421`) is not established, hence widening | X-02 R2 stratum: a miss → widen R2 to `users(C)` always (= BACKUP behaviour) |
| **E** Baseline coverage | RETAINED (backbone) | per-test function-body coverage; file/package users | module-level and class-level lines as evidence (D-58) | function-level bitsets (2,414 unique, E-P8-1) | subprocess/multiprocessing-aware pass (S-191); shuffled pass flags | allowed explicitly (S-174); precise (2.89% per line, P05) | X-02 R1 stratum; X-12 (blind tests); X-07 (order dependence) |
| **F** Fixture relationships | RETAINED | audit-hook open/listdir map; source readers | static string matching as the sole method | — | `source_readers` for T1 condition 4 | all 10 fixture-only sample commits break (E-P7-2); `test_typing.py` reads source (S-185) | X-02 R3 stratum |
| **G** Graph reachability | SIMPLIFIED | bounded BFS over G-DEF, G-CLS and test helpers | general reachability over a call graph; graph frameworks | `visited` set + node budget | — | coverage already captures dynamic transitive calls; static call graphs are unsound under `getattr` dispatch | X-04 (CPU) if BFS dominates; X-02 if the budget-widen fires too often (X-09) |
| **H** Context-aware pruning | SIMPLIFIED / partly REJECTED | readers ∩ executed (R2); hub cut-off; N-2 for heavy tests (optional) | heuristic pruning by dialect or edit kind [RJ, close to the prohibited edit-kind tables, S-174] | — | — | pruning only where evidence supports it | X-03 for N-2; any X-02 miss attributed to pruning → remove that pruning |
| **I** Risk-based fallback | RETAINED | T1–T4 tiers, L1/L2/L3 ladder | P07 "T3 cap" as stated (redundant, since cost(S) ≤ cost(ALL) under optimal packing; replaced by the superset guard, D-55) | — | economics framing Δ/300 | 13 §2 | X-09: fallback share ≤ 20% overall (P07 stop condition) |
| **J** Score-aware scheduling | RETAINED | k-sweep, LPT, exact n ≤ 12, superset guard | fixed k | — | zero-ms fill (94 tests), slack fill | 11 | X-08 (brute force parity) |

## 3. PRIMARY architecture: CPX-P (refines P07's CPX-1)
```mermaid
flowchart LR
  P[patch] --> M2 --> M3
  M3 -->|T1 proof| EMPTY[workers: empty]
  M3 --> M5
  subgraph Evidence
    COV[E: function coverage]
    NAME[D: readers + def BFS]
    FIX[F: open/listdir traces]
    TST[C: test spans/classes]
    IMP[B: 1-hop imports]
  end
  Evidence --> M5 --> M6 --> M7
  M7 -->|T4| ALL[RUN_ALL]
  M7 -->|L1/L2| WID[file/package users]
  M7 --> M8[J: k-sweep pack + fills + guard] --> OUT[JSON line]
  WID --> M8
  ALL --> M8
```
**Components:**
- M1–M10 as specified;
- rules R1/R1b, R2 (readers + def BFS + import-time widening), R3 (traces), R4/R4b/R4c, R5 (MRO + class users), R6, R7 (T1), R8;
- tiers T1–T4 with the L1/L2/L3 ladder;
- k-sweep LPT/exact with zero-ms/slack fill and the superset guard.

**XC-lite is not in the primary image** (D-43). It becomes the "primary + XC" variant only if X-01 passes.

**Why primary:** it addresses every scoring lever (12 §1) with build-time intelligence and runtime lookups. The measured runtime analogues are small: 0.01 s map decode (E-P8-1) and ≈ 15 ms/commit analysis (E-P8-2).

**What would demote it:** X-02 misses in the R2/R5 strata that cannot be fixed as rule bugs → switch those rules to the backup behaviour.

## 4. BACKUP architecture: CPX-B (simpler, more conservative)
Identical M1, M2, M4 (subset), M8, M9, M10 and the same maps format. The differences:

| Area | Backup behaviour |
| --- | --- |
| R1 | function coverage. Every SRC_PY change in a memoized/order-dependent span → file users. |
| R2 (class/module-level edits) | `users(C)` for a class body, `F(m)` for a module body. **No** name readers, **no** def-graph BFS. |
| R5 (added/removed defs) | `users(C)` (class) or `F(m)` (module) |
| R6 | any import edit → L2 (package users); registry/eager → RUN_ALL |
| R3/R4 | same as primary (fixtures are safety-critical either way) |
| T1 | same proof (conditions 1–5) |
| artifacts not needed | `names.json.z` and `defgraph.json.z`; G-CLS still needed for subclasses |

**Why backup:**
- It removes the two components whose completeness is argued but not proven: name readers under dynamic dispatch, and the def-dependency BFS.
- It keeps every allowed, measured evidence source.
- It is cheaper to implement: K06 shrinks and K12 shrinks.
- It can be the G2 practice submission (17 §3 mitigation).

**Cost:** larger selections for class-table edits. The size of that difference is **unknown** until X-02 compares primary and backup per stratum. No number is claimed.

**Floor below the backup:** P07's A (file-level + run-all) is the always-valid emergency product. It needs only M1, M2, M8, M9, M10 and `file_users`.

## 5. Switching rules (decided by experiments, not opinion)
| Observation | Action |
| --- | --- |
| X-02 primary 0 misses, backup 0 misses, primary cheaper | ship primary |
| primary misses in stratum s, backup 0 | primary with backup behaviour for the rules of s |
| both miss in s | widen s to L1/L2 in both; investigate the evidence source (coverage fidelity X-12, traces) |
| X-01 passes (0 false passes ≥ 448, ≤ 0.1 s/commit on amd64) | add XC-lite to the primary (K22) |
| X-04 CPU above the 12 §3 budget | profile; lazy decoding; drop the bytecode check only if X-06 shows it never decides (unlikely) |
| an official rules update | re-read SCORING.md/track page; re-run the 14 compliance table |
