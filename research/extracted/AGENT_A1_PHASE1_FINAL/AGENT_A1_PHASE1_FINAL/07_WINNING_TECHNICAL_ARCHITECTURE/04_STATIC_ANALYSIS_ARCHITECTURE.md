# Architecture Family B — Static AST & Symbol-Level Impact

- **Pipeline:** `PATCH -> CHANGED FILES -> AST HUNK-TO-SYMBOL -> SYMBOL REFS -> CANDIDATE TESTS -> SELECTION`.
- **Trustworthy vs Unsafe:** Trustworthy for direct top-level function/class renames and isolated dialect methods; unsafe alone for `getattr`, metaclass dialect registries (`Dialect`), callbacks, and `importlib`.
