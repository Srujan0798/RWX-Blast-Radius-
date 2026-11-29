# Worker Scheduling Benchmarks

**Protocol:** P09
**Date:** 2026-11-21
**Status:** PLANNED

---

## 1. Purpose

Determine the optimal worker scheduling strategy for the RWX scoring function. The 2000ms-per-worker penalty means more workers are not always better.

---

## 2. Experiment E16: Worker Count Comparison

**Experiment ID:** E16
**Hypothesis:** For most commits, 1 worker is optimal. Dynamic selection chooses the best worker count per commit.
**Priority:** P1
**Status:** PLANNED

### Input
- 30 sample commits with selected test sets from D+E+F architecture
- tests.json with test durations

### Scheduling Strategies to Compare

| Strategy | Description |
|---|---|
| S1: Fixed 1 worker | Always assign all tests to 1 worker |
| S2: Fixed 2 workers | Always use 2 workers |
| S3: Fixed 4 workers | Always use 4 workers |
| S4: Fixed 8 workers | Always use 8 workers |
| S5: Naive split | Split tests evenly across workers |
| S6: Greedy LPT fixed 2 | Greedy LPT with exactly 2 workers |
| S7: Greedy LPT dynamic | Greedy LPT with dynamic worker count (1-8) |
| S8: Optimal (brute force) | Brute force search for small test sets (validation only) |

### Procedure
1. For each commit, compute selected test set using D+E+F
2. Apply each scheduling strategy to the selected tests
3. Calculate official score component: makespan + 2000 * num_workers
4. Sum across all 30 commits

### Metrics
- Total score per strategy
- Average workers per commit
- Average makespan per commit
- Worker overhead per commit
- Best strategy per commit

### Acceptance Threshold
- Dynamic LPT (S7) achieves lowest or within 1% of lowest total score
- Dynamic LPT is never worse than fixed 1-worker by more than 5%

---

## 3. Experiment E17: Scheduling Computation Cost

**Experiment ID:** E17
**Hypothesis:** The scheduling computation is negligible compared to the score savings.
**Priority:** P2
**Status:** PLANNED

### Procedure
1. Measure time to compute scheduling for each strategy
2. Compare to per-commit score component

### Metrics
- Scheduling computation time (ms)
- Score savings vs computation cost ratio

### Acceptance Threshold
- Scheduling time < 1% of score savings

---

## 4. Expected Results

Based on mathematical analysis:

| Strategy | Expected Total Score | vs Dynamic LPT |
|---|---|---|
| Fixed 1 worker | Baseline | +60-100s worse |
| Fixed 2 workers | Higher | +40-80s worse |
| Fixed 4 workers | Much higher | +100-200s worse |
| Fixed 8 workers | Very high | +300-500s worse |
| Naive split | Higher | +20-50s worse |
| Greedy LPT fixed 2 | Close | +10-30s worse |
| Greedy LPT dynamic | Best | Baseline |

**Prediction:** Dynamic LPT will save 60-100 seconds total vs fixed 1-worker, and 100-500 seconds vs fixed multi-worker strategies.

---

## 5. Scheduling Decision Framework

```
If E16 shows dynamic LPT saves >= 20s vs best fixed strategy:
    Keep dynamic scheduling
Else if E16 shows savings < 10s:
    Consider fixed 1-worker for simplicity
Else:
    Keep dynamic scheduling (marginal but positive)
```
