# Optimization Problem Formalization

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** VERIFIED FACT (from official SCORING.md)

---

## 1. Official Scoring Function

Per the official SCORING.md specification, the score for a single commit is:

```
commit_cost = max(worker_load_ms) + 2000 * num_workers + 300,000,000 * missed
```

And the total score across all 30 commits is:

```
total_score = sum(commit_cost for commit in all_commits)
```

Where:
- `max(worker_load_ms)` = duration in milliseconds of the slowest worker (makespan)
- `num_workers` = number of non-empty workers assigned tests (0 to 8)
- `missed` = 1 if any failing test was not selected, 0 otherwise (binary per commit)
- `300,000,000` = 300-second penalty for a missed failing test

---

## 2. Mathematical Variable Definitions

### Given (per commit)

| Symbol | Definition | Source |
|---|---|---|
| T | Set of all test numbers | tests.json |
| F ⊆ T | Set of failing tests for this commit | evaluator (unknown at selection time) |
| S ⊆ T | Set of selected tests by our selector | our algorithm's output |
| d(t) | Duration of test t in milliseconds | tests.json |
| w_max | Maximum workers = 8 | competition rules |
| P_w | Worker penalty = 2000 ms per non-empty worker | competition rules |
| P_m | Miss penalty = 300,000,000 ms | competition rules |

### Decision Variables

| Symbol | Definition | Domain |
|---|---|---|
| S | Selected test subset | S ⊆ T |
| w | Number of workers | w ∈ {0, 1, ..., min(8, |S|)} |
| A(t) | Worker assignment for test t | A: S → {1, ..., w} |

### Derived Quantities

| Symbol | Formula | Meaning |
|---|---|---|
| missed | 1 if F ⊄ S, else 0 | Whether any failing test was missed |
| load(j) | Σ_{t∈A⁻¹(j)} d(t) | Total duration of worker j |
| makespan | max_{j∈{1..w}} load(j) | Duration of slowest worker |
| commit_cost | makespan + P_w · w + P_m · missed | Score for this commit |

---

## 3. The Optimization Problem

### 3.1 Test Selection Subproblem

Select S ⊆ T to minimize the expected contribution to commit_cost, given that F is unknown.

```
minimize  E[makespan(S, w) + P_w · w + P_m · 1{F ⊄ S}]
subject to S ⊆ T
           w ∈ {0, ..., min(8, |S|)}
```

Since F is unknown, we cannot optimize this directly. Instead, we use:
- **Safety constraint:** F ⊆ S with high probability (ideally probability 1)
- **Precision objective:** minimize |S| (fewer selected tests → lower makespan)

**Key insight:** The miss penalty P_m = 300,000,000 ms is so large that the safety constraint dominates. Any selector with missed = 1 on any commit is catastrophically worse than a selector that selects all tests with missed = 0.

### 3.2 Worker Scheduling Subproblem

Given selected set S, choose w and assignment A to minimize:

```
minimize  makespan(S, w, A) + P_w · w
subject to w ∈ {0, ..., min(8, |S|)}
           A: S → {1, ..., w} (partition)
```

This is the multiprocessor scheduling problem (makespan minimization with a per-machine penalty).

---

## 4. Scoring Component Analysis

### 4.1 Component Magnitudes

For a typical commit with 20 selected tests at average 100ms duration:

| Component | Formula | Typical Value | % of Total |
|---|---|---|---|
| Makespan | max worker load | 2,000 ms | 50% |
| Worker penalty | 2000 × w | 2,000 ms (w=1) | 50% |
| Miss penalty | 300,000,000 × missed | 0 or 300,000,000 ms | 0% or 99.999% |

**Critical observation:** When missed = 0, the score is dominated by makespan + worker penalty (both ~2,000–20,000 ms). When missed = 1, the miss penalty is 300,000,000 ms — 15,000× larger than a typical no-miss score.

### 4.2 Break-Even Analysis: Adding a Worker

Adding worker k+1 is beneficial when:

```
makespan(S, k) - makespan(S, k+1) > P_w = 2000 ms
```

That is, the makespan reduction must exceed 2 seconds.

For n tests with average duration d̄, the optimal makespan with w workers is approximately:

```
makespan* ≈ max(max_t d(t), ceil(n · d̄ / w))
```

For typical values (n = 20, d̄ = 100ms, max d(t) = 500ms):

| w | Approx. Makespan | Worker Penalty | Total | vs w=1 |
|---|---|---|---|
| 1 | 2,000 ms | 2,000 ms | 4,000 ms | baseline |
| 2 | 1,000 ms | 4,000 ms | 5,000 ms | +1,000 ms (worse) |
| 3 | 667 ms | 6,000 ms | 6,667 ms | +2,667 ms (worse) |

**Conclusion:** For small test sets with short durations, 1 worker is almost always optimal. Parallelism only helps when the test set is large and durations are long enough that the makespan reduction exceeds 2,000ms.

### 4.3 Miss Penalty Dominance Proof

Let S_all = T (select all tests, zero misses).  
Let S* be the optimal no-miss selection (smallest selected set with F ⊆ S*).

**Worst-case no-miss score (select all tests, 3 workers):**
```
commit_cost_all = makespan(T, 3) + 2000 × 3
              ≤ 50,000 + 6,000 = 56,000 ms (generous upper bound)
```

**Score with one miss:**
```
commit_cost_miss = makespan(S, w) + 2000w + 300,000,000
                 ≥ 300,000,000 ms
```

**Ratio:**
```
commit_cost_miss / commit_cost_all ≥ 300,000,000 / 56,000 ≈ 5,357x
```

Even selecting ALL tests with terrible scheduling is 5,000× better than missing one test.

---

## 5. Decomposition into Independent Subproblems

The scoring function decomposes into two largely independent optimization problems:

### Problem 1: Test Selection (Safety-Constrained Minimization)
**Goal:** Select S such that F ⊆ S (zero misses) while minimizing |S|.
**Why independent:** The scheduling problem only depends on S, not on how S was chosen.
**Constraint:** Safety is paramount. Any architecture that risks misses is catastrophically worse.

### Problem 2: Worker Scheduling (Makespan + Penalty Minimization)
**Goal:** Given S, choose w and A to minimize makespan(S, w, A) + 2000w.
**Why independent:** Scheduling does not affect which tests are selected, only how they are distributed.
**Constraint:** Deterministic output required.

### Problem 3: CPU Overhead Minimization
**Goal:** Minimize the selector's own execution time.
**Why secondary:** CPU time contributes to the score but is typically 1–2 orders of magnitude smaller than makespan + worker penalty.
**Constraint:** Must complete within 3 minutes (practice) / 4.5 minutes (final) for 30 commits.

---

## 6. Interaction Between Subproblems

### Interaction 1: Selection Size Affects Scheduling
- Larger S → higher makespan → higher score
- But: only if the increase in makespan exceeds any worker optimization
- Example: |S| = 10 → 20 adds 1,000ms to makespan (at 100ms/test). This is negligible vs 300,000ms miss penalty.

### Interaction 2: Scheduling Cannot Compensate for Misses
- Optimal scheduling of a subset that misses a failing test: score ≥ 300,000,000ms
- Terrible scheduling of a superset that includes all failing tests: score ≤ 60,000ms
- **Scheduling optimization is irrelevant if selection is unsafe.**

### Interaction 3: CPU Overhead is Negligible
- Selector runtime of 1 second per commit = 1,000ms contribution
- This is 0.3% of the miss penalty and 20–50% of a typical no-miss score
- CPU optimization is only relevant after safety and selection precision are addressed

---

## 7. Optimization Priority Hierarchy

Based on the scoring analysis, the optimization priorities are:

### Priority 1: Safety (Eliminate Misses)
**Target:** missed = 0 for all 30 commits  
**Impact:** Prevents 300,000,000ms per miss — the dominant scoring component  
**Methods:** Multi-layer selection with conservative fallback, defense in depth  
**Risk:** A single miss makes the submission non-competitive

### Priority 2: Selection Precision (Minimize |S|)
**Target:** Minimize number of selected tests while maintaining safety  
**Impact:** Each unnecessary test adds ~50–200ms to makespan  
**Methods:** Coverage-based precision, NameRTS symbol-level propagation, context-aware pruning  
**Risk:** Over-aggressive precision can cause misses

### Priority 3: Worker Count Optimization
**Target:** Choose optimal w per commit  
**Impact:** Saves 2,000ms per worker avoided  
**Methods:** Dynamic worker selection with greedy LPT  
**Risk:** Negligible — suboptimal worker choice adds at most 2,000–4,000ms per commit

### Priority 4: Scheduling Quality
**Target:** Minimize makespan for given S and w  
**Impact:** Graham's LPT bound: ≤ 11/9 × optimal ≈ 1.22× optimal  
**Methods:** Greedy LPT bin-packing  
**Risk:** Negligible — LPT is near-optimal for small instances

### Priority 5: CPU Overhead
**Target:** Minimize selector runtime  
**Impact:** 100–1,000ms per commit  
**Methods:** Efficient data structures, precomputed maps, stdlib only  
**Risk:** Only relevant if selector is very slow (> 10 seconds per commit)

---

## 8. Mathematical Properties

### Property 1: Monotonicity of Safety
If S₁ ⊆ S₂, then safety(S₂) ≥ safety(S₁).  
Selecting more tests never increases miss risk.

**Implication:** Conservative over-selection is always safer than aggressive under-selection.

### Property 2: Diminishing Returns of Layers
Each additional selection layer can only add tests (monotonic union). The marginal value of layer L is:

```
margin(L) = |union(all layers)| - |union(all layers except L)|
```

If margin(L) is small and L is expensive to build/run, L may not be worth including.

### Property 3: Worker Penalty Threshold
For a given S with total duration D = Σ d(t), the break-even worker count is:

```
w is optimal when: D/w - D/(w+1) > 2000
```

Solving: w(w+1) < D/2000

For D = 10,000ms (100 tests × 100ms): w(w+1) < 5 → w ≤ 2  
For D = 20,000ms: w(w+1) < 10 → w ≤ 2  
For D = 50,000ms: w(w+1) < 25 → w ≤ 4

**Implication:** Even for large selections (100+ tests), 2–3 workers are typically optimal. Eight workers are almost never optimal given the 2000ms penalty.

### Property 4: Expected Value of Conservative Fallback
For a commit with probability p of an undetected dependency:

```
E[cost_no_fallback] = makespan + 2000w + p × 300,000,000
E[cost_fallback] = makespan' + 2000w' + 0 × 300,000,000
```

Where makespan' ≥ makespan (more tests selected) and w' ≥ w (possibly more workers).

Fallback is justified when:
```
p × 300,000,000 > (makespan' - makespan) + 2000(w' - w)
```

For adding 50 extra tests at 100ms each on 1 worker: RHS ≈ 5,000ms  
So: p > 5,000 / 300,000,000 = 0.0017 (0.17%)

**Implication:** If there is even a 0.2% chance of an undetected dependency, conservative fallback is mathematically justified.

---

## 9. Formal Problem Statement

Given:
- Test set T with durations d: T → ℕ⁺
- Unknown failing set F ⊆ T (varies per commit)
- Worker limit w_max = 8
- Worker penalty P_w = 2000
- Miss penalty P_m = 300,000,000

Find:
- Selection function σ(patch) → S ⊆ T
- Scheduling function τ(S) → (w, A) where A: S → {1, ..., w}

Such that:
1. Safety: F ⊆ σ(patch) for all commits (hard constraint)
2. Minimize: Σ_commits [max_j Σ_{t∈A⁻¹(j)} d(t) + P_w · w + P_m · 1{F ⊄ S}]

Since F is unknown, we approximate:
- Safety via conservative selection: σ(patch) = union of all evidence-based selections + fallback
- Scheduling via dynamic worker selection: τ(S) = argmin_w [LPT_makespan(S, w) + P_w · w]

---

## 10. Key Mathematical Conclusions

1. **The miss penalty is 5,000× larger than a typical no-miss score.** Safety is the only thing that matters for competitiveness.

2. **Selection and scheduling are independent subproblems.** Scheduling cannot compensate for unsafe selection.

3. **1 worker is optimal for most commits.** The 2000ms penalty is large relative to typical test durations. Eight workers are almost never optimal.

4. **Conservative fallback is justified at 0.17% miss probability.** Any commit with even a small chance of undetected dependencies should trigger fallback.

5. **CPU overhead is the least important optimization.** Even 1 second of selector runtime is negligible compared to the miss penalty and comparable to makespan.

6. **Monotonic selection is safe.** Adding layers can only increase the selected set, never decrease safety. This justifies defense-in-depth.
