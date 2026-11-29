# RWX Blast Radius — Scoring Optimization Analysis

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** TECHNICAL INFERENCE + ARCHITECTURE HYPOTHESIS

---

## 1. Official Scoring Function

Per the official SCORING.md specification:

```
commit_cost = max(worker_load_ms) + 2000 * num_workers + 300,000,000 * missed
total_score = sum(commit_cost for all 30 commits)
```

Where:
- `max(worker_load_ms)` = duration of the slowest worker in milliseconds
- `2000 * num_workers` = 2-second penalty per non-empty worker
- `300,000,000 * missed` = 300-second penalty if ANY failing test is missed (binary: 0 or 1 per commit)

---

## 2. Score Decomposition Analysis

For a single commit, the score contribution is:
```
S = M + 2000w + 300,000,000m
```

Where:
- M = makespan (max worker load in ms)
- w = number of non-empty workers
- m = 1 if any failing test missed, 0 otherwise

### Component Analysis

| Component | Typical Range | Controllability | Optimization Priority |
|---|---|---|---|
| M (makespan) | 500–50,000ms | HIGH | PRIMARY |
| 2000w (worker penalty) | 2000–16,000ms | HIGH | SECONDARY |
| 300,000,000m (miss penalty) | 0 or 300,000ms | CRITICAL | ABSOLUTE |

**Key insight:** The miss penalty is 6,000–600x larger than the makespan and worker penalty components. One miss dominates the entire score.

---

## 3. Makespan Optimization

### What Affects Makespan

Makespan is determined by:
1. Number of selected tests (n)
2. Test durations (d₁, d₂, ..., dₙ)
3. Worker count (w)
4. Assignment of tests to workers

For a given set of selected tests, the optimal makespan is bounded by:
```
max(dᵢ) ≤ M_optimal ≤ ceil(sum(dᵢ) / w)
```

### Makespan Minimization Strategies

**Strategy 1: Reduce selected tests (n)**
- This is the primary precision goal of test selection
- Each unnecessary test adds its duration to some worker
- If average test duration is 100ms, removing 10 tests saves ~1000ms

**Strategy 2: Optimize worker assignment**
- Greedy LPT bin-packing minimizes makespan for given n and w
- Graham's bound: M_LPT ≤ (11/9) × M_optimal
- For practical purposes, LPT is near-optimal

**Strategy 3: Select optimal worker count (w)**
- More workers reduce makespan but increase 2000w penalty
- Break-even: ΔM > 2000ms when adding a worker
- For typical test sets (20–50 tests at 50–200ms), w=1 is often optimal

---

## 4. Worker Penalty Optimization

### Break-Even Analysis

Adding the k-th worker is beneficial when:
```
M(w=k-1) - M(w=k) > 2000
```

**Example scenarios (average test duration = 100ms):**

| Selected Tests | M(w=1) | M(w=2) | M(w=3) | M(w=4) | Optimal w | Savings vs w=3 |
|---|---|---|---|---|---|---|
| 10 | 1000 | 500+4000=4500 | — | — | 1 | 4000ms |
| 20 | 2000 | 1000+4000=5000 | — | — | 1 | 3000ms |
| 40 | 4000 | 2000+4000=6000 | 1333+6000=7333 | — | 1 | 2000ms |
| 60 | 6000 | 3000+4000=7000 | 2000+6000=8000 | 1500+8000=9500 | 1 | 1000ms |
| 80 | 8000 | 4000+4000=8000 | 2667+6000=8667 | 2000+8000=10000 | 1 or 2 | 0-667ms |
| 100 | 10000 | 5000+4000=9000 | 3333+6000=9333 | 2500+8000=10500 | 2 | 333ms |
| 200 | 20000 | 10000+4000=14000 | 6667+6000=12667 | 5000+8000=13000 | 3 | 1333ms |

**Insight:** For the expected selection sizes in our hybrid architecture (10–60 tests for most commits), 1 worker is almost always optimal. The 2000ms penalty is very large relative to typical makespans.

### Expected Worker Distribution

Based on our architecture's expected precision:

| Commit Type | Expected Selected | Optimal w | Expected Frequency |
|---|---|---|---|
| Small change | 5–20 tests | 1 | ~60% of commits |
| Medium change | 20–50 tests | 1 | ~30% of commits |
| Large change | 50–100 tests | 1–2 | ~8% of commits |
| Critical fallback | 100–500 tests | 2–4 | ~2% of commits |

**Expected average workers per commit: 1.1–1.3**

---

## 5. Miss Penalty: The Dominant Factor

### Mathematical Proof of Dominance

For a commit with optimal score S* (no misses, optimal scheduling):
```
S* = M* + 2000w* ≤ 50,000 + 16,000 = 66,000ms (generous upper bound)
```

With one miss:
```
S_miss = M + 2000w + 300,000,000 ≥ 300,000,000ms
```

**Ratio:** S_miss / S* ≥ 300,000,000 / 66,000 ≈ 4,545x

One miss makes the score at least 4,500 times worse than a no-miss score, even with terrible scheduling.

### Implication for Architecture Design

1. **Safety is the absolute priority.** Any architecture that risks a miss is catastrophically worse than a conservative architecture that over-selects.
2. **Over-selection is cheap.** Adding 50 unnecessary tests at 100ms each on 1 worker: 5,000ms. This is 0.0017% of the miss penalty.
3. **Precision optimization is secondary.** Reducing selected tests from 30 to 20 saves ~1,000ms. One miss costs 300,000,000ms. Precision matters only after safety is guaranteed.

---

## 6. Score Sensitivity Analysis

### How Much Does Each Component Affect Total Score?

Assuming 30 commits with average baseline score per commit of ~2,000ms (total ~60,000ms for a competitive submission):

| Change | Per-Commit Impact | 30-Commit Impact | % of Total |
|---|---|---|---|
| 1 miss | +300,000ms | +300,000ms | 83.3% |
| Reduce 10 tests (at 100ms) | -1,000ms | -30,000ms | 8.3% |
| Reduce workers from 3 to 1 | -4,000ms | -120,000ms | 33.3% |
| Reduce 1 test (at 100ms) | -100ms | -3,000ms | 0.8% |
| Optimize scheduling (5% better) | -100ms | -3,000ms | 0.8% |
| Reduce CPU overhead by 50ms | -50ms | -1,500ms | 0.4% |

**Key insight:** Worker count optimization (3→1) has the second-largest impact after safety. Test count reduction has moderate impact. CPU overhead optimization has minimal impact.

---

## 7. Architecture Scoring Projections

### Projection Methodology

Based on:
- NameRTS benchmark: 69.90% test-file skipping, 99.6% safety
- Ekstazi benchmark: 32% average time reduction
- Our hybrid architecture: coverage + import + NameRTS + uncertainty fallback

**Assumptions:**
- Full test suite: ~500 tests, average duration 100ms, total ~50,000ms
- Baseline (all tests, 3 workers): 50,000 + 6,000 = 56,000ms per commit
- Target competitive score: < 4,500ms per commit average (< 135,000ms total)

### Architecture A (Conservative Baseline)
- Test reduction: ~50% (file-level over-selects)
- Selected tests: ~250, 1 worker
- Makespan: ~25,000ms, worker penalty: 2,000ms
- Per-commit: ~27,000ms, Total: ~810,000ms
- **Projection: 810s — Not competitive for first place**

### Architecture C (NameRTS-Inspired)
- Test reduction: ~70% (symbol-level precision)
- Selected tests: ~150, 1 worker
- Makespan: ~15,000ms, worker penalty: 2,000ms
- Per-commit: ~17,000ms, Total: ~510,000ms
- **Projection: 510s — Competitive but not first place**

### Architecture D+E (Hybrid + Uncertainty Fallback)
- Test reduction: ~75% (coverage precision + NameRTS symbol-level)
- Selected tests: ~125, 1 worker
- Makespan: ~12,500ms, worker penalty: 2,000ms
- Per-commit: ~14,500ms, Total: ~435,000ms
- With dynamic worker scheduling savings: ~420,000ms
- **Projection: 420s — Competitive, top 10 likely**

### Architecture D+E+F (Hybrid + Uncertainty + Dynamic Scheduling), Zero Misses
- Test reduction: ~75%, dynamic worker selection
- Average workers: 1.2, average makespan: ~12,000ms
- Per-commit: ~12,000 + 2,400 = 14,400ms
- Total: ~432,000ms = 432s
- **With optimization from sample set calibration: 400–450s**
- **Projection: 400–450s — First place competitive range**

**Note:** These are engineering projections based on research benchmarks and mathematical analysis, not measured results. Actual performance depends on sqlglot-specific characteristics and evaluation commit patterns.

---

## 8. Score Optimization Strategy

### Priority 1: Zero Misses (Safety)
- Multi-layer fusion with conservative fallback
- Risk threshold calibration on sample set
- Core module fallback for parser.py, expressions.py
- Synthetic patch safety testing

### Priority 2: Minimize Workers (Scheduling)
- Dynamic worker count selection (1 worker for most commits)
- Greedy LPT bin-packing
- Expected savings: 60–100 seconds total

### Priority 3: Minimize Selected Tests (Precision)
- Function-level coverage (most precise layer)
- NameRTS context-aware pruning
- Import graph only for module-level safety
- Risk-based fallback minimizes over-selection

### Priority 4: Minimize CPU Overhead (Runtime)
- Efficient map loading (JSON, stdlib only)
- Fast set operations
- Minimal string processing
- Expected impact: < 1 second total (negligible)

---

## 9. Score-Aware Decision Framework

When evaluating any architectural decision, ask:

1. **Does this improve safety (reduce miss probability)?**
   - If yes: implement unless it catastrophically degrades precision
   - Expected value: even 1% miss probability reduction is worth 3,000ms per commit

2. **Does this improve precision (reduce selected tests)?**
   - If yes: quantify expected test reduction and score impact
   - Each 10 tests removed saves ~1,000ms per commit, ~30,000ms total

3. **Does this improve scheduling (reduce workers or makespan)?**
   - If yes: quantify expected savings
   - Each worker removed saves 2,000ms per commit, ~60,000ms total if applied to all commits

4. **Does this add CPU overhead?**
   - Quantify overhead in milliseconds per commit
   - Only accept if benefit exceeds overhead
   - CPU overhead > 100ms per commit is rarely justified

5. **Does this add implementation risk?**
   - If risk could cause misses or build failures: reject unless benefit is extreme
   - Build failure risk is catastrophic (no submission)
