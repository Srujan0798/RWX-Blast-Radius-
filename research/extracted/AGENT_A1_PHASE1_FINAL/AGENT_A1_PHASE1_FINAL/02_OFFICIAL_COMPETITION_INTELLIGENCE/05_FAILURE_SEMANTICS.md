# Failure Semantics (`SRC-02`)

- **What Fails Means (`VERIFIED FACT`):** A test fails on a commit when `pytest` reports a **failure**, an **error**, or a **timeout**, or when **its file cannot be imported**. A test with subtests is one test; one failing subtest fails it.
- **Zero-Test Selection (`VERIFIED FACT`):** Some changes break nothing; `"workers": []` costs `0`.
- **Comment-Only Trap (`VERIFIED FACT`):** Official rule explicitly warns: *"A change that only adds a comment is not promised to be harmless."* (e.g., AST/line-number checks, linters, or docstring-parsing tests).
- **Safe vs Unsafe Omission (`INFERENCE`):** Returning `workers: []` is safe only when the diff touches files/symbols provably unexecuted and uninspected by any test; any uncertainty around imports, `__init__.py`, `conftest.py`, decorators, or metaclasses requires conservative inclusion.
