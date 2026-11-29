# IMPLEMENTATION SEQUENCE (P11 §10.D) — recommended module order

Authoritative graph: 08_INTEGRATED_SYSTEM_DESIGN/17_IMPLEMENTATION_TASK_DAG.md (T-01..T-24
with owners, tiers, acceptance, validation). This file restates the order + dependencies
for the local engineering environment; nothing here supersedes that DAG.

## Stage order (dependency-driven)

1. T-01 architecture freeze (AG-1) -> signed contracts (07_). Nothing codes before this.
2. T-02 repo scaffold + CI amd64 (AG-7) -> g0.
3. T-03 replay harness `just replay` reproducing kit ground truth (AG-7) -> g1;
   UNBLOCKS everything else.
4. PARALLEL BLOCK A (after T-03): T-04 parser A/B (AG-6) || T-05 static pass B3
   (AG-5, maps A3/A5/A6/A7) || T-06 labeled run B4 (AG-5, AN[t] capture) ||
   T-07 fixture map B5 (AG-5) || T-09 calibration B6 (AG-3).
5. T-08 B7 serializer + format freeze (AG-5/AG-6) — CONTRACT FREEZE BOTTLENECK;
   nothing downstream merges before it.
6. Runtime chain: T-10 M1 validator/loader -> T-11 M2 patch parser -> T-12 M3 change
   intelligence -> T-13 M4 graph engine -> T-14 M5 impact engine -> T-15 M6 selection
   engine -> T-16 M7 risk/fallback (gate decision) -> T-17 M8 scheduler (no map dep;
   can start at T-08) -> T-18 M9 serializer + M10 guard.
7. T-19 SENTINEL+PIVOT backup build (branches EARLY off T-03/T-10 — deliberately OFF
   the critical path) -> EARLY SUBMISSION (D-016).
8. T-20 INTEGRAL integration + ablation -> T-21 mutant corpus -> T-22 CPU/wall
   measurement -> T-23 unseen-kind stress -> T-24 package freeze + submission ladder.

## Critical path (P08 analysis, preserved)

T-01 -> T-02 -> T-03 -> T-06 -> T-08 -> T-13 -> T-14 -> T-15 -> T-16 -> T-18 -> T-20 ->
T-21 -> T-22 -> T-24. High-risk tasks: T-05/T-06 (AN[t] semantics, UQ-20), T-12
(structural-flag soundness, UQ-22), T-16 (gate calibration, R-032), T-21 (corpus time).

## Priority classes (P11 §11)

P0 essential: T-01..T-03, T-08, T-10, T-11, T-16, T-17, T-18, T-19 (backup submission),
T-24. P1 competitive advantage: T-05..T-07, T-12..T-15, T-20. P2 optimization: T-21,
T-22, T-09 calibration. P3 optional: gate ON (only after E-08/E-12/E-14), LANCE
(two-key activation), function-granularity L2.
