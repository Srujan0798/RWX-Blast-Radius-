# Research Area D — Static Program Analysis (`BIB-01`, `BIB-06`)

| Method | Required Input | False-Positive Source | False-Negative Source | Complexity | RWX Fit |
| --- | --- | --- | --- | --- | --- |
| **File Import Graph** | AST `import` + `__init__.py` | Eager package imports | `importlib`, reflection | $O(V+E)$ | Coarse pre-filter |
| **Call Graph (`PyCG`)** | Whole-program points-to | Dynamic arg merging | Missing `49%+` dynamic edges | High / OOM risk | **Unsafe alone** |
| **AST + Bytecode (`NameRTS`)** | `ast` + `dis.hasname` | `amb-attr` name collisions | `eval`/`exec`, external callbacks | $O(E + N)$ per patch | **Core static engine** |
