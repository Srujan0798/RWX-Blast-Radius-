# Architecture A — Conservative Baseline Selector

- **Pipeline:** Parse `/data/commits/<id>.patch` for modified `.py` paths -> traverse reverse transitive `import` graph (including parent `__init__.py`) + `conftest.py` fixtures -> emit all reachable test IDs across `k*` workers.
- **Safety vs Overhead:** High safety (`~100%` for pure Python imports), `< 10 ms` CPU per commit, trivial implementation.
- **Limitation (`RESEARCH RESULT`, `NameRTS`):** Python's eager `__init__.py` importing causes `83.27%` average source-file fanout per test, leaving file-level `EkstaP` at only `7.42%` test skip. Essential as our Phase 2 comparator (`EXP-02`), insufficient for `< 150 s`.
