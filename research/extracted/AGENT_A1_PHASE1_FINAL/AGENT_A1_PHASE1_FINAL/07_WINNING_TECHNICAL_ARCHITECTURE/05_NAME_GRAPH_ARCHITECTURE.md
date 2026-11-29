# Architecture Family C — NameRTS-Inspired Name-Dependency Analysis

- **Reference:** [NameRTS (arXiv:2605.25356)](https://arxiv.org/html/2605.25356v1) & [`ZJU-CTAG/NameRTS`](https://github.com/ZJU-CTAG/NameRTS) (Apache-2.0 -> clean-room MIT re-implementation).
- **Transferable:** Bipartite `CodeElement` (`Module`, `Class`, `Function`, `SharedVariable`) <-> `Name` graph, `dis.hasname` (`co_names`), `non-attr`/`sure-attr` context pruning, `importlib` + `__init__.py` closure.
- **RWX Simplification:** Collect top-500 critical-function invocations **at build time** per test ID rather than runtime `pytest-xdist` probes; add explicit comment/docstring guard.
