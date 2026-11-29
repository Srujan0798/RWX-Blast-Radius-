# Worker Scheduling Design

**Protocol:** P08
**Date:** 2026-11-21

---

## 1. Problem Statement

Given a set of selected tests with known durations, assign them to at most 8 workers to minimise:
    cost(w) = makespan(w) + 2000 * w

Where makespan(w) is the maximum load across w workers.

---

## 2. Algorithm: Greedy LPT with Dynamic Worker Count

### Step 1: Sort Tests
Sort selected tests by duration descending, then by test ID ascending (deterministic tie-break).

### Step 2: Evaluate w = 1 to min(8, n)
For each candidate worker count:
- Initialise w workers with empty loads
- Assign each test (largest first) to the worker with the current minimum load
- Compute makespan = max(worker_loads)
- Compute cost = makespan + 2000 * w

### Step 3: Select Optimal w
w* = argmin(cost(w) for w in 1..min(8,n))

### Step 4: Return Assignment
Return the worker assignment for w*.

---

## 3. Why 1 Worker Is Usually Optimal

For typical test durations of 50-200ms:
- Adding a worker costs 2000ms penalty
- The makespan reduction must exceed 2000ms to justify the extra worker
- For 20 tests at 100ms average: 1-worker makespan = 2000ms, 2-worker = 1000ms + 4000ms penalty = 5000ms
- 1 worker is cheaper until the test set exceeds ~80-100 tests

---

## 4. Determinism Guarantees

- Tests sorted by (-duration, test_id)
- Workers assigned to the lowest-indexed worker when loads are equal
- Integer arithmetic only (durations in ms)
- No randomness, no time-dependent behaviour

---

## 5. Complexity

Time: O(w * n log n) where w <= 8, n = selected tests. At most 8 * n log n comparisons.
Space: O(n + w) for worker lists and load tracking.

For n = 500 tests: ~8 * 500 * 9 = 36,000 operations. Sub-millisecond in Python.
