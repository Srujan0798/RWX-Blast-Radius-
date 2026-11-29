# Unresolved Questions Entering P08/Phase 2

1. Exact number of tests and per-test runtime distribution in `/data/tests.json` (determines `coverage.py` collection time and LPT headroom).
2. Whether `sqlglot` tests at `eb11aec` use `pytest` parameterization/subtests that share one `tests.json` ID.
3. Exact `SCORING.md` millisecond rounding rule (`round` vs `ceil`).
