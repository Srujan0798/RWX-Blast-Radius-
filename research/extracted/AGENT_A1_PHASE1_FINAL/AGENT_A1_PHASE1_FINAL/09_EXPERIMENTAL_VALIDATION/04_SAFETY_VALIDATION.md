# Validation Stage D — Safety Experiments & Dynamic Python Audit

Status: **`PLANNED`**. Tests each of the 9 selection methods against dynamic Python hazards in `sqlglot@eb11aec`.

## 1. Evidence Classification of Safety Claims
- **Static Safety Argument:** Soundness holds only under closed-world static assumptions (e.g., no `eval`/`importlib`).
- **Empirical Safety Evidence:** Observed `0` misses across `blast-radius-sample.tar.gz` + synthetic suite.
- **Statistical Confidence:** Wilson/binomial lower bound on sample commits (insufficient alone given `+300 s` penalty).
- **Untested Assumption:** Any dynamic feature not yet exercised in Phase 2.

## 2. Dynamic Python Hazard Matrix (`EXP-D01`..`EXP-D10`, Status: `PLANNED`)
| ID | Dynamic Feature | Risk to Static/NameRTS | Expected Safe Behavior (`M3`+`M7`) |
| --- | --- | --- | --- |
| **EXP-D01** | Dynamic imports (`importlib`, `__import__`) | Missing edges in `import_graph` | `M3` flags `DYNAMIC_META`; `M7` escalates to Tier 3/4. |
| **EXP-D02** | Inheritance & MRO overrides (`Dialect` subclasses) | Base method edit affects subclasses | `NameRTS` `sure-attr`/`amb-attr` + `SymbolGraph` subclass edges. |
| **EXP-D03** | Shared module variables / registries | Constant/dict edit affects readers | `NameRTS` `SharedVariable` `CodeElement` edges + coverage. |
| **EXP-D04** | Decorators (`@property`, `@cache`, custom) | Wrapper execution hidden from AST body | Build-time `coverage.py` captures decorated call paths. |
| **EXP-D05** | Reflection (`getattr`, `hasattr`, `globals()`) | Invisible to `co_names` attribute lookup | `M7` Tier 3/4 fallback when `getattr`/`globals` site edited. |
| **EXP-D06** | Monkey patching (`setattr` on module/class) | Runtime-only binding | Coverage + `amb-attr` conservative union. |
| **EXP-D07** | Import-time side effects / `__init__.py` | Triggered at collection, not test body | `M4` retains `collection_cov_bitset` for Tier 3 `__init__.py` edits. |
| **EXP-D08** | Global state mutation across tests | Order-dependent or shared fixture state | `fixture_map.json` + `autouse` closure. |
| **EXP-D09** | Incomplete static call graphs (cf. [PyCG](https://arxiv.org/html/2403.00539v1) `49%` dynamic recall) | Standalone AST misses `~51%` dynamic edges | Mitigated by `cov_bitsets.bin` + `NameRTS` + `M7` Guard. |
| **EXP-D10** | Dynamic dispatch / polymorphism | Unresolved receiver type | `NameRTS` `amb-attr` keeps all matching method-name targets. |
