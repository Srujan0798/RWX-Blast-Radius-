# Research-to-RWX Engineering Hypotheses

These are proposed experiments, not selected implementation decisions.

## H1 — Baseline coverage + import + fixture map union

**Mechanism:** build allowed baseline maps connecting tests to files/lines and importing/fixture dependencies; patch analysis maps changed files/regions to tests.

**Benefit hypothesis:** stronger safety and more useful selectivity than a single coarse file map.

**Risk:** baseline traces only observe tested paths; instrument overhead and map granularity may be material.

**Phase 2 test:** compare each map and their union against the official sample scorer; record missed failing test IDs, metadata size and build cost.

## H2 — NameRTS-inspired bipartite dependency graph

**Mechanism:** code-element nodes (module/class/function/shared variable) and name nodes; definition/use edges; import visibility; reachability from changed elements to test-observed names.

**Benefit hypothesis:** reduces over-selection from eager imports without relying solely on a conventional call graph.

**Risk:** dynamic Python semantics, callback/external library edges and shared state may be omitted; paper reports rare misses.

**Phase 2 test:** AST/name graph vs import-only and coverage-only selectors; evaluate context pruning ablation and dynamic edge cases.

## H3 — Conservative uncertain-edge widening

**Mechanism:** classify constructs and patch types that are difficult to resolve; if uncertain, include a broad package/import closure or full suite.

**Benefit hypothesis:** reduce 300-second miss risk while retaining selective behavior on well-understood changes.

**Risk:** over-triggering may erase score improvements.

**Phase 2 test:** track fallback frequency, missed failures and score for several fallback scopes.

## H4 — Structural handling of dynamic features

**Mechanism:** identify `importlib`, reflective access, decorators/registries, monkey patching, dynamic execution, external callbacks, global/shared-state edits and class hierarchy changes; widen selection.

**Benefit hypothesis:** protects cases where static name/call graph is incomplete.

**Risk:** broad rules may over-select; project-specific occurrences are unknown until starter review.

**Phase 2 test:** inspect base repository and sample patches; add focused fixtures/validation cases.

## H5 — Worker-count sweep with LPT

**Mechanism:** for a fixed selected set, sort tests by descending recorded duration and assign each to the currently least-loaded worker. Compare k=1..8; include the 2-second worker charge and measured process CPU seconds.

**Benefit hypothesis:** reduce makespan while avoiding unnecessary worker startup/CPU overhead.

**Risk:** LPT optimizes makespan, not full RWX score; actual process CPU/overhead may dominate.

**Phase 2 test:** benchmark all k values and compare actual official score, wall time, CPU, memory and reproducibility.

## H6 — Compact deterministic data structures

**Mechanism:** integer IDs, adjacency arrays/dicts, reverse indexes and bitsets for test sets/coverage.

**Benefit hypothesis:** lower startup, traversal and memory cost than a heavy graph framework.

**Risk:** serialization and update complexity.

**Phase 2 test:** compare memory, load time, traversal and output determinism.

## H7 — Python interpreter/version pinning

**Mechanism:** derive any bytecode metadata with the exact competition Python runtime and pin build dependencies; alternatively avoid bytecode-derived artifacts if build/runtime parity cannot be proved.

**Benefit hypothesis:** prevent silent graph inconsistency.

**Risk:** official Python version not established in online-only P05 context.

**Phase 2 test:** inspect Docker image and run interpreter/version compatibility checks.

## H8 — Held-out sample validation and ablation

**Mechanism:** split public sample commits into design and held-out groups before threshold tuning; measure ablations by edge family and fallback.

**Benefit hypothesis:** detect overfitting and isolate real contributions.

**Risk:** small sample may not represent final unseen patch distribution.

**Phase 2 test:** compare train vs held-out miss count and score; record confidence and limitations.

## H9 — Avoid low-value test prioritization

**Mechanism:** focus on set selection and worker assignment; only explore ordering if scorer experiments reveal an effect.

**Benefit hypothesis:** protect engineering time for the actual objective.

**Risk:** undocumented execution effects could exist.

**Phase 2 test:** reorder identical worker sets and compare official score/CPU; if identical, stop TCP investigation.
