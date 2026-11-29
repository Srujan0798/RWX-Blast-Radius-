# Research Area B — Python-Specific RTS Challenges (`BIB-01`, `BIB-06`, `BIB-07`)

1. **Dynamic Typing & Incomplete Call Graphs:** In [DyPyBench](https://arxiv.org/html/2403.00539v1), `PyCG` failed on `11/50` projects and recovered only `49%` of dynamic `DynaPyt` call edges—making call-graph RTS unsafe in Python.
2. **Eager Importing (`__init__.py`):** Importing `sqlglot.dialects.postgres` implicitly executes `sqlglot/__init__.py` and `sqlglot/dialects/__init__.py`. `NameRTS` measured that in Python, a single test file imports `83.27%` of source files on average, collapsing file-level RTS (`EkstaP`) to `7.42%` skip rate.
3. **Decorators, Reflection, Fixtures & Shared State:** `pytest` fixtures appear as function parameters (local variables in bytecode `co_varnames`), registry decorators execute at import time, and `getattr` / operator overloading hide static edges.
