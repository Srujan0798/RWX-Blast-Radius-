# RWX Blast Radius — Competitive Gap Analysis

**Evidence Type:** [INFERRED] from [VERIFIED] leaderboard data
**Source:** https://www.joinbuilders.org/buildathon/leaderboard (fetched 2026-11-21 ~04:15 UTC)
**Date:** 2026-11-21

---

## 1. Performance Target Scenarios

### Scenario A: Baseline-Beating Target
**Target:** < 1,614.1s (any score below baseline)
**Evidence:** All 49 visible teams have achieved this.
**Requirements:** Select fewer tests than "run all" for at least some commits.
**Confidence:** 100% achievable — the baseline is trivially beatable.
**Competitive value:** None — baseline-beating does not place you on the leaderboard meaningfully.

### Scenario B: Competitive Target
**Target:** < 175s (median of visible teams)
**Evidence:** 24 of 49 visible teams (49%) are below 175s.
**Requirements:**
- Good static analysis (import graph or coverage map)
- Few or zero missed commits
- Reasonable worker scheduling (2–4 workers)
**Estimated effort:** Moderate — requires building and tuning a static analysis pipeline.
**Confidence:** HIGH — achievable with basic multi-layer static analysis.
**Competitive value:** Places you in the top half of visible teams.

### Scenario C: Leading-Score Matching Target
**Target:** < 155s (elite tier threshold)
**Evidence:** 9 of 49 visible teams (18.4%) are below 155s.
**Requirements:**
- Multi-layer static analysis (import + coverage + call graph)
- Zero or near-zero missed commits
- Optimized worker scheduling
- Low CPU overhead
**Estimated effort:** High — requires sophisticated analysis and careful tuning.
**Confidence:** MEDIUM-HIGH — achievable with strong engineering but requires validation.
**Competitive value:** Places you in the genuine first-place contender tier.

### Scenario D: First-Place Challenging Target
**Target:** < 140s (within 4s of current best)
**Evidence:** 2 of 49 visible teams (4.1%) are below 140s.
**Requirements:**
- Excellent multi-layer static analysis with high recall
- Zero missed commits
- Near-optimal worker scheduling
- Minimal CPU overhead
- Possible risk-stratified conservative selection
**Estimated effort:** Very high — requires best-in-class engineering.
**Confidence:** MEDIUM — achievable but requires exceptional execution.
**Competitive value:** Genuine first-place contention.

### Scenario E: First-Place Winning Target
**Target:** <= 136.1s (match or beat current best)
**Evidence:** 1 of 49 visible teams (2.0%) has achieved this.
**Requirements:**
- Best-in-class multi-layer static analysis
- Zero missed commits
- Optimal or near-optimal worker scheduling
- Minimal CPU overhead
- Possible additional optimizations (risk stratification, build-time coverage refinement)
**Estimated effort:** Maximum — requires exceptional engineering and some luck.
**Confidence:** LOW-MEDIUM — the current best may be near-optimal, leaving little room.
**Competitive value:** First place.

---

## 2. Gap Decomposition

To understand what separates the best from the rest, we decompose the score:

### Score Components (from SCORING.md)
```
Total = sum(commit_costs) + 300*misses + CPU_time
```

For a batch of ~30 commits, if the best score is 136.1s:
- Simulated seconds (test runtime + worker overhead): likely ~120–130s
- CPU time: likely ~6–16s
- Misses: likely 0

### What the 136.1s Score Implies
**[INFERENCE]** If the best team has 0 misses:
- Average commit cost = 136.1 / 30 = 4.54s per commit
- This includes test runtime, worker overhead, and CPU time
- For comparison, running all tests across 3 workers costs ~54s per commit (1,614 / 30)
- The best team is using ~12x fewer test-seconds per commit than the baseline

### What Separates #1 from #5
Gap = 15.4s between 1212 (136.1s) and Flare (151.5s).

Possible sources of this gap:
1. **Miss penalty:** If #5 has 1 miss = 300s... but their score is 151.5s, so they have 0 misses (or the score would be much higher). **[INFERENCE]**
2. **Test selection efficiency:** #1 selects fewer tests per commit while maintaining 0 misses.
3. **Worker scheduling:** #1 packs tests more efficiently across workers.
4. **CPU overhead:** #1 has lower CPU time due to more efficient implementation.

**Most likely explanation:** #1 has a more precise static analysis that selects fewer tests without missing any, combined with efficient worker scheduling and low CPU overhead.

---

## 3. Engineering Gap Analysis

### Gap 1: Test Selection Precision
**Question:** How many tests does the best team select per commit compared to the baseline?
**Baseline:** All tests for all commits.
**Best team:** Likely selects 5–15% of tests per commit on average.
**Gap:** Selecting 85–95% fewer tests while maintaining 0 misses requires very precise analysis.

### Gap 2: Miss Rate
**Question:** How many misses do teams in each tier have?
**Unknown:** The leaderboard does not show miss counts.
**Inference:** Teams in the elite tier likely have 0 misses. Teams in lower tiers may have 1+ misses.
**Impact:** 1 miss = +300s. A team with 1 miss cannot score below ~300s regardless of test selection.

### Gap 3: Worker Scheduling
**Question:** How much does worker scheduling contribute to the gap?
**Analysis:** With 2s per worker, optimal scheduling can save 2–10s per commit depending on test runtime distribution.
**For 30 commits:** 60–300s total potential savings.
**Inference:** Worker scheduling alone could explain 2–15s of the top-5 gap.

### Gap 4: CPU Time
**Question:** How much does CPU time contribute?
**Analysis:** CPU time is all processes user+system from start to exit.
**Inference:** A Python selector with efficient data structures might use 5–15s of CPU. A less efficient one might use 20–50s.
**For the gap:** CPU time could explain 5–30s of the total score difference between teams.

---

## 4. Is the Best Score Near-Optimal?

### Lower Bound Analysis
**[HYPOTHESIS]** What is the theoretical minimum score?

If we knew the exact failing tests for every commit:
- Select only failing tests for each commit
- Use optimal worker scheduling
- Minimize CPU time

For 30 commits, if average failing tests per commit = 3, and average test duration = 0.5s:
- Test runtime per commit = 1.5s
- With 1 worker: 1.5 + 2 = 3.5s per commit
- Total simulated = 105s
- Plus CPU = ~5–10s
- **Theoretical lower bound: ~110–115s**

The current best is 136.1s. This suggests:
1. The best team is NOT selecting only failing tests (impossible without a lookup table)
2. There is still ~20–25s of room between the best score and the theoretical lower bound
3. This room comes from: selecting fewer non-failing tests, better worker scheduling, lower CPU

**Conclusion:** The best score is NOT near-optimal. There is still meaningful room for improvement.

---

## 5. Competitive Trajectory

### Score Evolution (from multiple snapshots)
| Time | Best Score | Top 5 Gap | Notes |
|---|---|---|---|
| Earlier P02 | 138.1s | 15.6s | fortnite pirate token leading |
| Current P03 | 136.1s | 15.4s | 1212 overtook, gap stable |

**Observation:** The best score improved by 2.0s. The top-5 gap remained stable at ~15.4s.
**Interpretation:** Teams are still finding optimizations, but the rate of improvement may be slowing.
**Prediction:** With ~30 hours remaining, the best score might improve by another 5–10s, but dramatic breakthroughs (e.g., below 125s) are unlikely without new approaches.

---

## 6. What It Takes to Win

### Minimum Viable Winning Score
**[HYPOTHESIS]** Based on trajectory and gap analysis:
- To challenge for first place: **< 140s**
- To likely win: **< 135s** (accounting for further improvements by competitors)

### Required Capabilities
1. **Zero misses** — non-negotiable
2. **High-recall static analysis** — import + coverage + call graph union
3. **Efficient worker scheduling** — optimal or near-optimal bin-packing
4. **Low CPU overhead** — < 10s total CPU time
5. **Generalizable approach** — works on unseen commit types
6. **Early submission** — tie-breaking advantage if within 1s of best

### Estimated Score Breakdown for a Winning Solution
**[HYPOTHESIS]**
- Simulated test seconds: ~115s
- Worker overhead: ~15s (for ~30 commits, ~5 workers each = 2*5*30 = 300s... wait, this doesn't add up)

Let me recalculate:
- If average commit has 10s of selected tests, optimally scheduled across 3 workers: busiest = ~4s, worker cost = 6s, total per commit = 10s
- For 30 commits: 300s simulated
- Plus CPU: ~10s
- Total: ~310s... this is way higher than 136.1s

**[INFERENCE]** The best team must be selecting VERY few tests per commit. If average selected tests = 2s per commit, with 2 workers: busiest = 1s, worker cost = 4s, total = 5s per commit. For 30 commits: 150s + CPU 10s = 160s. Still higher than 136.1s.

If average selected tests = 1.5s per commit, with 1 worker: 1.5 + 2 = 3.5s per commit. For 30 commits: 105s + CPU 10s = 115s. Then with some commits having 0 workers (harmless changes): even lower.

**[INFERENCE]** The best team is likely selecting an average of ~1–2 seconds of tests per commit, with some commits having 0 workers. This requires extremely precise test selection.
