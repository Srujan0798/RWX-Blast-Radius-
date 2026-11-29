# Architecture E — Uncertainty-Aware Conservative Selection

Because `1` missed commit costs **`+300.0 s`** (`VERIFIED FACT`), we define a 4-tier deterministic escalation ladder (no fabricated probabilities):
- **Tier 1 (Direct Impact):** Modified line/symbol in test-body coverage or direct AST reference -> **Select test**.
- **Tier 2 (Indirect Graph):** Reachable via NameRTS `non-attr` / `sure-attr` / `amb-attr` + `Visible[t]` -> **Select test**.
- **Tier 3 (Structural Uncertainty):** Patch modifies `__init__.py`, `conftest.py`, `Module` top-level side effects, registry decorators, or `metaclass` -> **Expand to all tests importing that package/fixture**.
- **Tier 4 (Comment / Source-Inspection / Unparseable Diff):** Patch touches comments/docstrings in files read by source-inspecting tests (detected via build-time scan of `tests/`), or diff parser encounters syntax/rename ambiguity -> **Conservative full/module fallback**.
