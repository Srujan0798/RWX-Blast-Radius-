# Adversarial Attack A — Missed Failing Tests (`+300.0 s` Penalty Catalogue)

Classification key: `Demonstrated FN` (none in Phase 1), `Theoretically Possible FN`, `Unknown Dependency`, `Deliberately Unsupported`.

| # | Scenario | Trigger | Why Architecture Misses It | Detecting Component | Detectable from Permitted Info? | Conservative Fallback | Validation Exp | Class |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **File-level miss** | New helper file imported dynamically | Not in `eb11aec` file graph | `M3` | Yes (unknown file) | Tier 4 (`all_tests`) | `ADV-03` | Theoretically Possible FN |
| 2 | **Incomplete import** | Conditional `if TYPE_CHECKING:` or lazy import | Static top-level import scan misses | `M3`/`M4` | Partial (AST scan) | Tier 3 reverse-import + cov | `EXP-D01` | Theoretically Possible FN |
| 3 | **Unresolved name** | Renamed method/symbol in patch | `eb11aec` `name_graph` lacks new name | `M3` | Yes (diff vs `symbol_spans`) | Tier 3/4 on unknown symbol | `ADV-08` | Theoretically Possible FN |
| 4 | **Dynamic attribute** | `getattr(dialect, name)` | Invisible to `co_names` attribute lookup | `M3` | Yes (`getattr` AST flag) | Tier 3/4 when `getattr` site touched | `ADV-10` | Theoretically Possible FN |
| 5 | **Reflection** | `globals()`, `locals()`, `vars()`, `dir()` | Bypasses static symbol binding | `M3` | Yes (builtin call scan) | Tier 4 | `EXP-D05` | Theoretically Possible FN |
| 6 | **Decorators** | `@dialect_register` / class decorator | Wrapper side-effects at import time | `M4` | Yes (`collection_cov_bitset`) | Union `collection_cov` on decorator edit | `EXP-D04` | Theoretically Possible FN |
| 7 | **Inheritance** | Base `Parser`/`Generator` method edit | Subclass doesn't re-declare method | `M4`/`M5` | Yes (`SymbolGraph` + `sure-attr` disabled) | Disable `sure-attr` pruning | `EXP-D02` | Theoretically Possible FN |
| 8 | **Monkey patching** | `cls.method = fn` in test/module | Runtime-only edge | `M3`/`M4` | Partial (`setattr` scan) | Tier 3/4 on `setattr` | `EXP-D06` | Unknown Dependency |
| 9 | **Shared variables** | `TRANSFORMS` / `FUNCTIONS` dict mutated | `N=500` critical-name pruning drops common dict! | `M4`/`M5` | Yes (remove from prune set) | **NEVER prune `SharedVariable` registries** | `ADV-05` | **HIGH-CONFIDENCE RISK** |
| 10 | **Global state** | Module-level cache / singleton mutated | Cross-test state leakage | `M4` | Partial | `fixture_map` + Tier 3 | `EXP-D08` | Unknown Dependency |
| 11 | **Import-time effects** | Top-level code in `__init__.py` | Test-body coverage excludes import time | `M4` | Yes (`collection_cov_bitset`) | Tier 3/4 on `__init__.py` & top-level | `EXP-D07` | Theoretically Possible FN |
| 12 | **Dynamic imports** | `importlib.import_module(f"...")` | String-constructed module path | `M3` | Yes (`importlib` AST flag) | Tier 4 | `EXP-D01` | Theoretically Possible FN |
| 13 | **Runtime dispatch** | Dict dispatch `HANDLERS[tok]()` | Indirect call through dict | `M4`/`M5` | Yes (via `cov_bitsets` + NameRTS) | Keep all `amb-attr` targets | `EXP-D10` | Theoretically Possible FN |
| 14 | **Test fixtures** | `conftest.py` or `unittest.TestCase.setUp` | Helper edit outside test body | `M4` | Yes (`fixture_map.json`) | Tier 4 on `conftest.py` | `EXP-F06` | Theoretically Possible FN |
| 15 | **Indirect calls** | Callback passed to `walk()`/`transform()` | Call graph misses higher-order flow | `M4` | Yes (NameRTS `non-attr` + cov) | Union coverage + NameRTS | `EXP-D09` | Theoretically Possible FN |
| 16 | **Cross-module deps** | Re-export via `__init__.py` alias | Naive import map stops at `__init__` | `M4` | Yes (`Visible[t]` closure) | Multi-hop re-export closure | `EXP-F04` | Theoretically Possible FN |
| 17 | **Multiple changed files** | Coordinated edit across 2+ modules | Per-file heuristic under-selects interaction | `M5` | Yes | Union all files; Tier 4 if `>5` core files | `B-IN-05` | Theoretically Possible FN |
| 18 | **Renamed files** | `rename from a.py` `rename to b.py` | `b.py` absent from `eb11aec` maps | `M2` | Yes (`rename from/to`) | Query `a.py` + Tier 3/4 | `ADV-03` | Theoretically Possible FN |
| 19 | **Deleted files** | `+++ /dev/null` | Dependents fail with `ImportError` | `M2`/`M5` | Yes (`deleted` flag) | Full reverse-import closure of deleted file | `ADV-04` | Theoretically Possible FN |
| 20 | **Transitive deps** | `A -> B -> C` where `M5` stops at 1 hop | `C` calls `B` which calls `A` | `M5` | Yes (full BFS) | Full transitive BFS with `visited` bitset | `EXP-F07` | Theoretically Possible FN |
| 21 | **External config** | `pyproject.toml` / `.sqlglot` data files | Non-`.py` files unindexed in AST/cov | `M3` | Yes (non-`.py` flag) | Tier 4 (`all_tests`) | `B-IN-04` | Theoretically Possible FN |
| 22 | **Unrecognized patch** | Binary diff / malformed `@@` hunk | `M2` skips or misparses line numbers | `M2` | Yes (`parse_ok=False`) | Tier 4 (`all_tests`) | `ADV-01` | Theoretically Possible FN |
