# 00 — EXECUTIVE ARCHITECTURE

P08 FILE 00 | AGENT A1 | 2026-11-21 | Protocol: P08 — Integrated RWX System Architecture & Engineering Blueprint.
Status: ARCHITECTURE CONSOLIDATION — one coherent system design for Phase 2 implementation. No final implementation generated (protocol §1).
Evidence classes used (per P08 §15): VERIFIED / RESEARCH-SUPPORTED / HYPOTHESIS / DECISION / UNRESOLVED / REJECTED.
Consolidated-input statement (§2): the P01–P07 dossier IS available in-tree (08_, 08_RWX_, 09_, 10_, 11_, 12_, 13_ directories; verified live re-checks S047/S048 recorded in P07). No agent conclusions were invented; the P07 candidate set is used exactly as filed in 13_/02.

---

## 1. What this dossier is

The engineering blueprint of ONE system: a build-time intelligence pipeline (Layer A, 9 steps, 8
committed artifacts) feeding a single-process runtime engine (Layer B, 10 modules) that converts each
competition patch into one valid JSON line of worker assignments, optimized for the official score
`simulated + CPU` under the official constraints (VERIFIED: S005/S002/S047).

## 2. Resolution of the P07 candidates (full analysis in 18_)

| P07 candidate | Disposition in P08 | Where |
| --- | --- | --- |
| SENTINEL | RETAINED as **BACKUP architecture** and as layers L1/L2b/L1f inside primary | 18_ §3 |
| SCRYER | ABSORBED: its AST changed-symbol analysis becomes part of build pass B3 + runtime M3; standalone form REJECTED (unsafe alone) | 18_ §2 |
| NAMER | RETAINED as layer L2 (static core: bipartite name graph + checksums + Visible scoping + P07 string-literal edges); runtime probes REJECTED (contract+CPU) | 18_ §2 |
| BULWARK | RETAINED as the PRIMARY selection core (evidence union) | 18_ §1 |
| LANCE | RETAINED as a config flag, OFF by default, corpus-gated (E-14/E-17) | 18_ §2 |
| AEGIS | RETAINED as tier policy M6/M7 + calibrated empty-plan gate (θ0 = 6.15%, DECISION AD-09) | 07_/09_ |
| PIVOT | RETAINED as module M8, exact per-W scheduling (DECISION AD-08) | 11_ |
| INTEGRAL | BECOMES the PRIMARY architecture, decomposed into the 10 modules of §4 | 18_ §1 |

## 3. The system at a glance

```
LAYER A (build, free compute, sanctioned by rules)
  B1 clone pin → B2 install (requirements.lock) → B3 static pass (AST+bytecode → A3/A5/A6/A7)
  → B4 labeled suite run (coverage + AN[t] → A1/A2) → B5 fixture closure (A4)
  → B6 calibration (A8, dev/build corpus) → B7 compact serialization → B8 validation → B9 packaging

LAYER B (runtime, charged CPU, single process, zero subprocesses)
  M1 validator → M2 patch parser → M3 change intelligence → M4 graph/index engine (read-only)
  → M5 impact accumulation (L1..L3) → M6 test selection (tiers+union+dedupe)
  → M7 risk & fallback (R-rules, triggers, gate) → M8 worker scheduler (exact W)
  → M9 output serializer → M10 internal guard (fail-safe full-suite emission)
```

Layer contract: **everything ambiguous is resolved at build time (free); runtime is lookup-only
arithmetic whose CPU is score.** Nothing crosses the boundary except patch bytes and tests.json.

## 4. The ten runtime modules (one line each; full contracts in 07_)

| Module | Responsibility | Owner (AG) |
| --- | --- | --- |
| M1 Input/Environment Validator | load tests.json, enumerate patches, artifact integrity | AG-7 |
| M2 Patch Parser | unified diff → ChangeSet (files, hunks, statuses) | AG-6 |
| M3 Change Intelligence | classify files, changed elements via checksums, structural/import-safety flags | AG-6 |
| M4 Dependency & Graph Engine | read-only in-memory indexes (coverage/import/name/fixture) + traversals | AG-5 build, AG-6 load |
| M5 Impact Analysis Engine | per-layer evidence accumulation (L1, L1b, L2, L2b, L1f, L3) | AG-6 |
| M6 Test Selection Engine | tier union + dedupe → candidate set S + audit trail | AG-6 |
| M7 Risk & Fallback Engine | R-rules, trigger expansion, empty-plan gate, defensive floor | AG-6 (policy: AG-1/AG-4) |
| M8 Worker Scheduler | exact W=1..8 evaluation + deterministic LPT-family assignment | AG-6 |
| M9 Output Serializer | one valid JSON line per commit; contract enforcement | AG-6 |
| M10 Internal Validation & Error Control | per-commit guard; exception → full-suite plan; batch fail-safe | AG-6/AG-7 |

No circular dependencies: M1→M2→M3→{M4,M5}→M6→M7→M8→M9, with M10 wrapping M2..M9 per commit
(dependency graph in 03_ §4).

## 5. Budget summary (detail in 12_)

| Budget | Value | Basis |
| --- | --- | --- |
| Artifacts (committed, plain files) | ≤ ~11 MB target of the 20 MB cap | 04_ §4 register |
| Runtime CPU | ≤ 10 s per batch target, 20 s hard cap | D-038; CPU charged 1:1 |
| Runtime wall | ≤ 3.6 min practice / ≤ 4.5 min final incl. ≥20% margin | E-19 gate |
| Runtime memory | ≤ 200 MB RSS est. (4 GB available) | 08_ §6 |
| Startup (artifact load) | ≤ 1.5 s | 12_ §3 |
| Per-commit analysis | ≤ 0.25 s avg (H-B1: ~60 final commits) | 12_ §3 |
| stdout | ≤ 0.5 MB worst case (cap 2 MB) | 13_ §4 |

## 6. Deliverable map (protocol §16 checklist → files)

1 End-to-end architecture → 00/03; 2 Primary+backup → 18; 3 Build pipeline → 04; 4 Runtime modules → 05/07;
5 Interface contracts → 07; 6 Graphs & data structures → 08/10; 7 Selection & fallback → 09/13;
8 Scheduling → 11; 9 Performance budget → 12; 10 Error & recovery → 13; 11 Compliance → 14;
12 Directory structure → 15; 13 Agent ownership → 16; 14 Task DAG → 17; 15 Decision register → 01;
16 Phase 2 blueprint → 19; 17 Dossier update → ledgers; 18 Manifest → MANIFEST.json (regenerated).

## 7. Acceptance-gate posture (§17)

All P07 candidates considered (§2, 18_); primary + backup justified (18_); all modules defined (07_);
interfaces documented (07_); build/runtime separated (04_/05_); data structures specified (08_);
selection logic (09_); scheduling integrated (11_); safety/fallback (13_); official restrictions (14_);
ownership (16_); DAG complete (17_); Phase 2 startable without inventing architecture (19_).
Explicit non-claim: neither architecture is benchmark-validated; both are DECISION/HYPOTHESIS-class
until E-11..E-20 run (protocol §6 final line honored).
