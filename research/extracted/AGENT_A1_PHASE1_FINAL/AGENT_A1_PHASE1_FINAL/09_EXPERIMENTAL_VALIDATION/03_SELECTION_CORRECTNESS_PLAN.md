# Validation Stage C — Test-Selection Correctness & Official Miss Accounting

## 1. Ground-Truth & Metric Definitions
Using only official practice ground-truth labels from `blast-radius-sample.tar.gz` (never fabricated):
- **Selected Set ($S_c$):** Union of test IDs across all workers emitted for commit $c$.
- **Ground-Truth Failing Set ($F_c$):** Official failing test IDs for commit $c$.
- **Missed Failing Tests ($M_c = F_c \setminus S_c$):** False negatives.
- **Missed Commit Indicator:** $I_c = 1$ if $|M_c| > 0$, else $0$.
- **Precision:** $|S_c \cap F_c| / |S_c|$ (when $|S_c| > 0$).
- **Recall:** $|S_c \cap F_c| / |F_c|$ (when $|F_c| > 0$).
- **Selection Ratio:** $|S_c| / |T_{\text{all}}|$.

## 2. Why Generic Precision/Recall Cannot Replace Official Score
A selector with `99%` recall that misses `1` failing test on `1` commit incurs `+300.0 s` (`300 * missed_commit`), wiping out `~20x` worth of precision gains. Therefore:
1. **Primary Correctness Gate:** `missed_commit == 0` across **all** evaluated practice commits (`Miss Count = 0`).
2. **Secondary Efficiency Metric:** `busiest_worker_test_s + 2*num_workers + cpu_s` conditioned on `missed_commit == 0`.
3. Every benchmark ledger row records `MISSED_TEST_COUNT`, `FALSE_POSITIVE_COUNT`, `SELECTED_TEST_COUNT`, `SIMULATED_TEST_SECONDS`, `OFFICIAL_SCORE` separately.
