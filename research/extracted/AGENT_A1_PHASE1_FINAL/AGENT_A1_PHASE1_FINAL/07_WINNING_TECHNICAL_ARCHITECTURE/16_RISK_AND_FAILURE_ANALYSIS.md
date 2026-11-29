# Risk & Failure Analysis

1. **Map Generation Timeout (`>10 min` build):** Running per-test `coverage.py` inside Docker build on every submission could time out. *Mitigation:* Generate `eb11aec` maps once locally, compress `< 5 MB`, and commit to git.
2. **Hidden Comment/Docstring Failures:** Bytecode/AST diffing that skips comments misses docstring/source-inspecting tests. *Mitigation:* Build-time scan of `tests/` for `inspect`, `__doc__`, `open(`.
3. **Over-Pruning `N=500` Critical Functions:** If a critical function is invoked dynamically on an unseen edit path, pruning causes a `300 s` miss. *Mitigation:* Keep newly added/modified callers unpruned and retain Tier 3 fallback.
