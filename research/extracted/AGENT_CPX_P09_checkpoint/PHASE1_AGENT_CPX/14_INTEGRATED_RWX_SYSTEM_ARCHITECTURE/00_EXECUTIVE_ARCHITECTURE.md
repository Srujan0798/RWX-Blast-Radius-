# 00 — Executive Architecture (P08)
Agent CPX · P08 v1.0 · 2026-11-21 (UTC 13:23–13:46) · RWX — BLAST RADIUS (track final; not reopened)

## What this is
This is the integrated engineering blueprint for the Blast Radius test selector. Phase 2 can implement from it without inventing architecture.

It is **not** an implementation and **not** benchmark-validated. No rank or first-place probability is claimed. The leaderboard was last read at 12:53:21Z (E-P7-0) and was not re-read during P08.

**Missing inputs:** no consolidated P01–P07 package and no other agents' dossiers were received. The design uses only Agent CPX's own P01–P07 work and the official sources (20).

## The system in one paragraph
**Layer A (dev only, never shipped)** runs sqlglot's suite offline under coverage, audit hooks and AST/bytecode analysis at the pinned commit. It writes compact maps: zlib binary bitsets plus compact JSON, 221 KB for coverage (E-P8-1). The maps are committed as plain files.

**Layer B (the submitted image)** is a stdlib-only, single-process Python program that runs as `python -I -B /app/selector/main.py`. For each patch it:
1. parses the diff;
2. applies the hunks to the pinned source;
3. classifies the changed regions;
4. proves no-ops (T1);
5. selects tests by rules R1–R8 over the maps;
6. widens by uncertainty tier (L1 file users → L2 package users → L3 run-all);
7. packs the selection with a k-sweep LPT/exact packer;
8. emits one validated JSON line per commit.

Any internal error yields that commit's precomputed RUN_ALL line. Invalid output is never printed (13).

## Decisions
| Decision | Selection | Evidence class |
| --- | --- | --- |
| PRIMARY | **CPX-P**: coverage backbone + rules + T1 + tiers + widening + k-sweep packer; XC-lite OFF (D-49, 18 §3) | AD, resting on VF experiments; safety = HY until X-02/X-06 |
| BACKUP | **CPX-B**: no name graph or def BFS; class/module edits → `users(C)`/file users; same packer (D-50, 18 §4) | AD |
| Floor | file-level + run-all (P07 A) | AD |
| Build | offline maps committed; the Dockerfile clones sqlglot at the pinned commit and verifies the hash. Coverage in `docker build` is officially permitted but rejected for determinism (D-51). | VF rules + AD |
| Format | zlib binary bitsets; no pickle, marshal or SQLite (D-52) | VF (E-P8-1) |
| Structure | modules M0–M10, layered L0–L5, acyclic, stdlib only (D-53, 03/07) | AD, checked by X-14 |
| Ownership | A1–A7 per P04/P06 (16); 27-task DAG validated with 0 errors (D-63, 17) | VF (E-P8-4); hours = HY |

## Options A–J (P08 §6), detail in 18 §2
| Option | Verdict |
| --- | --- |
| A file-level | simplified to the floor/L1 |
| B imports | simplified to R4c/R6 |
| C AST | retained |
| D NameRTS | simplified to readers + def BFS |
| E coverage | retained as the backbone (function-level) |
| F fixtures | retained |
| G reachability | simplified to bounded BFS |
| H context pruning | evidence-backed parts only; heuristic pruning rejected |
| I risk fallback | retained, with the corrected cap |
| J scheduling | retained |

## New P08 evidence (own experiments, sandbox Python 3.14.8, not amd64)
- **E-P8-1:**
  - 6,958 unique line-level and 2,414 function-level coverage bitsets;
  - binary map 221,463 B zlib, decoding in 0.01 s CPU, vs JSON at 487 KB and 0.24 s.
- **E-P8-2:**
  - 30-commit analysis analogue in 0.44 s CPU;
  - 5 commits are AST-equal in their `.py` files. 3 are comment-only with no failures, and 2 also touch a fixture `.sql` and break, which supports T1's "no other file changed" condition.
- **E-P8-3:**
  - run-all costs 36,817 ms at k = 4;
  - 0/2000 LPT superset anomalies;
  - the median widening premium of 34,214 ms implies a break-even miss probability of 0.114 against the 300 s penalty;
  - 94 zero-ms tests.
- **E-P8-4:**
  - DAG valid;
  - critical path 19.5 h; total work 36.0 h;
  - **at the concurrency cap of 3 the makespan is 21.0 h vs 20.5 h available before the 2026-11-22T10:00Z freeze. This 0.5 h shortfall is recorded as R-62 and UE-12.**

## Corrections to earlier protocols (P07 text preserved)
- **D-57:** P07's "≈ 26k unique bitsets" was a row count. The real figures are 6,958 (line) and 2,414 (function).
- **D-55:** P07's T3 cap "cost(S) ≤ cost(ALL)" never binds under optimal packing. It is replaced by the widening ladder, the packer superset guard and the Δ/300 economics.
- **During P08:** I wrote `--cpus=8` for X-04 and fixed it to the official 2 cores / 4 GB.

## Biggest risks
- **R-56:** coverage blind spots (subprocess/multiprocessing), handled by X-12 and widening.
- **R-57:** import-time widening too broad, which costs score but not safety.
- **R-55:** GitHub clone unavailable at the final rebuild.
- **R-62:** the schedule.
- **R-61:** an export leak.

## Phase 2 entry
K00 → K03 contract freeze is the first milestone. The experiment order is X-04, X-08, X-02, X-06, X-12, X-13, …; detail in 19.

The kit's `make sample` is still not executed until A1 lifts the P02 boundary (UE-16).

## §17 acceptance checklist
| Gate item | Status | Where |
| --- | --- | --- |
| all P07 candidates considered | PASS | 18 §1 |
| one primary and one backup justified | PASS | 18 §3–5, D-49/D-50 |
| all product modules defined | PASS | 03, 07 |
| interfaces documented | PASS | 07 |
| build-time and runtime separated | PASS | 02, 04, 05, 15 |
| data structures specified | PASS | 08 |
| selection logic described | PASS | 09, 10 |
| scheduling integrated | PASS | 11, 12 |
| safety and fallback defined | PASS | 13 |
| official restrictions incorporated | PASS | 14 (C1–C13) |
| agent ownership allocated | PASS | 16 |
| task DAG complete | PASS (validated, with the 0.5 h shortfall flagged) | 17, E-P8-4 |
| Phase 2 can begin without inventing missing architecture | PASS, with 16 explicit open decisions (each has a default) | 19, 20 |

## File map
| File | Contents |
| --- | --- |
| 01 | decisions D-49…D-64 |
| 02 | system context |
| 03 | components |
| 04 | build pipeline |
| 05 | runtime pipeline |
| 06 | data flow |
| 07 | interface contracts |
| 08 | data structures |
| 09 | selection algorithm |
| 10 | graphs |
| 11 | scheduling |
| 12 | budget |
| 13 | fallback |
| 14 | compliance |
| 15 | directory layout |
| 16 | ownership |
| 17 | DAG |
| 18 | primary/backup |
| 19 | Phase 2 blueprint |
| 20 | unresolved decisions |

`tools/` and `evidence/` hold the reproducible probes. `diagrams/` holds the rendered Mermaid diagrams.
