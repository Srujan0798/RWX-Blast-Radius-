# RWX Blast Radius — Score Economics

**Evidence Type:** [INFERRED] from [VERIFIED] scoring rules
**Source:** https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1 (SRC-002-SCORING)
**Date:** 2026-11-21

---

## 1. The Scoring Equation (Recap)

For each commit `k`:
```
C_k = max_load_k + (2000 ms × num_workers_k) + (300,000,000 ms × miss_k)
```

For the batch:
```
Total = (sum of C_k across all commits) + CPU_time
```

All arithmetic in whole milliseconds.

---

## 2. Component Analysis

### 2.1 Busiest Worker Load
This is the dominant component for well-performing selectors. It represents the sum of test durations on the worker with the most work.

**Example:** 10 tests selected, durations [5, 4, 3, 2, 1, 1, 1, 1, 1, 1] seconds.
- 1 worker: max load = 20s
- 2 workers (greedy): [5,4,3] = 12s, [2,1,1,1,1,1,1] = 8s → max = 12s
- 4 workers (greedy): [5,4] = 9s, [3,2,1] = 6s, [1,1,1,1] = 4s, [1] = 1s → max = 9s

**Key insight:** Optimal worker count depends on test duration distribution. With uniform durations, more workers help. With skewed durations (a few long tests), additional workers beyond the number of long tests provides diminishing returns.

### 2.2 Worker Cost
2 seconds per worker. For a commit:
- 1 worker: +2s
- 2 workers: +4s
- 4 workers: +8s
- 8 workers: +16s

**When more workers hurt:** If splitting tests across more workers reduces max load by less than 2s per additional worker, the total cost increases.

**Example:** Tests = [3s, 3s, 3s]
- 1 worker: max = 9s + 2s = 11s
- 2 workers: [3,3] = 6s, [3] = 3s → max = 6s + 4s = 10s (better)
- 3 workers: [3], [3], [3] → max = 3s + 6s = 9s (best)
- 4 workers: same as 3, but +8s → max = 3s + 8s = 11s (worse)

**Optimal worker count is not always 8.** It depends on the test duration distribution.

### 2.3 Miss Penalty
300 seconds per commit with any missed failing test.

**This is catastrophic.** One miss adds 300s — more than double the best total score (136.1s).

**Mathematical implication:** For a selector with expected score ~150s:
- 0 misses: 150s
- 1 miss: 450s
- 2 misses: 750s

A single miss eliminates any chance of a competitive score.

**Risk-reward analysis:**
- Over-selecting 50% more tests to reduce miss probability from 1% to 0.1% is ALWAYS worth it.
- Over-selecting doubles the test runtime but eliminates misses is worth it if the original expected score was < 300s.

### 2.4 CPU Time
All processes user+system time from start to exit, in microseconds.

**For a Python selector:**
- Loading maps: ~1–5s
- Parsing patches: ~0.1–1s per commit
- Looking up tests: ~0.01–0.1s per commit
- Scheduling workers: ~0.01–0.1s per commit
- Printing output: ~0.1–1s
- **Total CPU estimate: 5–20s**

**CPU time matters at the margin:**
- For a selector scoring 140s with 15s CPU: total = 155s
- For a selector scoring 140s with 5s CPU: total = 145s
- **10s CPU difference = 10s score difference**

At the elite tier, 10s can be the difference between #1 and #5.

---

## 3. Why Fewer Tests Is Not Always Better

### The Naive Intuition
"Select fewer tests = lower score"

### Why This Is Wrong
1. **Miss risk:** Fewer tests = higher miss probability. One miss = +300s.
2. **Worker overhead:** With very few tests, using 1 worker may be optimal (only +2s overhead).
3. **CPU savings:** Selecting fewer tests doesn't necessarily reduce CPU time (the analysis cost dominates).

### The Correct Tradeoff
For each commit, we want to minimize:
```
E[C_k] = E[max_load_k] + 2*E[num_workers_k] + 300*P(miss_k)
```

Where `P(miss_k)` is the probability of missing at least one failing test.

**Key insight:** The optimal strategy is NOT to minimize the number of selected tests. It is to minimize the EXPECTED cost, which heavily penalizes misses.

---

## 4. Why More Workers Is Not Always Better

### The Naive Intuition
"More workers = more parallelism = lower max load"

### Why This Is Wrong
Each worker costs 2 seconds. With 8 workers, the overhead is 16 seconds per commit.

**Example:** Tests = [10s, 1s, 1s, 1s, 1s, 1s, 1s, 1s, 1s, 1s] (total = 19s)
- 1 worker: max = 19s + 2s = 21s
- 2 workers: [10,1,1,1,1] = 14s, [1,1,1,1,1] = 5s → max = 14s + 4s = 18s
- 3 workers: [10,1,1] = 12s, [1,1,1,1] = 4s, [1,1,1] = 3s → max = 12s + 6s = 18s
- 8 workers: [10], [1], [1], [1], [1], [1], [1], [1,1] → max = 10s + 16s = 26s

**Optimal:** 2 workers at 18s. Using 8 workers would be 26s — 44% worse.

### The Correct Worker Strategy
For each commit, try worker counts from 1 to min(8, num_selected_tests) and pick the one with lowest total cost.

---

## 5. Theoretical Score Breakdown

### Hypothetical Elite Selector (0 misses)
For 30 commits:

**Assumptions:**
- Average selected tests per commit: 5
- Average test duration: 0.5s
- Average selected runtime per commit: 2.5s
- Optimal workers per commit: 2 (average)
- Worker overhead per commit: 4s
- Simulated seconds per commit: max(2.5s split across 2 workers) + 4s ≈ 5.3s
- Total simulated: 30 × 5.3s = 159s
- CPU time: 10s
- **Total: 169s**

This is close to the competitive tier (160s–175s).

### Hypothetical First-Place Selector (0 misses)
**Assumptions:**
- Average selected tests per commit: 3
- Average test duration: 0.5s
- Average selected runtime per commit: 1.5s
- Optimal workers per commit: 1 or 2 (average 1.5)
- Worker overhead per commit: 3s
- Simulated seconds per commit: max(1.5s split) + 3s ≈ 4.0s
- Total simulated: 30 × 4.0s = 120s
- CPU time: 8s
- **Total: 128s**

This is below the current best (136.1s), suggesting either:
1. Our assumptions are optimistic, OR
2. There is still room for improvement beyond the current best

### Hypothetical with 1 Miss
Same as elite selector but with 1 miss:
- Simulated: 159s
- Miss penalty: 300s
- CPU: 10s
- **Total: 469s**

One miss takes a competitive selector to the bottom tier.

---

## 6. Score Sensitivity Analysis

### Sensitivity to Misses
| Misses | Total Score (Elite Selector) | Tier |
|---|---|---|
| 0 | 169s | Elite |
| 1 | 469s | Bottom |
| 2 | 769s | Bottom |

**Conclusion:** Miss sensitivity is absolute. Zero misses is non-negotiable.

### Sensitivity to Test Selection Precision
| Avg Selected Tests/Commit | Simulated | Total (0 misses, 10s CPU) | Tier |
|---|---|---|---|
| 2 (very precise) | 120s | 130s | First place |
| 3 (precise) | 150s | 160s | Elite |
| 5 (good) | 200s | 210s | Competitive |
| 10 (conservative) | 350s | 360s | Mid-field |
| All (~50) | 1,614s | 1,624s | Baseline |

**Conclusion:** Each additional test selected per commit adds ~10–20s to the total. Precision matters significantly.

### Sensitivity to Worker Optimization
| Worker Strategy | Overhead/Commit | Total Overhead (30 commits) |
|---|---|---|
| Always 1 worker | 2s | 60s |
| Always 3 workers | 6s | 180s |
| Always 8 workers | 16s | 480s |
| Optimal per commit | ~3s (avg) | ~90s |

**Conclusion:** Optimal worker scheduling saves 90–390s compared to fixed strategies. This is a major optimization opportunity.

### Sensitivity to CPU Time
| CPU Time | Total (Elite Selector) | Impact |
|---|---|---|
| 5s | 164s | +0s vs baseline elite |
| 10s | 169s | +5s |
| 20s | 179s | +15s |
| 50s | 209s | +45s |

**Conclusion:** CPU time matters at the margin. A 10s CPU reduction could improve rank by 2–5 positions.

---

## 7. Key Economic Insights

### Insight 1: Miss Penalty Dominates All Other Optimization
A single miss costs 300s. No amount of test selection precision or worker optimization can compensate for even one miss. The first priority is always zero misses.

### Insight 2: Worker Optimization Is the Second-Largest Lever
Optimal worker scheduling can save 90–390s compared to naive strategies. This is comparable to the entire gap between the baseline and the best score.

### Insight 3: Test Selection Precision Is the Third Lever
Reducing average selected tests from 5 to 3 per commit saves ~60s. This requires better static analysis.

### Insight 4: CPU Time Is the Fourth Lever
Reducing CPU time by 10s improves score by 10s. At the elite tier, this can be the difference between #1 and #5.

### Insight 5: The Marginal Value of Precision Decreases
Going from 10 to 5 selected tests saves ~150s. Going from 5 to 3 saves ~60s. Going from 3 to 2 saves ~30s. Each additional increment of precision is harder to achieve and provides diminishing returns.

### Insight 6: The Best Score Is Not Near-Optimal
Our theoretical analysis suggests a score of ~128s is achievable with perfect test selection and optimal scheduling. The current best is 136.1s. There may be 8–10s of room for improvement.
