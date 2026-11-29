# Unresolved Engineering Decisions (Deferred to Phase 2)

All items below are marked `UNRESOLVED` because `SCORING.md`, `rules.md`, and `blast-radius-sample.tar.gz` were inaccessible in the Phase 1 cloud sandbox:

1. **`tests.json` Exact Schema:** Exact JSON keys (e.g., `id` type `int` vs `str`, `nodeid` format, `duration` unit `s` vs `ms`, fixture/marker fields).
2. **`SCORING.md` Internals:** Exact `cpu_s` measurement (user+sys vs wall), rounding rule (`round` vs `ceil` to `0.1 s`), and tie-break handling on `missed_commit`.
3. **Sample & Final Batch Scale:** Exact number of commits in `make sample`, patch size distribution, and whether `sqlglot` tests use `unittest` vs `pytest` fixtures predominantly.
4. **Layer A Coverage Runtime:** Exact wall time to collect per-test coverage on `sqlglot@eb11aec` inside the `4 CPU / 8 GB / 10m` Docker build environment.
5. **Comment-Reader Tests:** Count of tests in `sqlglot@eb11aec` that inspect source/docstrings (`inspect.getsource`, `__doc__`).
