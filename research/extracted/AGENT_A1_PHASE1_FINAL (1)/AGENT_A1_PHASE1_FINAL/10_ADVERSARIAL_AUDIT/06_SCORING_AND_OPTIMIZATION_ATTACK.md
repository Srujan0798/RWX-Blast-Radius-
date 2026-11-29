# Scoring and Optimization Attack

**Protocol:** P10
**Date:** 2026-11-21
**Classification:** RED TEAM — SCORING MATHEMATICS CHALLENGE

---

## 1. Purpose

Independently reconstruct the official scoring equation and challenge all optimization assumptions. Identify scenarios where our proposed optimizations could reduce simulated test time but increase the actual official score.

---

## 2. Official Scoring Reconstruction

From the official documentation:

```
commit_cost = max(worker_load_ms) + 2000 * num_workers + 300,000,000 * missed
```

Where:
- `max(worker_load_ms)` = maximum sum of test durations across all workers (makespan)
- `2000 * num_workers` = 2-second penalty per non-empty worker
- `300,000,000 * missed` = 300-second penalty if any failing test is omitted

**Total score = sum(commit_cost) across all 30 commits**

---

## 3. Mathematical Properties

### Property 1: Miss Penalty Dominates Everything
One miss costs 300,000,000ms = 300,000 seconds.
A typical no-miss commit costs 3,000-10,000ms.
One miss is equivalent to ~30,000-100,000 no-miss commits.

**Conclusion:** Zero misses is the only thing that matters for competitiveness. Any architecture that risks a miss is unacceptable.

### Property 2: Worker Penalty is Large Relative to Test Durations
For a test set of 20 tests at 100ms average:
- 1 worker: makespan = 2000ms, penalty = 2000ms, total = 4000ms
- 2 workers: makespan = 1000ms, penalty = 4000ms, total = 5000ms
- 2 workers is WORSE than 1 worker for this case.

**Break-even point:** Adding a worker is only beneficial if it reduces makespan by more than 2000ms.
For uniform durations: need to split > 2000ms / d tests across workers.
For d = 100ms: need > 20 tests to justify 2 workers.
For d = 50ms: need > 40 tests to justify 2 workers.

**Conclusion:** 1 worker is optimal for the vast majority of commits.

### Property 3: The Score is Additive Across Commits
Total score = sum over commits. There are no interactions between commits.
This means:
- We can optimize each commit independently
- A bad score on one commit does not affect others
- But one miss on one commit adds 300,000,000ms to the total

### Property 4: Test Durations Are Fixed
Tests.json provides exact durations. There is no uncertainty in test execution time.
This means:
- Scheduling is a deterministic optimization problem
- No need for probabilistic modeling
- Greedy LPT is provably near-optimal

---

## 4. Optimization Attack Vectors

### O1: Dynamic Worker Selection May Not Save Enough
**Claim:** Dynamic LPT saves 60-100 seconds total vs fixed 1-worker.
**Challenge:** For what distribution of test set sizes and durations?

**Analysis:**
- If 80% of commits select < 30 tests at < 100ms average: 1 worker is optimal
- If 15% select 30-60 tests: 2 workers may be optimal (saves 0-1000ms per commit)
- If 5% select > 60 tests: 3-4 workers may be optimal

**Maximum savings:**
- For a commit with 100 tests at 100ms: 1-worker = 10,000 + 2,000 = 12,000ms. 2-worker = 5,000 + 4,000 = 9,000ms. Savings = 3,000ms.
- If 5 commits have this profile: savings = 15,000ms = 15 seconds.

**Red team estimate:** Dynamic scheduling saves 10-30 seconds total, not 60-100.
**Recommendation:** Implement dynamic scheduling (it's simple), but do not expect dramatic savings.

### O2: Over-Selection May Hurt More Than Expected
**Claim:** Over-selecting 50 tests costs 5,000ms, which is negligible compared to a miss.
**Challenge:** What if over-selection is 200 tests per commit for 30 commits?

**Analysis:**
- 200 tests at 100ms, 1 worker: 20,000 + 2,000 = 22,000ms per commit
- Full suite (say 500 tests at 100ms, 3 workers): 16,667 + 6,000 = 22,667ms per commit
- Over-selecting 200 tests is nearly as expensive as running the full suite!

**If fallback is too aggressive and selects 150+ tests for many commits:**
- Score approaches baseline (~1,600s)
- No competitive advantage

**Red team conclusion:** Fallback must be calibrated carefully. Too conservative = no better than baseline. Too lenient = risk of misses.

### O3: The 2000ms Worker Penalty Makes Small Test Sets Expensive
**Claim:** Small selected sets are cheap.
**Challenge:** Even 1 test costs 2,000ms (worker penalty) + test duration.

**Analysis:**
- 1 test at 50ms, 1 worker: 50 + 2,000 = 2,050ms
- 1 test at 500ms, 1 worker: 500 + 2,000 = 2,500ms
- The worker penalty dominates for small test sets.

**Implication:** There's a floor on per-commit cost of ~2,000ms. Even perfect selection (1 test) costs 2,000ms+.

### O4: Full Suite May Be Competitive for Some Commits
**Analysis:**
- Full suite: 500 tests at 100ms average, 3 workers = ~16,667 + 6,000 = 22,667ms
- If our selector selects 200 tests at 100ms, 1 worker = 20,000 + 2,000 = 22,000ms
- The difference is only 667ms!

**Red team conclusion:** For commits where our selector over-selects significantly, the score is nearly as bad as the baseline. The value of precise selection is in commits where we can select < 50 tests.

---

## 5. Scoring Model Validation

### Model Assumption 1: Average Test Duration ~100ms
**Challenge:** What if sqlglot tests are much slower? 500ms? 1000ms?

**Impact:**
- If average duration = 500ms: 10 tests = 5,000ms makespan + 2,000ms penalty = 7,000ms
- Worker penalty becomes relatively less important
- But makespan grows faster, making precise selection more valuable

**Red team assessment:** sqlglot tests are likely 50-300ms. The model is reasonable.

### Model Assumption 2: Selected Test Count ~20-50 per Commit
**Challenge:** What if most commits affect core modules and select 100+ tests?

**Impact:**
- Score approaches baseline
- Competitive advantage is lost

**Red team assessment:** This depends on commit characteristics. The 30 sample commits will reveal the true distribution.

### Model Assumption 3: Zero Misses is Achievable
**Challenge:** What if the architecture cannot achieve zero misses even with aggressive fallback?

**Impact:**
- One miss = +300,000,000ms
- Score becomes uncompetitive regardless of other optimizations

**Red team assessment:** This is the existential risk. E5 (selection correctness) is the most important experiment.

---

## 6. Optimization Verdict

**The red team concludes:**

1. **The scoring model is correct and the miss penalty dominates everything.**
2. **1 worker is optimal for > 80% of commits.** Dynamic scheduling saves 10-30s, not 60-100s.
3. **Over-selection can approach baseline cost if too aggressive.** Fallback calibration is critical.
4. **The floor per commit is ~2,000ms** (worker penalty). Perfect selection still has a cost.
5. **The competitive window is narrow:** Select < 50 tests per commit on average, or score approaches baseline.

**Recommendation:**
- Implement dynamic scheduling (simple, low risk).
- Focus optimization effort on reducing selected test count, not worker scheduling.
- Calibrate fallback to achieve zero misses with minimum over-selection.
- Target: < 40 tests selected per commit on average.
