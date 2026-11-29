# 03 — Component Architecture
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

Evidence tags (P08 §15): **[VF]** VERIFIED · **[RS]** RESEARCH-SUPPORTED · **[AD]** ARCHITECTURAL DECISION · **[HY]** HYPOTHESIS · **[UN]** UNRESOLVED · **[RJ]** REJECTED.

## 1. Two layers, one product
| Layer | Where it runs | What it produces | Ships in the image? |
| --- | --- | --- | --- |
| **A — build-time intelligence** | offline, in the dev repo, inside `python:3.13-slim@sha256:e48f59cd…` on linux/amd64 (GitHub x64 runner), with `requirements.lock` installed, `SKIP_INTEGRATION=0` and the pinned checkout on `PYTHONPATH`. These are the labelling conditions stated in the kit README (S-186) [VF]. | `product/maps/*`: plain files committed to the submission repo, as the README says: "commit maps as plain files" (S-186) [VF] | the generated maps only; the builders do **not** ship [AD D-51] |
| **B — runtime engine** | the grader container: `--network none --cpus 2 --memory 4096m --read-only --tmpfs /tmp:64m --pids-limit 256 --user 65534:65534` (kit Makefile) [VF] | one JSON line per commit on stdout | yes: `selector/` (stdlib only, D-19) + `maps/` + the pinned sqlglot source tree cloned in the Dockerfile |

Development-time agent infrastructure (the 9 parts, P06) is a third layer that **never** ships (D-19, D-34, D-59). See 16 and 19.

## 2. Runtime modules
| ID | Module (file) | One-line responsibility | Layer |
| --- | --- | --- | --- |
| M0 | driver (`main.py`) | batch loop: per commit M2→M9 with an error boundary; owns stdout | L5 |
| M1 | input & environment validator (`env.py`) | load and validate `tests.json`, the commit list, maps and source tree; select the run mode | L1 |
| M2 | patch parser (`patchparse.py`) | bytes → `ChangeSet`; in-memory hunk application; never raises past its API | L1 |
| M3 | change intelligence (`change.py`) | `ChangeSet` → typed `RegionChange`s; T1 no-op proof; flags dynamic features | L2 |
| M4 | dependency & graph store (`maps.py`) | read-only queries over the build artifacts (coverage, spans, names, def-graph, imports, fixtures, tests) | L1 |
| M5 | impact analysis (`impact.py`) | regions → direct and transitive evidence (rules R1–R6, R8 triggers) | L2 |
| M6 | test selection (`select.py`) | evidence → candidate set with reason codes; dedup; id validation | L2 |
| M7 | risk & fallback (`risk.py`) | tier decision T1/T2/T3/T4 → EMPTY / SELECT / WIDEN_L1 / WIDEN_L2 / RUN_ALL | L3 |
| M8 | worker scheduler (`pack.py`) | k-sweep LPT/exact packing, zero-ms and slack fill, superset guard | L1 |
| M9 | output serializer (`emit.py`) | `Assignment` → one compact ASCII JSON line | L1 |
| M10 | internal validation & error control (`guard.py`) | stage contracts, SCORING.md line check, precomputed RUN_ALL line, diagnostics | L4 |
| — | shared types (`model.py`) | frozen dataclasses and enums only; no logic | L0 |
| (opt) | XC-lite (`xc.py`, K22) | optional execute-to-certify, gated by X-01; **not in the primary image** | L3 |

## 3. Module dependency graph (imports): acyclic by construction [AD D-53]
```mermaid
flowchart BT
  model[model.py L0]
  env[M1 env] --> model
  pp[M2 patchparse] --> model
  maps[M4 maps] --> model
  pack[M8 pack] --> model
  emit[M9 emit] --> model
  change[M3 change] --> pp
  change --> maps
  impact[M5 impact] --> maps
  select[M6 select] --> maps
  risk[M7 risk] --> pack
  risk --> maps
  guard[M10 guard] --> pack
  guard --> emit
  main[M0 main] --> env & pp & change & impact & select & risk & pack & emit & guard & maps
```
Rule: a module may import only modules on a strictly lower layer (L0 < L1 < L2 < L3 < L4 < L5). The CI test X-14 parses every `import` with `ast` and fails on any same-layer or upward edge. Cycles are therefore impossible, and the test checks this mechanically, not by convention.

## 4. Component responsibilities in one picture
```mermaid
flowchart LR
  subgraph A[Layer A - offline build, dev repo]
    SRC[(sqlglot @ eb11aec)] --> B1[span/name/def/import builder]
    SRC --> B2[coverage runner: per-test contexts, subprocess and multiprocessing aware]
    SRC --> B3[audit-hook open/listdir tracer]
    B1 & B2 & B3 --> PK[map packer + MANIFEST]
  end
  PK -->|git commit, plain files| MAPS[(product/maps)]
  subgraph B[Layer B - grader container]
    M1 --> M2 --> M3 --> M5 --> M6 --> M7 --> M8 --> M9
    M4 -. queries .-> M3 & M5 & M6 & M7
    M10 -. checks .-> M2 & M3 & M5 & M6 & M7 & M8 & M9
  end
  MAPS --> M4
```

## 5. Why these boundaries
- **The M3 / M5 / M6 / M7 split is the safety audit trail.** M3 says what changed, M5 what evidence exists, M6 which tests, and M7 how much to trust it. A miss in evaluation can then be attributed to one module and one rule code (needed for X-02 per-stratum analysis).
- **M4 is the only place that knows the artifact formats.** Builders and the runtime agree through the schema frozen at K03 (17). A format change touches M4 and the packer only.
- **M8 has no knowledge of evidence.** It packs any set it is given and can prove "superset at ≤ cost" (11). That keeps scheduling testable by brute force (X-08).
- **M10 owns the fallback line.** It is computed once per batch before any commit is processed. Even a crash inside M2–M8 still yields a valid, conservative line (13).
- **No graph framework, no database.** Every graph is an adjacency list or a bitset table in memory (08, 10). This follows P08's "Avoid unnecessary graph frameworks" and the measured map size (E-P8-1: 221 KB compressed coverage).
