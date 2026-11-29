# RWX Blast Radius — Regression Test Selection Foundations

**Protocol:** P05 — Research Area A
**Date:** 2026-11-21

---

## 1. The Three Problems of Regression Testing

Yoo and Harman (2012) establish a clear taxonomy of three distinct but related problems in regression testing optimization <source-chip title="Wiley Online Library" url="https://onlinelibrary.wiley.com/doi/10.1002/stvr.430" />:

### 1.1 Test Suite Minimization
**Goal:** Eliminate redundant test cases to permanently reduce the size of the test suite.
**Nature:** Permanent reduction — tests are removed from the suite.
**Relevance to RWX:** LOW. RWX requires selecting tests per-commit, not permanently removing them. Minimization is a one-time optimization, not a per-commit decision.

### 1.2 Test Case Selection (Regression Test Selection)
**Goal:** Identify the subset of test cases relevant to a specific set of code changes.
**Nature:** Temporary, modification-aware — selection is specific to the current version and the changes made.
**Relevance to RWX:** HIGHEST. This is the exact problem RWX Blast Radius poses: given a patch (set of changes), select the tests that could be affected.

### 1.3 Test Case Prioritization
**Goal:** Order test cases to maximize early fault detection or some other desirable property.
**Nature:** Reordering only — all tests may still be executed, just in a different order.
**Relevance to RWX:** MEDIUM. RWX does not reward early fault detection directly. However, worker scheduling within a commit IS a prioritization problem (ordering tests across workers to minimize makespan). The ISSTA 2024 LRTS study found that simple heuristics outperform sophisticated techniques for prioritization <source-chip title="ACM Digital Library" url="https://doi.org/10.1145/3650212.3680307" />.

**Critical distinction for RWX:** We are solving a selection problem, not a minimization or prioritization problem. The scoring function rewards selecting fewer tests (lower execution cost) while penalizing missed failures (300s per miss). Safety (not missing failures) is paramount.

---

## 2. Safety and Precision

### 2.1 Formal Definitions (Rothermel & Harrold 1997)

Rothermel and Harrold (1997) provide the foundational formal framework for safe regression test selection <source-chip title="ACM Digital Library" url="https://dl.acm.org/doi/10.1145/248233.248262" />:

**Safety:** A selection technique is safe if it selects every test from the original test suite that can expose faults in the modified program, under certain conditions (e.g., no changes to test cases themselves, no changes to the testing environment).

**Precision:** A technique is precise if it does not select tests that cannot expose faults. A safe technique may be imprecise (it may select more tests than necessary), but it must not omit tests that could detect faults.

**Inclusiveness:** The property that all fault-revealing tests are included in the selected subset.

**For RWX:** The 300-second penalty per missed failure makes inclusiveness/safety the overriding concern. A technique that is 95% precise but misses one failure per commit would be catastrophically worse than a technique that is 70% precise but 100% safe.

### 2.2 The Safety-Precision Tradeoff

Engström, Runeson & Skoglund (2010) reviewed 36 empirical studies of 28 RTS techniques and found that no single technique was clearly superior — results depend on many factors including program structure, change types, and test suite characteristics <source-chip title="Elsevier" url="https://doi.org/10.1016/j.infsof.2009.07.001" />.

**Implication for RWX:** Given the extreme penalty for misses (300s vs. typically 1–10s for over-selection), our strategy must prioritize safety over precision. A conservative over-selection approach is mathematically justified.

---

## 3. Modification Identification

Rothermel & Harrold's technique identifies modifications at the control-flow graph level, comparing CFGs of the original and modified procedures to determine which code paths changed.

**For RWX:** The input is a unified diff patch, not CFGs. Modification identification is simpler: changed files, changed line ranges, and (optionally) changed functions/classes. The challenge is not identifying what changed, but determining which tests depend on what changed.

---

## 4. Dependency-Based Selection

Most effective RTS techniques are based on dependency analysis (Yoo & Harman 2012): a test is selected if it depends on a modified component.

Dependency types:
1. **File-level:** The test executes code from the modified file (Ekstazi approach)
2. **Function-level:** The test calls or transitively calls a modified function (call-graph approach)
3. **Symbol-level:** The test references a modified symbol (NameRTS approach)
4. **Coverage-based:** The test executed the modified code in a prior run (dynamic approach)

**For RWX:** We can use all four types simultaneously (multi-layer fusion), with each layer catching dependencies the others miss.

---

## 5. Computational Cost of RTS

Engström et al. (2010) found that the computational cost of the selection algorithm itself is often overlooked in evaluations. Many papers report only the number of selected tests, not the end-to-end time including analysis.

**For RWX:** The scoring function explicitly adds CPU time to the score. The selector's own execution time matters. However, with build-time precomputation of maps, the runtime selector is primarily doing dictionary lookups and set operations — O(1) and O(n) operations on small data. The CPU overhead of the selector itself is expected to be negligible (< 5s) compared to the simulated test execution cost (100–500s).

---

## 6. Key Insights from Foundational Literature

1. **Safety is the primary concern for RWX** — The 300-second miss penalty dominates all other optimization. A safe but imprecise selector outperforms a precise but unsafe one.

2. **Dependency-based selection is the dominant paradigm** — All major RTS techniques (Rothermel & Harrold, Ekstazi, NameRTS) use some form of dependency analysis. The question is what granularity and what information sources to use.

3. **No universally superior technique exists** — Results depend on language, project structure, change types, and test characteristics. Multi-layer fusion that combines multiple dependency types is the most robust strategy.

4. **End-to-end time matters** — The selection algorithm's own cost must be considered. Build-time precomputation (as permitted by RWX rules) is the standard approach for keeping runtime selection fast.
