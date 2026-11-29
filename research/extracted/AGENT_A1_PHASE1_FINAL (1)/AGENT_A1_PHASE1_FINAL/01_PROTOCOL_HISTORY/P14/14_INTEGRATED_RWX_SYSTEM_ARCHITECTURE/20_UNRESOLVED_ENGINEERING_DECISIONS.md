# Unresolved Engineering Decisions

**Protocol:** P08
**Date:** 2026-11-21

---

## U01: Coverage Build Feasibility
**Question:** Can the full sqlglot test suite execute with pytest-cov within the build environment in under 8 minutes?
**Status:** UNRESOLVED
**Resolution:** E1 (Phase 2 experiment)
**Impact:** CRITICAL — Blocks coverage map generation

## U02: Function-Level vs Line-Level Coverage Recall Gap
**Question:** Does function-level coverage achieve >= 95% of line-level coverage recall for sqlglot?
**Status:** UNRESOLVED
**Resolution:** E8 (Phase 2 experiment)
**Impact:** HIGH — Affects precision vs build time tradeoff

## U03: NameRTS Pruning Effectiveness
**Question:** Does context-aware pruning maintain >= 95% recall while significantly reducing over-selection?
**Status:** UNRESOLVED
**Resolution:** E6 (Phase 2 experiment)
**Impact:** HIGH — Affects NameRTS layer value

## U04: Call Graph Marginal Contribution
**Question:** Does the call graph layer add >= 2% additional recall beyond coverage + import + NameRTS?
**Status:** UNRESOLVED
**Resolution:** E9 (Phase 2 experiment)
**Impact:** MEDIUM — Affects whether to keep or drop Layer 4

## U05: Risk Threshold Calibration
**Question:** Can thresholds be calibrated to achieve zero misses on all 30 sample commits with < 50s over-selection penalty?
**Status:** UNRESOLVED
**Resolution:** E5 (Phase 2 experiment)
**Impact:** CRITICAL — Affects safety guarantee

## U06: Multi-Layer Union Recall
**Question:** Does the union of all 4 layers achieve >= 90% recall on the 30 sample commits?
**Status:** UNRESOLVED
**Resolution:** E4 (Phase 2 experiment)
**Impact:** CRITICAL — Validates core architecture

## U07: Worker Scheduling Savings
**Question:** Does dynamic worker selection save >= 20s total over the best fixed strategy on real data?
**Status:** UNRESOLVED
**Resolution:** E7 (Phase 2 experiment)
**Impact:** MEDIUM — Affects scheduling strategy

## U08: Synthetic Patch Robustness
**Question:** Does the selector handle all 10 synthetic patch types without crashes or invalid output?
**Status:** UNRESOLVED
**Resolution:** E10 (Phase 2 experiment)
**Impact:** HIGH — Affects submission safety

## U09: Docker Build Reproducibility
**Question:** Does a clean Docker build from scratch produce a working selector within 10 minutes?
**Status:** UNRESOLVED
**Resolution:** E12 (Phase 2 experiment)
**Impact:** CRITICAL — Blocks submission

## U10: Real Test Duration Distribution
**Question:** What is the actual distribution of test durations in sqlglot? How skewed are they?
**Status:** UNRESOLVED
**Resolution:** Inspect tests.json during Phase 2
**Impact:** MEDIUM — Affects scheduling optimization accuracy

## U11: Decorator Change Propagation
**Question:** Do decorator definition changes in sqlglot affect tests that are not caught by coverage or name propagation?
**Status:** UNRESOLVED
**Resolution:** E10 synthetic patch testing
**Impact:** HIGH — Potential miss vector

## U12: Dynamic Import Usage in sqlglot
**Question:** Does sqlglot use dynamic imports (importlib, __import__) that would bypass static import analysis?
**Status:** UNRESOLVED
**Resolution:** Code inspection during Phase 2
**Impact:** MEDIUM — Affects import graph completeness
