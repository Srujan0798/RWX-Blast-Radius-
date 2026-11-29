# Scoring-Aware Optimization Analysis (`VERIFIED FACT` + `TECHNICAL INFERENCE`)

- **Trade-Off 1 (CPU vs Selection):** Precomputing `eb11aec` maps once and committing `<5 MB` keeps runtime CPU `< 0.5 s` (1:1 score impact), whereas running `pytest` at runtime burns 2-CPU budget.
- **Trade-Off 2 (Worker Overhead vs Makespan):** For a commit with `T = 6 s` of selected tests, `k = 2` workers yields `~3 + 4 = 7 s`, whereas `k = 8` yields `~0.75 + 16 = 16.75 s` (`+9.75 s` wasted). Adaptive $k^*$ eliminates this penalty.
- **Trade-Off 3 (Miss Cliff vs Precision):** Adding `0.5 s` of uncertain tests to avoid a `1%` miss risk (`0.01 * 300 = 3.0 s` expected penalty) is strictly score-positive.
