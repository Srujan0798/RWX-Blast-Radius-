# RWX Blast Radius — Test Scheduling and Parallel Optimization Research

**Protocol:** P05 — Research Area H
**Date:** 2026-11-21

---

## 1. The RWX Scheduling Problem

### 1.1 Problem Definition
Given:
- A set of selected tests T = {t_1, t_2, ..., t_n} with durations d_1, d_2, ..., d_n
- Up to W = 8 workers
- Worker overhead cost: c = 2000ms per nonempty worker

Find:
- A partition of T into at most W subsets (workers)
- That minimizes: max(Load(W_1), ..., Load(W_w)) + c * w

Where Load(W_i) = sum of durations of tests assigned to worker i, and w is the number of nonempty workers used.

### 1.2 Problem Classification
This is the Identical Parallel Machine Scheduling Problem (multiprocessor scheduling or makespan minimization), which is NP-hard.

**Formal definition:** Given n jobs with processing times p_1, ..., p_n and m identical machines, find a schedule that minimizes the makespan (maximum completion time across all machines).

**RWX variant:** The number of machines (workers) is not fixed — we can choose w in {1, ..., 8}. The objective includes both makespan and a per-worker penalty.

---

## 2. Algorithm Analysis

### 2.1 Greedy Largest-First (Longest Processing Time First — LPT)

**Algorithm:**
1. Sort tests by duration in descending order
2. Assign each test to the worker with the current smallest load
3. Repeat until all tests are assigned

**Properties:**
- Time complexity: O(n log n) for sorting + O(n log w) for heap operations
- Approximation ratio: 11/9 * OPT + 1 (Graham, 1969) for fixed w
- In practice, often within 5% of optimal for uniform distributions

**For RWX:**
- n (selected tests per commit) is typically 10–100
- w in {1, ..., 8}
- Test durations are relatively uniform (50–200ms for Python tests)
- LPT is expected to be near-optimal

### 2.2 Dynamic Worker Count Selection

For each commit, compute the cost for w = 1 to 8:

for w in 1..8:
    schedule = lpt_schedule(tests, w)
    makespan = max(load(worker) for worker in schedule)
    cost[w] = makespan + 2000 * w
best_w = argmin(cost)

**Why dynamic selection matters:**
- For a commit with 5 tests of ~100ms each:
  - 1 worker: 500ms + 2000ms = 2500ms
  - 2 workers: ~250ms + 4000ms = 4250ms (worse!)
  - Optimal: 1 worker
- For a commit with 50 tests of ~100ms each:
  - 1 worker: 5000ms + 2000ms = 7000ms
  - 4 workers: ~1250ms + 8000ms = 9250ms (worse!)
  - Wait — this suggests fewer workers is always better?

**Critical insight:** The 2000ms per-worker penalty is LARGE relative to typical test durations. For sqlglot tests (estimated 50–200ms each), the worker penalty dominates unless many tests are selected.

### 2.3 When Is Parallelism Beneficial?

**Break-even analysis:**
For n tests with average duration d, using w workers instead of 1:
- 1 worker cost: n * d + 2000
- w workers cost: ceil(n/w) * d + 2000 * w (ideal load balancing)

**Break-even condition:**
ceil(n/w) * d + 2000 * w < n * d + 2000

For d = 100ms:
- w=2: ceil(n/2) * 100 + 4000 < n * 100 + 2000 -> n > 40
- w=3: ceil(n/3) * 100 + 6000 < n * 100 + 2000 -> n > 60
- w=4: ceil(n/4) * 100 + 8000 < n * 100 + 2000 -> n > 80

**Conclusion:** For sqlglot with average test duration ~100ms, parallelism only helps when many tests (>40) are selected. For typical selections (10–30 tests), 1–2 workers is optimal.

**However:** This analysis assumes ideal load balancing. With skewed test durations (some tests take 500ms+), parallelism may help with fewer tests.

### 2.4 Test Duration Distribution Impact

If test durations are highly skewed (a few very long tests, many short tests):
- Parallelism helps distribute the long tests across workers
- Even with n < 40, if one test takes 1000ms and others take 50ms, 2 workers may be better

**For RWX:** We need the actual test duration distribution from tests.json to make precise decisions.

---

## 3. Advanced Scheduling Considerations

### 3.1 Test Setup/Teardown Overhead
pytest tests may have setup and teardown costs (fixtures, session-scoped resources). In the RWX scoring model, these are included in the test duration (the simulated worker load is the sum of all test durations assigned to that worker).

**Implication:** If tests share expensive fixtures, co-locating them on the same worker might be cheaper (fixture executed once) than distributing them (fixture executed on each worker). However, the RWX scoring model does not explicitly model fixture sharing — it simply sums test durations.

**Decision:** Ignore fixture sharing for scheduling. The scoring model treats each test independently.

### 3.2 Worker Startup Cost
The 2000ms per-worker penalty models worker startup/initialization cost. In practice, this includes:
- Python interpreter startup
- Test framework initialization
- Fixture setup for worker-scoped fixtures

**Implication:** The penalty is fixed per worker regardless of how many tests are assigned. Using fewer workers is almost always better for small test sets.

### 3.3 CPU Contention
The competition runtime has 2 CPUs. If we assign tests to 8 workers, they compete for CPU time. The simulated scoring does not model CPU contention — it assumes tests run at their nominal duration regardless of worker count.

**Implication:** In the scoring model, there is no penalty for using more workers than CPUs. The only penalty is the 2000ms per-worker overhead. This makes the scheduling problem purely mathematical (minimize makespan + overhead).

---

## 4. Scheduling Algorithm Recommendation for RWX

### 4.1 Primary Algorithm: LPT with Dynamic Worker Selection

```python
def schedule_tests(tests, durations, max_workers=8):
    n = len(tests)
    if n == 0:
        return 0, {}

    # Sort tests by duration descending
    sorted_tests = sorted(tests, key=lambda t: durations[t], reverse=True)

    best_cost = float('inf')
    best_w = 1
    best_assignment = None

    for w in range(1, min(max_workers, n) + 1):
        worker_loads = [0] * w
        assignment = {i: [] for i in range(w)}

        for test in sorted_tests:
            min_worker = min(range(w), key=lambda i: worker_loads[i])
            assignment[min_worker].append(test)
            worker_loads[min_worker] += durations[test]

        makespan = max(worker_loads)
        cost = makespan + 2000 * w

        if cost < best_cost:
            best_cost = cost
            best_w = w
            best_assignment = assignment

    return best_w, best_assignment
```

**Complexity:** O(n log n + 8 * n log 8) = O(n log n). For n = 100: microseconds.

### 4.2 Alternative: Fixed Worker Strategy
For even lower runtime cost, precompute the optimal worker count thresholds:

| Selected Tests | Optimal Workers | Rationale |
|---|---|---|
| 0 | 0 | Empty selection |
| 1–20 | 1 | Worker penalty dominates |
| 21–40 | 1–2 | Marginal benefit from parallelism |
| 41–80 | 2 | Parallelism starts to help |
| 81–150 | 2–3 | More tests benefit from distribution |
| 150+ | 3–4 | Large selections need parallelism |

**Note:** These thresholds depend on the actual test duration distribution. They will be calibrated during Phase 2 using the real tests.json data.

---

## 5. Scheduling Research Summary

### Key Findings
1. The 2000ms worker penalty is large relative to typical Python test durations (~50–200ms). Parallelism is only beneficial for large test selections (>40 tests).
2. LPT (largest-first greedy) is near-optimal for the RWX problem size and provides a bounded approximation guarantee.
3. Dynamic worker count selection (trying 1–8 workers and picking the minimum cost) adds negligible CPU overhead but can save 2000–4000ms per commit.
4. CPU contention is not modeled in the scoring function, so the mathematical optimization is straightforward.
5. Test duration distribution matters — skewed distributions may benefit from parallelism at lower test counts.

### Expected Impact on RWX Score
- For commits with <20 selected tests: worker scheduling optimization saves 0–2000ms
- For commits with 20–50 selected tests: saves 0–4000ms
- For commits with 50+ selected tests: saves 2000–8000ms
- Across 30 commits: estimated total savings of 10–60s (0.3–2.0s per commit average)

**Conclusion:** Worker scheduling is a secondary optimization. Test selection (which tests to run) has a much larger impact on score than worker scheduling (how to distribute them). However, since the scheduling algorithm is simple and adds negligible overhead, it should be implemented as part of the selector.
