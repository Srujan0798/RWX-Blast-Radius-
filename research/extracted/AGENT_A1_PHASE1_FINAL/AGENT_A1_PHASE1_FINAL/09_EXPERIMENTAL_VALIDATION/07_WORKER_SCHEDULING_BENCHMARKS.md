# Validation Stage G — Worker Scheduling Benchmarks (`EXP-G01`..`EXP-G08`, Status: `PLANNED`)

Evaluates `M8` **independently** of test selection by feeding identical fixed `SelectedTests` snapshots (small `<=5` tests, medium `50–200` tests, skewed long-tail, and full suite) across all 8 policies:

1. **`EXP-G01`: Fixed `k=1`** (baseline `2.0 s` overhead, zero parallelism).
2. **`EXP-G02`: Fixed `k=2`** (`4.0 s` overhead).
3. **`EXP-G03`: Fixed `k=4`** (`8.0 s` overhead).
4. **`EXP-G04`: Fixed `k=8`** (`16.0 s` overhead; tests whether `2*k` penalty hurts small sets).
5. **`EXP-G05`: Adaptive $k^*$ Round-Robin**.
6. **`EXP-G06`: Adaptive $k^*$ Greedy List Scheduling** (unsorted).
7. **`EXP-G07`: Adaptive $k^*$ Graham LPT** ([Graham 1969](https://epubs.siam.org/doi/10.1137/0117039)).
8. **`EXP-G08`: Adaptive $k^*$ Graham LPT + 1-Swap** (P08 primary).

- **Measured Metrics:** `L_max` (`busiest_worker_test_s`), `2*k` (`WORKER_OVERHEAD_SECONDS`), load imbalance `(L_max - L_mean) / L_mean`, scheduling `CPU_SECONDS`, and `OFFICIAL_SCORE`.
- **Decision Rule:** Confirm `EXP-G08` strictly dominates `EXP-G01..G07` on `L_max + 2k + cpu_s` across all 4 workload regimes; verify `k=0 -> []` when `selected == []`.
