# 07 — GRAPH ENGINEERING MAP

P04 FILE 07 | AGENT A1 | 2026-11-21 | Every candidate graph specified per P04 Section 4/6: nodes, edges, direction, weights, construction, storage, computation cost, expected accuracy benefit. Rule: avoid unnecessary graph complexity - G4/G6 are deliberately limited, G7 is dev-time only.

## Product-time graphs (permitted artifacts; plain files inside the 20 MB repo budget)

### G1 — Module import graph
- **Nodes:** Python modules/files of pinned sqlglot (verified scale: sqlglot/ = 184
  files, 89,383 lines). **Edges:** import statements, direction importer -> imported,
  transitive closure precomputed. **Weights:** none.
- **Construction:** grimp (or ast walk) at build time; closure via BFS.
- **Storage:** JSON dict module -> transitive imports (or bitset rows); ~MB scale.
- **Computation cost:** seconds at build (free); lookup at run time.
- **Accuracy benefit:** import-only changes (common patch kind) get full recall via
  reverse-closure; Ekstazi's lesson: file-level + cheap bookkeeping wins end-to-end.

### G2 — Test -> source coverage map (THE pivotal artifact)
- **Nodes:** 1,620 tests x source files. **Edges:** test executed code in file
  (statement/branch arcs), direction test -> file; aggregated per test.
- **Construction:** ONE build-time instrumented run of the full suite (103 s) with
  coverage.py `--parallel-mode` + `dynamic_context = test_function`; SQLite ->
  combine -> invert to file -> tests (and optionally line/arc -> tests).
- **Storage:** inverted table as compact JSON/binary; KB-MB scale.
- **Computation cost:** minutes at build (free, inside the 10-min window); the build
  that runs the suite is explicitly sanctioned by the track page ("You may install
  sqlglot and run its tests during the build to make coverage or import maps").
- **Accuracy benefit:** dynamic-grade precision at ZERO decision-time cost - resolves
  the STARTS static-vs-dynamic trade-off in our favor; primary selector input.

### G3 — Change-impact closure (selection policy)
- **Nodes:** files (source + test + fixture classes). **Edges:** union of G1 closure
  and G2 inverse coverage; direction changed-file -> candidate tests.
- **Construction:** build-time tables; run-time = parse patch -> changed files ->
  union(coverage-tests, import-reverse-closure-tests) -> select.
- **Weights:** none at selection; LPT uses recorded durations separately.
- **Cost:** set intersections, milliseconds.
- **Benefit:** the safety backbone; miss=0 target on sample + mutants.

### G4 — Symbol-level refinement (OPTIONAL, build-time only)
- **Nodes:** functions/classes; **Edges:** defs/uses and optional call edges (PyCG).
  **Direction:** def/use edges; **Weights:** none.
- **Construction:** ast walk (defs, per-function line ranges); PyCG call graph optional
  (0.38 s/kLoC -> ~10-20 s here, free at build).
- **Caveat (verified):** PyCG recall ~69.9% -> NEVER the safety mechanism; refinement
  may only narrow what G2/G3 already prove, never widen omissions.
- **Benefit:** supports operand-bounded comparison narrowing (P03 opportunity #2) by
  identifying comparison sites touched by a patch.

### G5 — Fixture/data-file dependency map
- **Nodes:** data/fixture files + tests; **Edges:** test reads file (build-time
  observation via coverage contexts + import-time attribution + open-tracking at
  build); direction file -> reader-tests.
- **Cost:** one extra instrumented pass at build; trivial lookups at run time.
- **Benefit:** recall-critical for fixture-kind patches (8/30 sample are fixture-kind);
  P03 opportunity #10.

## Scheduling policy (not a stored graph)

### G6 — Worker packing (LPT on recorded durations)
- Input: selected tests with recorded seconds (tests.json is the official duration
  map; arithmetic in whole ms). Sort desc, assign to least-loaded worker; evaluate
  k=1..8 and keep cost = max_load + 2k minimal (integer-ms arithmetic).
- **Guarantee:** Graham LPT bound 4/3 - 1/(3m) (m=8 => ~1.29x OPT); the 28.8 s max
  test dominates the ideal ~13 s balance, so LPT is near-optimal here (P03 file 08).
- **Benefit:** 2-15 s vs naive splits; free-capacity packing (small tests ride under
  the busiest worker's shadow at zero marginal duration cost).

## Dev-time only

### G7 — Agent task DAG (sprint orchestration)
- Nodes: AG tasks; edges: dependencies (AG-6 after map contract; AG-4 gates).
- Lives in TASK_GRAPH.md + the just taskfile; never ships.

## Explicit complexity discipline

Graphs NOT built: source-file graph beyond G1 (redundant), full program dependence
graph / slicing SDG (Python SDG tooling immature; PyCG recall disqualifies safety use;
Horwitz-Reps-Binkley machinery unjustified at file-level economics), test-execution
graph at run time (no run-time execution). Every stored artifact must be derivable
from the pinned commit (coverage/imports/fixtures) - the officially permitted classes
- and documented in RULE_PROVENANCE.md for the audit.

## Verification plan

A/B on replay: full-suite baseline vs map-based selection on 30 sample commits + ~50
synthetic mutants; metrics: simulated s, CPU s, misses (must be 0), per-kind recall.
Maps regenerated deterministically; byte-identical rebuild asserted in CI.
