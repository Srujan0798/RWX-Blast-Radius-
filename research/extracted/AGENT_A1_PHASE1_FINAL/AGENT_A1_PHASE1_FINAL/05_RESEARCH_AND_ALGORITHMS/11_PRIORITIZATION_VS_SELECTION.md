# Research Area I — Prioritization vs Selection (`BIB-10`: ISSTA 2024)

- **[Cheng et al. (ISSTA 2024)](https://shuaiwang516.github.io/pub/longRTS.pdf):** Evaluated 59 TCP techniques on `21,255` CI builds (`LRTS`), finding faster-tests-first + recent-failure heuristics win on `APFDc`.
- **Why TCP Is Rejected as Primary for RWX:** RWX runs *all* selected tests in a commit to completion (no early-stop on first failure) and gives *zero* cross-commit failure history. Execution order within a worker does not change `max_w load(w)`.
