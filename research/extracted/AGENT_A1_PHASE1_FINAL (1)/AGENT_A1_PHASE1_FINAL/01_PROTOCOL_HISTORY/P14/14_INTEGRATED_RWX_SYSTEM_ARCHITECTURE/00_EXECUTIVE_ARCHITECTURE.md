# P08 Executive Architecture — Integrated RWX System

**Protocol:** P08
**Date:** 2026-11-21
**Classification:** PRIMARY ARCHITECTURE SPECIFICATION

---

## 1. Mission

P08 consolidates all P01-P07 intelligence into one coherent, implementable engineering architecture for the RWX Blast Radius competition. This is the blueprint from which Phase 2 implementation proceeds.

---

## 2. System Overview

The RWX Blast Radius selector is a two-layer system:

**LAYER A — Build-Time Intelligence Pipeline:**
Runs during Docker build (10-minute limit). Parses the sqlglot codebase, records baseline test coverage, builds dependency graphs, and serialises compact metadata artifacts.

**LAYER B — Runtime Execution Engine:**
Runs during evaluation (3-minute practice / 4.5-minute final for 30 commits). Loads precomputed maps, parses patches, selects tests via multi-layer fusion with uncertainty fallback, schedules workers, and outputs valid JSON.

---

## 3. Primary Architecture: D+E+F (Confirmed from P07)

| Component | Role | Evidence |
|---|---|---|
| D — Hybrid Coverage-Graph Selection | Determine WHICH tests to run | Coverage (precision) + Import (module safety) + NameRTS (symbol safety) + Call Graph (supplementary) |
| E — Uncertainty-Aware Fallback | Prevent 300-second miss penalty | Tiered risk classification with conservative fallback |
| F — Dynamic Worker Scheduling | Minimise worker penalty and makespan | Greedy LPT with per-commit dynamic worker count |

---

## 4. Ten Runtime Modules

| Module | Responsibility | Input | Output |
|---|---|---|---|
| M1 — Input Validator | Validate environment and inputs | tests.json, patches/ | Validated context or fatal error |
| M2 — Patch Parser | Parse unified diffs | patch file bytes | ChangeSet (files, lines, symbols) |
| M3 — Change Intelligence | Classify change type and risk | ChangeSet | Enriched ChangeSet with risk flags |
| M4 — Dependency Graph Engine | Load and query precomputed graphs | ChangeSet + maps | Reachable test candidates |
| M5 — Impact Analysis | Propagate change impact | ChangeSet + graph queries | Impacted test set per layer |
| M6 — Test Selection | Fuse layers and apply fallback | Per-layer test sets + risk level | Final selected test set |
| M7 — Risk & Fallback | Conservative expansion for uncertainty | ChangeSet + risk thresholds | Additional tests or ALL tests |
| M8 — Worker Scheduler | Assign tests to workers | Selected tests + durations | Worker assignments |
| M9 — Output Serializer | Produce valid JSON output | Selected tests + worker assignments | JSON line per commit |
| M10 — Internal Validation | Validate all outputs | results.json | Pass/fail with diagnostics |

---

## 5. Six Build-Time Artifacts

| Artifact | Size | Purpose | Consumer |
|---|---|---|---|
| coverage_map.json | 100-500 KB | Function-to-test execution mapping | M5 (Impact Analysis) |
| import_graph.json | 50-100 KB | Module-to-importing-tests mapping | M5 (Impact Analysis) |
| name_rts_graph.json | 200-500 KB | Bipartite code-element/name graph | M4 (Graph Engine) |
| call_graph.json | 100-300 KB | Function caller-callee relationships | M5 (Impact Analysis) |
| fixture_map.json | 10-50 KB | Fixture-to-affected-tests mapping | M7 (Risk & Fallback) |
| risk_thresholds.json | < 1 KB | Calibrated risk classification rules | M3 (Change Intelligence) |

---

## 6. Key Design Decisions

1. **All heavy analysis at build time.** Runtime only loads JSON and performs lookups/traversals.
2. **Monotonic selection.** Each layer adds tests; none removes. Defense in depth.
3. **Safety over precision.** The 300-second miss penalty makes over-selection always preferable.
4. **1 worker is optimal for most commits.** The 2000ms penalty dominates for typical test durations.
5. **Function-level coverage granularity.** Best balance of precision, build time, and map size.
6. **NameRTS handles Python dynamic features.** Avoids the 49% call-graph incompleteness problem.
7. **Deterministic everything.** Fixed tie-breaking, no randomness, no time-dependent logic.

---

## 7. Projected Performance

| Metric | Target | Basis |
|---|---|---|
| Zero misses | 30/30 commits | Uncertainty fallback + defense in depth |
| Selected test reduction | 70-75% vs full suite | Coverage precision + NameRTS symbol-level |
| Average workers per commit | 1.1-1.3 | Dynamic selection saves 60-100s total |
| Selector runtime (30 commits) | < 12 seconds | Precomputed maps + efficient data structures |
| Build time | < 10 minutes | Parallel test execution + AST parsing |
| Total score | 400-450 seconds | Mathematical projection from scoring analysis |

---

## 8. Backup Architectures

| Backup | Trigger | Expected Score |
|---|---|---|
| A+E+F (simplified) | Coverage build fails | 500-700s |
| C+F (NameRTS-only) | Coverage + import insufficient | 550-750s |
| All tests, 1 worker | Time running out | ~1,600s (safe) |

---

## 9. Phase 2 Readiness

The architecture is fully specified with:
- 10 runtime module contracts
- 6 build-time artifacts with schemas
- Complete pseudocode for all algorithms
- 12 Phase 2 experiments with go/no-go criteria
- 11 failure scenarios with mitigations
- Full compliance audit
- 3 backup plans

**Phase 2 implementation can begin immediately.**
