# Engineering Hypotheses for Phase 2 (`HYPOTHESIS`)

- **H1 (Sub-File Coverage + NameRTS Intersection):** Precomputing test-function-level `coverage.py` + NameRTS symbol indices on `eb11aec` will cut `sqlglot` selected test time below file-level `EkstaP` by >60% while keeping `0` misses on the 30 sample commits.
- **H2 (Source-Inspecting & Import-Error Guard):** Scanning `sqlglot/tests` at build time for `inspect`, `ast`, `__doc__`, and module-level side effects will eliminate unseen comment-only and import-error misses.
- **H3 (Adaptive $k^*$ LPT + 1-Swap Refinement):** Choosing $k^* = \arg\min_{k \in 1..8}(\text{makespan}_k + 2k)$ will beat fixed 3-worker or fixed 8-worker baselines by >10 s across 30 commits.
