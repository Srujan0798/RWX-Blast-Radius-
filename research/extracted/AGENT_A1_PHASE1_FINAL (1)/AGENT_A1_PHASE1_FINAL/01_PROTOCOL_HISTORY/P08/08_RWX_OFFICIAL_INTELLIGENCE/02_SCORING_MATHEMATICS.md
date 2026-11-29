# RWX Blast Radius — Exact Scoring Mathematics

**Evidence Type:** [VERIFIED FACT]
**Source:** https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1 (SRC-002-SCORING, fetched 2026-11-21)
**Date:** 2026-11-21

---

## 1. Core Principle

All arithmetic is performed in **whole milliseconds**. No rounding error can separate two teams. This is an explicit fairness guarantee from the organizers.

---

## 2. Variable Definitions

| Symbol | Definition | Source |
|---|---|---|
| `T_i` | Test `i` duration in milliseconds = `round(seconds_i * 1000)` | SCORING.md |
| `W_j` | Worker `j`: a list of test numbers assigned to that worker | Output |
| `L_j` | Load of worker `j` = `sum(T_i for i in W_j)` | SCORING.md |
| `N_w` | Number of nonempty workers for a commit | Output |
| `C_k` | Cost of commit `k` | Derived |
| `M_k` | Miss indicator for commit `k` (1 if any failing test omitted, 0 otherwise) | SCORING.md |
| `CPU` | Total CPU time of all processes in container, in microseconds | SCORING.md |
| `S` | Simulated seconds = sum of all commit costs + miss penalties | SCORING.md |
| `Total` | Final total = `S + CPU` | SCORING.md |

---

## 3. Per-Commit Cost Formula

### For a commit with at least one worker:
```
C_k = max(L_j for j in workers) + (2000 * N_w) + (300,000,000 * M_k)
```

Where:
- `max(L_j)` = load of the busiest worker in milliseconds
- `2000 * N_w` = 2 seconds per worker in milliseconds
- `300,000,000 * M_k` = 300 seconds miss penalty in milliseconds

### For a commit with empty workers (`[]`):
```
C_k = 0 + (300,000,000 * M_k)
```

Note: empty workers cost 0 for the commit itself, but if the commit has failing tests and we select nothing, we pay the 300-second miss penalty.

---

## 4. Simulated Seconds

```
S = sum(C_k for k in commits) / 1,000,000   [converts ms to seconds for reporting]
```

Actually, the arithmetic is in ms throughout, and the final is reported in seconds. The exact internal formula:
```
S_ms = sum over commits of [max_worker_load_ms + (2000 * num_workers) + (300,000,000 * missed)]
```

---

## 5. CPU Time

```
CPU_us = total CPU time of all processes in the container, user + system, from start to exit, in microseconds
```

**Important:** The build is NOT charged. Only runtime CPU is charged.

**Important:** "every process in your container" — this includes any subprocesses spawned by the selector (e.g., pytest invocations, shell commands).

---

## 6. Run Total

```
Total_us = S_ms * 1000 + CPU_us   [everything in microseconds]
```

Or equivalently:
```
Total = S_seconds + CPU_seconds
```

---

## 7. Submission Score (Middle of 3 Runs)

```
score = middle_of(run1_total, run2_total, run3_total)
```

**Critical rule: ALL 3 runs must be valid.** If any run is invalid (wrong output format, crash, timeout, memory overrun), the entire submission is rejected.

### Rounding
```
rounded_score = floor((total_us + 50,000) / 100,000) / 10
```

This rounds to 0.1 seconds with halves rounded up.

---

## 8. Score-Sensitive Engineering Decisions

### Decision 1: Worker Count
Each worker costs 2 seconds. Using fewer workers reduces overhead but may increase the busiest worker's load.

Example: 10 tests, each 1 second.
- 1 worker: cost = 10,000 + 2,000 = 12,000 ms
- 2 workers (5 each): cost = 5,000 + 4,000 = 9,000 ms
- 5 workers (2 each): cost = 2,000 + 10,000 = 12,000 ms
- 8 workers (2,1,1,1,1,1,1,2): cost = 2,000 + 16,000 = 18,000 ms

**Insight:** There is an optimal worker count that balances parallelism vs overhead. It depends on the test runtime distribution.

### Decision 2: Miss Penalty vs Over-Selection
A miss costs 300 seconds = 300,000,000 ms.
If over-selecting adds 100 seconds of test runtime but avoids a miss, it is worth it.

**Insight:** The miss penalty dominates. Conservative over-selection is strongly preferred over aggressive under-selection.

### Decision 3: CPU Time vs Simulated Time
CPU time is additive. If dynamic analysis (running pytest during decision) costs 50 seconds of CPU but reduces simulated time by 100 seconds, it is worth it.

**Insight:** However, with only 3 minutes runtime and 2 CPUs, there is limited room for dynamic analysis. Precomputation at build time is the dominant strategy.

### Decision 4: Empty Selection
For commits with no failing tests, selecting no workers costs 0.
For commits with failing tests, selecting no workers costs 300 seconds.

**Insight:** Risk stratification is essential. We need to identify commits that are likely harmless vs likely breaking.

---

## 9. Mathematical Optimization Problem

Given:
- Set of tests `T` with durations `d(t)`
- Set of failing tests `F` for a commit (unknown at decision time)
- Maximum 8 workers

Minimize:
```
E[sum over commits of (max_worker_load + 2*num_workers + 300*miss)] + CPU
```

Subject to:
- All selected tests are from `tests.json`
- No duplicate tests in a commit
- At most 8 workers per commit
- One output line per commit

This is a stochastic optimization problem where `F` is the hidden variable we are trying to cover.

---

## 10. Baseline Analysis

Baseline: 1,614.1 seconds (run all tests across 3 workers)

Assuming ~1000 tests with average runtime ~0.5s:
- Total test time ~500s
- 3 workers: busiest ~167s + 6s overhead = ~173s per commit
- For 30 commits: ~5,190s... this doesn't match 1,614.1s

**[INFERENCE]** The baseline must be using a different test set or the 30 sample commits have varying test counts. The exact baseline composition requires inspection of the starter kit.

Best score: 138.1s
Improvement over baseline: 11.7x

**[INFERENCE]** The best score achieves near-perfect test selection with very few misses and optimal worker scheduling.
