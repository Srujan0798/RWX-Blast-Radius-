# Unresolved Research Questions Entering Phase 2

1. What fraction of `sqlglot` tests share a single large file (e.g., `test_dialects.py`, `test_optimizer.py`) and how long does per-test `coverage.py` collection take on `eb11aec`?
2. Does `sqlglot` at `eb11aec` contain tests that inspect source docstrings/comments or use dynamic dialect registration (`metaclass=Dialect`)?
3. What is the exact CPU-time vs test-time trade-off on the 2-CPU `linux/amd64` scorer?
