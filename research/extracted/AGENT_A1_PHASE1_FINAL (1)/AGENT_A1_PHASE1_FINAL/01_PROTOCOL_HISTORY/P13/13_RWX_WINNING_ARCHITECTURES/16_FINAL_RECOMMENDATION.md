# Final Architecture Recommendation

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** PRIMARY RECOMMENDATION

---

## 1. Executive Summary

The recommended winning architecture for RWX Blast Radius is a three-component system:

**D + E + F: Hybrid Coverage-Graph Selection + Uncertainty-Aware Fallback + Dynamic Worker Scheduling**

This architecture was selected after evaluating six competing architectures across six weighted criteria (safety 30%, precision 25%, efficiency 15%, generalization 15%, feasibility 10%, compliance 5%). It scored 8.55/10, the highest of all evaluated combinations.

**Projected score range: 400-450 seconds** (first-place competitive range)
**Safety target: zero misses on all 30 sample commits**
**Time to first submission: 2.5-3 hours**

---

## 2. The Three Components

### Component D: Hybrid Coverage-Graph Selection

**Purpose:** Determine WHICH tests to run for each commit.

**Layers (in order of application, all unions are monotonic):**

1. **Coverage Map (Layer 1, Primary Precision):** Function-level coverage from baseline test suite execution. For each changed function, look up tests that executed it. This is the most precise layer because it directly records execution relationships.

2. **Import Graph (Layer 2, Module Safety Net):** Module import relationships from AST analysis. For each changed module, find all tests that import it. Catches dependencies where coverage is incomplete (new code paths, unexecuted functions).

3. **NameRTS Graph (Layer 3, Symbol-Level Precision):** Bipartite graph of code elements and names with DEFINES/USES edges. Propagates dependencies from changed code elements through name usage. Handles Python dynamic features (decorators, dynamic dispatch) that coverage and import graphs miss.

4. **Call Graph (Layer 4, Supplementary):** Function caller-callee relationships from AST Call nodes. Reverse reachability finds tests that call changed functions. Used only as supplementary; PyCG's 49% edge detection for Python means this layer is incomplete and must not be relied upon for safety.

**Key principle:** Each layer adds tests the others might miss. No layer removes tests. This is defense in depth.

### Component E: Uncertainty-Aware Risk-Stratified Fallback

**Purpose:** Prevent the catastrophic 300-second miss penalty.

**Risk Classification:**
- **CRITICAL:** Changes to parser.py, expressions.py, conftest.py, fixtures, or optimizer core. Action: select ALL tests.
- **HIGH:** 4+ files changed, 100+ lines changed, or dynamic features detected (eval, getattr, dynamic import). Action: select all tests in changed modules.
- **MEDIUM:** 2+ files changed or 20+ lines changed. Action: select all tests in changed modules.
- **LOW:** Simple, localized changes. Action: no additional fallback beyond layer selection.

**Mathematical justification:** The break-even probability for fallback is 0.17%. If there is even a 0.2% chance of an undetected dependency, conservative fallback is justified because one miss costs 300,000ms while over-selecting 50 tests costs 5,000ms.

**Threshold calibration:** Run E5 on the 30 sample commits to find the most aggressive thresholds that still achieve zero misses. Cross-validate by calibrating on 20 samples and validating on 10 held-out.

### Component F: Score-Aware Dynamic Worker Scheduling

**Purpose:** Minimize the worker-related component of the score.

**Algorithm:**
1. For the selected test set S, compute greedy LPT (Longest Processing Time first) bin-packing for w = 1 to min(8, |S|).
2. For each w, calculate cost C(w) = makespan(w) + 2000 * w.
3. Select w* = argmin C(w).

**Key insight:** For typical test sets (10-60 tests at 50-200ms average duration), 1 worker is almost always optimal. The 2000ms worker penalty is very large relative to test durations. Eight workers are almost never optimal.

**Expected savings:** 60-100 seconds total across 30 commits vs a fixed 3-worker strategy.

---

## 3. Why This Architecture Wins

### Reason 1: Safety Is Guaranteed by Design
The 300-second miss penalty is 5,000x larger than a typical no-miss score. The D+E+F architecture has four independent safety mechanisms:
1. Coverage map catches executed code paths
2. Import graph catches module-level dependencies
3. NameRTS graph catches symbol-level dependencies including dynamic features
4. Uncertainty fallback catches everything else

No single layer is trusted alone. The union of all layers plus conservative fallback makes a miss statistically improbable and practically impossible for most change types.

### Reason 2: Precision Is Maximised Where Evidence Is Strong
Coverage (the most precise layer) is used as the primary selector. NameRTS adds symbol-level precision without the incompleteness of call graphs. Import graph adds module-level safety without over-selecting. Each layer contributes where it is strongest.

### Reason 3: Scheduling Optimisation Is Mathematically Sound
Greedy LPT with dynamic worker count selection is a proven near-optimal algorithm (Graham's 11/9 bound). It requires no training data, no ML, and no runtime network access. It is deterministic and compliant.

### Reason 4: It Generalises to Unseen Changes
The architecture is not trained on sample commit patterns. It is built from general codebase properties (coverage, imports, names, calls) that are stable across commits. The uncertainty fallback handles change types not seen in the sample set.

### Reason 5: It Is Compliant and Auditable
All precomputed artifacts are derived from general codebase analysis. No patch-specific information is stored. All algorithms are deterministic. The architecture can be fully explained and justified to competition organisers.

---

## 4. Backup Architectures

### Backup 1: A + E + F (Simplified Fallback)
**When to use:** If build-time coverage recording fails or exceeds the 10-minute limit.
**Components:** File-level coverage (if available) or import graph + uncertainty fallback + dynamic scheduling.
**Expected score:** 500-700s. Safe but less precise.

### Backup 2: C + F (NameRTS + Scheduling)
**When to use:** If coverage recording fails entirely and import graph is insufficient.
**Components:** NameRTS bipartite graph + dynamic scheduling.
**Expected score:** 550-750s. NameRTS alone achieves 99.6% safety on benchmark.

### Backup 3: All Tests, 1 Worker
**When to use:** If all else fails and time is running out.
**Components:** Select all tests, assign to 1 worker.
**Expected score:** ~1,600s (baseline). Safe but not competitive.

---

## 5. Conditions That Would Change the Recommendation

### Condition 1: E1 Fails (Coverage Build Not Feasible)
If the full sqlglot test suite cannot be executed with coverage recording within 10 minutes:
- **Pivot to:** A + E + F with import graph as primary layer, or C + F (NameRTS + scheduling)
- **Reason:** Coverage is the most precise layer, but the architecture can function without it.

### Condition 2: E4 Shows Union Recall < 85%
If the union of all four layers catches fewer than 85% of failing tests on the sample set:
- **Pivot to:** Add fixture map layer, broaden fallback rules, or investigate patch parsing bugs
- **Reason:** 85% union recall with conservative fallback should still achieve zero misses, but lower recall indicates a fundamental gap.

### Condition 3: E5 Cannot Achieve Zero Misses
If no threshold configuration achieves zero misses on the 30 sample commits:
- **Pivot to:** Maximum conservatism — always add all tests in changed modules for any non-trivial change
- **Reason:** The 300-second penalty makes any miss catastrophic. Over-selection is always preferable.

### Condition 4: E9 Shows Call Graph Marginal Recall < 2%
If the call graph layer adds less than 2% additional recall:
- **Pivot to:** Drop call graph layer to simplify build and reduce complexity
- **Reason:** The call graph is supplementary only. If it adds no value, it should be removed.

### Condition 5: First Submission Scores > 600s
If the first submission scores significantly higher than expected:
- **Pivot to:** Investigate whether misses or over-selection is the cause. If misses: make fallback more conservative. If over-selection: improve precision through threshold calibration or layer optimisation.
- **Reason:** The architecture is designed to be tunable. The first submission is a diagnostic tool.

---

## 6. Red Team's Strongest Counterargument

The preferred D+E+F architecture may be over-engineered. A simpler coverage + import + conservative fallback approach (A enhanced with E) might achieve 90%+ recall with significantly less implementation risk and build-time overhead. The additional layers (NameRTS, call graph) add build complexity and may not provide enough marginal value to justify the engineering cost within the remaining ~35 hours.

**Response:** This is a valid concern. The architecture is designed to be simplified based on experiment results:
- If E9 shows call graph marginal recall < 2%, drop Layer 4.
- If E6 shows NameRTS pruning is ineffective, use unpruned propagation or drop Layer 3.
- If E4 shows coverage + import + fallback achieves > 90% recall, consider dropping NameRTS.

The architecture is a menu, not a mandate. Experiments will determine which layers are worth keeping.

---

## 7. The Path to First Place

### Hour 0-1: Foundation
- Clone sqlglot, verify tests pass
- Start coverage map build (background)
- Implement patch parser and output validator

### Hour 1-3: Core Selector
- Implement coverage and import lookup layers
- Implement uncertainty fallback (conservative defaults)
- Implement worker scheduler
- Write Dockerfile and build script
- Smoke test on 3 sample commits

### Hour 3-4: First Submission
- Run on all 30 sample commits
- Validate all outputs
- Build Docker image
- Submit to competition
- Record baseline score

### Hour 4-7: Enhancement
- Build NameRTS graph
- Implement NameRTS propagation layer
- Run E4 (multi-layer fusion), E5 (risk calibration), E7 (worker scheduling)
- Second submission with enhanced selector

### Hour 7-10: Optimisation
- Run E6, E8, E9 to optimise layers
- Drop layers that do not add value
- Refine thresholds
- Third submission

### Hour 10+: Iterate
- Monitor leaderboard
- Additional submissions as time permits
- Focus on the highest-impact optimisations

---

## 8. Final Statement

The D+E+F architecture is the strongest technically defensible approach to winning RWX Blast Radius. It combines:
- The precision of coverage-based selection
- The Python-specific safety of NameRTS-inspired name propagation
- The module-level safety net of import graph analysis
- The mathematical certainty of conservative fallback
- The proven optimisation of greedy LPT scheduling

It is not the most complex architecture. It is the architecture that best balances safety, precision, efficiency, and generalisation for the specific scoring function and constraints of this competition.

**We are not participating. We are competing to win.**
