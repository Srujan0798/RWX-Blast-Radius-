# Architecture B — Python AST Static Analysis

- **Pipeline:** Parse unified diff line hunks -> map changed line numbers to enclosing AST `ClassDef` / `FunctionDef` / `AsyncFunctionDef` / module-level `Assign` -> propagate symbol names through AST `Name` and `Attribute` references.
- **Uncertainty Sources (`VERIFIED FACT`):** Dynamic typing (`obj.method()`), `getattr`/`setattr`, `metaclass` dialect registration, `eval`/`exec`, and `pytest` fixtures (parameter names).
- **Verdict:** Incomplete alone for dynamic dispatch; serves as the diff-to-symbol front-end for Arch C/D/G.
