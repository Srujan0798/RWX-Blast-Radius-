# Generalization & Unseen-Test Robustness

- **Zero Memorization:** Maps depend solely on `sqlglot@eb11aec`—never on practice commit IDs or patch hashes (`VERIFIED FACT` compliant).
- **Unseen Edit Coverage:**
  - *New/Modified Imports & `__init__.py`:* Tier 3 expands to all package importers.
  - *Dialect/Parser Metaclass Registration:* Build-time scan tags `Dialect` subclasses and parser dispatch tables so edits propagate to dialect suites.
  - *Comment-Only / Docstring Edits:* Build-time scan flags tests reading `__doc__` or source files; otherwise comment-only edits in non-inspected code avoid full-suite runs safely.
  - *Import-Error Tests:* Any syntax error or top-level import failure in a module triggers all tests importing that module.
