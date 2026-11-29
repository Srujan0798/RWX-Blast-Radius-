# Architecture F — Score-Aware Worker Scheduling

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** ARCHITECTURE HYPOTHESIS
**Research Basis:** Graham 1969 (LPT 11/9 approximation); ISSTA 2024 LRTS (simple heuristics outperform sophisticated methods)

---

## 1. Overview

Worker scheduling is a separate optimization from test selection. Given a set of selected tests with known durations, the scheduling problem is to assign tests to workers to minimize the total score contribution from that commit.

**Scoring function per commit:**
```
commit_cost = max(worker_load_ms) + 2000 * num_workers + CPU_overhead_ms
```

Where:
- `max(worker_load_ms)` = duration of the slowest worker (makespan)
- `2000 * num_workers` = per-worker penalty (2 seconds per worker)
- `CPU_overhead_ms` = selector computation time

---

## 2. Problem Formalization

### Given
- Set of n selected tests T = {t₁, t₂, ..., tₙ}
- Duration of each test d(tᵢ) from tests.json
- Maximum workers W_max = 8
- Worker penalty P = 2000ms per worker

### Find
- Number of workers w ∈ {1, 2, ..., min(W_max, n)}
- Assignment A: T → {1, ..., w} partitioning tests among workers

### Minimize
```
cost(w, A) = max_{j∈{1..w}} Σ_{t∈A⁻¹(j)} d(t) + 2000 * w + CPU(w, A)
```

### Constraints
- Each test assigned to exactly one worker
- Test durations are fixed and known
- Worker count cannot exceed number of selected tests
- CPU overhead depends on scheduling complexity

---

## 3. Algorithm Design

### A. Dynamic Worker Count Selection
**Input:** Selected tests T, durations d(t), max workers W_max = 8
**Output:** Optimal worker count w*
**Algorithm:**
1. For w in 1 to min(W_max, |T|):
   a. Compute greedy LPT schedule for w workers
   b. Calculate makespan M(w) = max worker load
   c. Calculate cost C(w) = M(w) + 2000 * w + CPU_estimate(w)
2. Select w* = argmin C(w)

**CPU Estimate:**
- For w = 1: CPU ≈ 0 (no scheduling needed)
- For w > 1: CPU ≈ n × log(n) microseconds (negligible)

**Complexity:** O(W_max × n log n) — for W_max = 8, this is O(n log n)

---

### B. Greedy LPT Bin-Packing
**Input:** Tests T with durations d(t), number of workers w
**Output:** Assignment A: T → {1, ..., w}
**Algorithm:**
1. Sort tests by duration descending: t₍₁₎, t₍₂₎, ..., t₍ₙ₎ where d(t₍ᵢ₎) ≥ d(t₍ᵢ₊₁₎)
2. Initialize worker loads: load[j] = 0 for j = 1 to w
3. For each test t₍ᵢ₎ in sorted order:
   a. Find worker j with minimum load: j = argmin load[j]
   b. Assign t₍ᵢ₎ to worker j
   c. load[j] += d(t₍ᵢ�)
4. Return assignment A

**Approximation Guarantee:** Graham (1969) proved LPT achieves at most 11/9 × optimal makespan ≈ 1.22 × optimal.

**Complexity:** O(n log n) for sorting + O(n × w) for assignment = O(n log n) for small w.

---

### C. Break-Even Analysis

When does adding a worker reduce total cost?

Current cost with w workers: C(w) = M(w) + 2000w
Cost with w+1 workers: C(w+1) = M(w+1) + 2000(w+1)

Adding a worker is beneficial when:
```
M(w) - M(w+1) > 2000
```

That is, the makespan reduction must exceed the 2000ms worker penalty.

**Example scenarios:**

| Selected Tests | Avg Duration | 1-worker | 2-worker | 3-worker | Optimal |
|---|---|---|---|---|---|
| 10 | 50ms | 500ms | 250+4000=4250ms | — | 1 worker |
| 20 | 100ms | 2000ms | 1000+4000=5000ms | — | 1 worker |
| 40 | 100ms | 4000ms | 2000+4000=6000ms | 1333+6000=7333ms | 1 worker |
| 60 | 100ms | 6000ms | 3000+4000=7000ms | 2000+6000=8000ms | 1 worker |
| 100 | 100ms | 10000ms | 5000+4000=9000ms | 3333+6000=9333ms | 2 workers |

**Insight:** For typical test durations (50–200ms), 1 worker is optimal for < 80 tests. The 2000ms penalty is very large relative to test durations.

---

### D. Expected Worker Distribution

Based on the expected selection size from our hybrid architecture:

| Commit Type | Expected Selected | Optimal Workers | Cost Contribution |
|---|---|---|---|
| Small change (1 file, few lines) | 5–15 tests | 1 | 500–1500ms + 2000ms |
| Medium change (2–3 files) | 15–40 tests | 1 | 1500–4000ms + 2000ms |
| Large change (core module) | 40–100 tests | 1–2 | 4000–10000ms + 2000–4000ms |
| Critical change (full fallback) | 100–500 tests | 2–4 | 10000–50000ms + 4000–8000ms |

**Expected average:** 1.2 workers per commit, 2500–3500ms average cost.

---

## 4. Deterministic Output Requirements

The RWX scoring system requires deterministic output. The scheduling algorithm must produce the same assignment every time for the same inputs.

### Determinism Guarantees
1. Tests are sorted by duration descending, then by test number ascending (tie-breaker)
2. Workers are assigned in fixed order (1, 2, ..., w)
3. When two workers have equal load, the lower-numbered worker gets the test
4. Test durations are read from tests.json (fixed input)
5. No randomness, no time-dependent behavior

---

## 5. CPU Overhead Consideration

The scheduling algorithm's CPU time contributes to the score. For n selected tests:

| Operation | Complexity | Estimated Time (n=100) |
|---|---|---|
| Sort tests by duration | O(n log n) | ~0.1 ms |
| Greedy assignment | O(n × w) | ~0.05 ms |
| Cost comparison (w=1..8) | O(W_max) | ~0.01 ms |
| **Total** | **O(n log n)** | **~0.2 ms** |

The CPU overhead of scheduling is negligible compared to the worker penalty and makespan.

---

## 6. Correctness Assumptions

1. Test durations in tests.json are accurate and fixed
2. Worker penalty is exactly 2000ms per worker
3. Tests can be assigned to any worker (no worker-specific constraints)
4. Test execution time is independent of worker assignment (no contention)
5. CPU overhead of scheduling is negligible

---

## 7. Failure Modes

| Failure | Cause | Impact | Mitigation |
|---|---|---|---|
| Suboptimal worker count | Incorrect CPU estimate or edge case | Score inflation of 2–10s total | Conservative CPU estimate; validate on sample set |
| Tie-breaking non-determinism | Equal durations, ambiguous assignment | Non-deterministic output | Fixed tie-breaker: test number ascending |
| Large n, many workers | Full fallback selects hundreds of tests | High cost even with optimal scheduling | Uncertainty-aware fallback minimizes full-suite triggers |

---

## 8. Scoring Impact Analysis

**Expected savings vs fixed 3-worker strategy:**

For 30 commits with average 1.2 optimal workers (vs fixed 3):
- Worker penalty savings: 30 × (3 - 1.2) × 2000ms = 30 × 3600ms = 108,000ms = 108s
- Makespan may increase slightly (1 worker vs 3): ~20s total
- **Net expected savings: 80–100 seconds**

For 30 commits with average 1.5 optimal workers (vs fixed 3):
- Worker penalty savings: 30 × 1.5 × 2000ms = 90,000ms = 90s
- **Net expected savings: 60–80 seconds**

**Verdict:** Dynamic worker selection is a high-value, low-risk optimization. Expected 60–100 second total savings makes it essential for first-place contention.

---

## 9. Mermaid Scheduling Flow

```mermaid
flowchart LR
    A[Selected Tests + Durations] --> B[Sort by Duration Descending]
    B --> C[For w = 1 to 8]
    C --> D[Greedy LPT Assignment]
    D --> E[Compute Makespan Mw]
    E --> F[Compute Cost Cw = Mw + 2000w]
    F --> G{More w?}
    G -->|Yes| C
    G -->|No| H[Select w* = min Cw]
    H --> I[Output Worker Assignments]
    I --> J[results.json]
```
