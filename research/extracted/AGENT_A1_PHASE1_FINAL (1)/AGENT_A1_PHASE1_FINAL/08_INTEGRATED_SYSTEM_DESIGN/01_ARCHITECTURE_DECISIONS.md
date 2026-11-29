# Architecture Decision Register

**Protocol:** P08
**Date:** 2026-11-21

---

## AD01: Two-Layer System (Build-Time + Runtime)

**Problem:** How to perform complex analysis within severe runtime constraints?
**Options:**
- A: All analysis at runtime (simple, but slow and may exceed time limit)
- B: All analysis pre-built and committed (fast runtime, but large repo)
- C: Two-layer system — build-time analysis generates compact maps, runtime loads and queries (balanced)
**Selected:** C
**Evidence:** VERIFIED — Official rules permit precomputed baseline-derived maps. Build time is 10 minutes. Runtime is 3-4.5 minutes for 30 commits.
**Rejected:** A (too slow), B (repo size risk with large maps)
**Compliance:** PERMITTED — All artifacts derived from baseline codebase only.
**Performance:** Build: 6-10 min. Runtime: < 12 sec for 30 commits.
**Unresolved:** None.
**Conditions for reconsideration:** If Docker build environment lacks resources for test execution.

---

## AD02: Function-Level Coverage Granularity

**Problem:** What coverage granularity balances precision, build time, and map size?
**Options:**
- A: Line-level (highest precision, ~10x larger maps, slower build)
- B: Function-level (good precision, compact maps, fast build)
- C: File-level (lowest precision, smallest maps, fastest)
**Selected:** B
**Evidence:** RESEARCH-SUPPORTED — TSE 2021 Python TIA study. HYPOTHESIS — Function-level within 5% recall of line-level for sqlglot (E8 will validate).
**Rejected:** A (build time and map size concerns), C (insufficient precision)
**Compliance:** PERMITTED — Coverage recording is a standard testing practice.
**Performance:** Map size: 100-500 KB. Build time: 5-8 min.
**Unresolved:** E8 will validate the 5% recall gap assumption.
**Conditions for reconsideration:** If E8 shows > 5% recall gap, switch to line-level.

---

## AD03: Monotonic Multi-Layer Selection

**Problem:** How to combine multiple selection mechanisms safely?
**Options:**
- A: Weighted voting (risky — a layer with zero weight could hide a true dependency)
- B: Intersection (unsafe — requires ALL layers to agree, misses if any layer is incomplete)
- C: Union with monotonic expansion (safe — each layer adds tests, none removes)
**Selected:** C
**Evidence:** VERIFIED — Rothermel & Harrold 1997: safety is preserved under union. Mathematical proof in P07 scoring analysis.
**Rejected:** A (non-deterministic, hard to calibrate), B (unsafe — misses if one layer is incomplete)
**Compliance:** PERMITTED — General algorithmic approach.
**Performance:** Slightly larger selected sets, but safety guaranteed.
**Unresolved:** Layer overlap measurement (E4).
**Conditions for reconsideration:** If union over-selects catastrophically (> 90% of full suite), investigate layer redundancy.

---

## AD04: NameRTS as Core Python-Specific Layer

**Problem:** How to handle Python dynamic features (decorators, dynamic dispatch) that static call graphs miss?
**Options:**
- A: Call graph with conservative fallback (49% edge detection per PyCG — insufficient)
- B: NameRTS bipartite name graph (designed for Python dynamic typing, 99.6% safety benchmarked)
- C: Runtime dynamic analysis (DynaPyt — 1.2x-16x overhead, not feasible)
**Selected:** B
**Evidence:** RESEARCH-SUPPORTED — NameRTS (Wang et al. 2026): 99.6% safety on 500 Python commits.
**Rejected:** A (incomplete for Python), C (runtime overhead too high)
**Compliance:** PERMITTED — General static analysis of codebase.
**Performance:** Graph build: 2-5 sec. Runtime propagation: 10-100 ms per commit.
**Unresolved:** Pruning effectiveness without multi-revision traces (E6).
**Conditions for reconsideration:** If E6 shows pruning degrades recall by > 10%, use unpruned propagation.

---

## AD05: Uncertainty-Aware Fallback Is Mandatory

**Problem:** How to prevent the catastrophic 300-second miss penalty?
**Options:**
- A: Trust the selection layers completely (risky — no safety net)
- B: Add a blanket "select all tests" fallback for any uncertainty (safe but imprecise)
- C: Tiered risk classification with calibrated thresholds (balances safety and precision)
**Selected:** C
**Evidence:** VERIFIED — Mathematical proof: break-even probability is 0.17%. Even a 0.2% miss chance justifies fallback.
**Rejected:** A (catastrophic risk), B (too imprecise — would select all tests for most commits)
**Compliance:** PERMITTED — General heuristic rules calibrated on sample data.
**Performance:** Adds 0-50 tests per high-risk commit. Negligible for low-risk commits.
**Unresolved:** Threshold calibration on sample set (E5).
**Conditions for reconsideration:** If E5 cannot achieve zero misses with any threshold, use maximum conservatism.

---

## AD06: Greedy LPT with Dynamic Worker Count

**Problem:** How to assign selected tests to workers to minimise the score?
**Options:**
- A: Fixed worker count (simple, but suboptimal for varying test set sizes)
- B: Dynamic worker count with greedy LPT (near-optimal, proven bound)
- C: Integer linear programming (optimal but overkill for this scale)
**Selected:** B
**Evidence:** RESEARCH-SUPPORTED — Graham 1969: LPT achieves 11/9-approximation. ISSTA 2024: simple heuristics outperform sophisticated methods.
**Rejected:** A (suboptimal — wastes 60-100s total), C (unnecessary complexity)
**Compliance:** PERMITTED — General mathematical optimisation.
**Performance:** < 1 ms per commit. Saves 60-100s total vs fixed strategy.
**Unresolved:** None.
**Conditions for reconsideration:** If E7 shows improvement < 20s total, use fixed 1-worker strategy.

---

## AD07: Python Standard Library Only at Runtime

**Problem:** What dependencies are permitted and practical at runtime?
**Options:**
- A: Include pytest, pytest-cov at runtime (not permitted — build-time only)
- B: Include network-dependent libraries (not permitted — no runtime network)
- C: Python standard library only (json, ast, re, pathlib, collections — all permitted)
**Selected:** C
**Evidence:** VERIFIED — Official rules: no runtime network access. Standard library is always available.
**Rejected:** A (not permitted), B (not permitted)
**Compliance:** PERMITTED — Standard library only.
**Performance:** No dependency installation overhead. Fast, reliable.
**Unresolved:** None.
**Conditions for reconsideration:** None — this is a hard constraint.

---

## AD08: Call Graph Is Supplementary Only

**Problem:** Should the call graph be a primary or supplementary selection layer?
**Options:**
- A: Primary layer (risky — 49% edge detection for Python)
- B: Supplementary layer (safe — adds value where edges exist, never primary safety mechanism)
- C: Omit entirely (simplest, but may lose 2-5% precision)
**Selected:** B (with E9 go/no-go to potentially drop to C)
**Evidence:** RESEARCH-SUPPORTED — PyCG (Salis et al. 2021): 49% call edge detection for Python.
**Rejected:** A (unsafe for Python), C (may lose marginal value — E9 will decide)
**Compliance:** PERMITTED — General static analysis.
**Performance:** Build: 1-2 sec. Runtime: 2-20 ms per commit.
**Unresolved:** E9 will measure marginal contribution.
**Conditions for reconsideration:** If E9 shows marginal recall < 2%, drop call graph layer (AD08-C).

---

## AD09: Deterministic Output with Fixed Tie-Breaking

**Problem:** How to ensure reproducible, deterministic output?
**Options:**
- A: No explicit ordering (risky — set iteration order may vary across runs)
- B: Sort all sets before output, fixed tie-breaking in all algorithms (guaranteed deterministic)
- C: Use OrderedDict and deterministic data structures throughout (overkill)
**Selected:** B
**Evidence:** VERIFIED — Python 3.7+ dicts are insertion-ordered, but sets are not. Explicit sorting is required.
**Rejected:** A (non-deterministic), C (unnecessary — sorting at output points is sufficient)
**Compliance:** PERMITTED — Deterministic behaviour is required.
**Performance:** Negligible overhead for small sets (< 1000 elements).
**Unresolved:** None.
**Conditions for reconsideration:** None — deterministic output is mandatory.

---

## AD10: Three Backup Architectures Defined

**Problem:** What happens if the primary architecture fails?
**Options:**
- A: No backups (risky — single point of failure)
- B: One backup (better, but may not cover all failure modes)
- C: Three backups covering different failure scenarios (comprehensive)
**Selected:** C
**Evidence:** ARCHITECTURAL DECISION — Risk management best practice.
**Rejected:** A (unacceptable risk), B (insufficient coverage)
**Compliance:** PERMITTED — Multiple implementations are allowed.
**Performance:** Backups are not executed unless primary fails. No runtime cost.
**Unresolved:** None.
**Conditions for reconsideration:** If primary architecture succeeds, backups are not needed.

---

## AD11: Build-Time Coverage Recording with pytest-cov

**Problem:** How to record per-test coverage during Docker build?
**Options:**
- A: Manual instrumentation (complex, error-prone)
- B: pytest-cov with dynamic contexts (standard, well-tested, produces .coverage database)
- C: Custom trace function with sys.settrace (flexible but complex)
**Selected:** B
**Evidence:** RESEARCH-SUPPORTED — pytest-cov is the standard tool for Python coverage. Dynamic contexts capture per-test execution.
**Rejected:** A (too complex), C (unnecessary — pytest-cov is sufficient)
**Compliance:** PERMITTED — Standard testing tools used at build time.
**Performance:** Full suite execution: 5-8 min with pytest-xdist (4 workers).
**Unresolved:** E1 will validate build-time feasibility.
**Conditions for reconsideration:** If E1 shows build time > 10 min, pre-build locally or use function-level only.

---

## AD12: Risk Thresholds Calibrated on Sample Set with Cross-Validation

**Problem:** How to calibrate fallback thresholds without overfitting?
**Options:**
- A: Use fixed conservative thresholds (safe but may over-select)
- B: Calibrate on all 30 samples (risk of overfitting)
- C: Calibrate on 20 samples, validate on 10 held-out (cross-validation)
**Selected:** C
**Evidence:** RESEARCH-SUPPORTED — KG-AST (Yeung 2026): simple features with cross-validation are effective.
**Rejected:** A (suboptimal precision), B (overfitting risk)
**Compliance:** PERMITTED — General heuristic calibration, not patch-specific lookup.
**Performance:** Calibration is a one-time build step (< 1 min).
**Unresolved:** E5 will validate calibration effectiveness.
**Conditions for reconsideration:** If cross-validation shows high variance, use more conservative fixed thresholds.
