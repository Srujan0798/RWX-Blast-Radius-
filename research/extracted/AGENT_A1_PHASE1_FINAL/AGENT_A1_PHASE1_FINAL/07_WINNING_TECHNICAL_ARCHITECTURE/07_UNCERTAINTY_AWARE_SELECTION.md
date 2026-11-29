# Architecture Family E — Uncertainty-Aware Selection

Four-tier deterministic escalation (distinguishing empirical coverage from formal guarantees; zero invented probabilities):
1. **Tier 1 (Direct):** Test-body coverage hit or direct AST symbol match -> **Include**.
2. **Tier 2 (Indirect Graph):** NameRTS reachability within `Visible[t]` -> **Include**.
3. **Tier 3 (Structural Uncertainty):** Edits to `__init__.py`, `conftest.py`, `Module` top-level statements, registry decorators, or metaclasses -> **Include all package/fixture importers**.
4. **Tier 4 (Comment / Syntax / Unparseable):** Comment/docstring edits in files read by source-inspecting tests, or diff parse errors -> **Full/module conservative fallback**.
