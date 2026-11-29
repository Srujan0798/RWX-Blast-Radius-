# Layer A — Build-Time Intelligence & Metadata Generation

## 1. Fourteen-Stage Build Pipeline (`eb11aec` Only)
1. **Repository Identification & Verification:** Verify `sqlglot` git HEAD equals `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` (`VERIFIED`).
2. **Pure-Python Source Inspection:** Install/inspect `sqlglot` without `[c]` mypyc compilation so Python AST and `co_names` match runtime semantics (`ARCHITECTURAL DECISION`).
3. **Python Source Parsing:** Parse every `.py` file under `sqlglot/` and `tests/` with `ast.parse`; record syntax-safe spans.
4. **AST Generation:** Build per-file interval trees `(start_line, end_line) -> CodeElement(Module|Class|Function|SharedVariable)`.
5. **Symbol Extraction:** Assign dense integer `sym_id`s and canonical dotted names (`sqlglot.dialects.postgres.Postgres.Parser`).
6. **Module & Import Analysis:** Resolve `import` / `from ... import ...`, `__init__.py` re-exports, `__all__`, and flag `importlib` / `__import__` / `pkgutil` dynamic loaders (`Visible[t]` per [NameRTS](https://arxiv.org/html/2605.25356v1)).
7. **Baseline Coverage Analysis:** Execute `pytest` with per-test coverage contexts (`coverage.py` dynamic_context=`test_function` or `sys.monitoring`) separating **collection-time** imports from **test-body** execution lines (`HYPOTHESIS`).
8. **Test-to-File Mapping:** Map `test_nodeid -> test_file`, detect `inspect.getsource` / `__doc__` / AST-reading tests (`RSK-009` mitigation).
9. **Fixture Dependency Mapping:** Map `conftest.py` fixtures, `autouse=True` scopes, and `unittest.TestCase` `setUp`/`setUpClass` inheritance to affected test bitsets.
10. **Permitted Name & Dependency Graph Construction:** Clean-room MIT implementation of `dis.hasname` (`co_names`) bipartite `CodeElement <-> Name` graph, critical-function pruning (`N=500`), and context tags (`non-attr`, `sure-attr`, `amb-attr`).
11. **Metadata Generation:** Pack dense ID tables, bitsets, and reverse indexes.
12. **Compact Artifact Serialization:** Write deterministic JSON + compact binary bitset files into `/app/meta/`.
13. **Build-Time Validation:** Verify zero unknown files, round-trip bitset integrity, total size `< 5 MB` (well below `20 MB` repo cap).
14. **Reproducible Packaging:** Bake `/app/meta/` into `linux/amd64` Docker image (`--platform linux/amd64`).

## 2. Generated Artifact Specification

| Filename | Purpose | Data Structure | Generation Process | Required Inputs | Size Estimate / Plan | Runtime Consumer | Compliance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `meta_manifest.json` | Versioning & integrity | Dict `{commit_sha, schema_v, sha256s}` | SHA-256 hash of all artifacts | All Layer A outputs | `< 2 KB` | `M1` | `VERIFIED` compliant |
| `symbol_spans.json` | Line-to-symbol lookup | `file -> sorted [(start, end, sym_id, kind)]` | AST visitor over `.py` files | `sqlglot@eb11aec` `.py` | `~300–700 KB` (measure in P2) | `M2`, `M3` | `VERIFIED` compliant |
| `import_graph.json` | Module & re-export closure | CSR `mod_id -> [dep_mod_ids]`, `Visible[t]` | Static AST import + `__init__.py` resolver | `sqlglot@eb11aec` `.py` | `~150–400 KB` | `M4`, `M5` | `VERIFIED` compliant |
| `name_graph.json` | Clean-room NameRTS graph | `sym_id -> [name_ids]`, `name_id -> [(sym_id, ctx_tag)]`, `critical_names` | Bytecode `co_names` + `dis.hasname` (`N=500`) | Compiled `.pyc` of `eb11aec` | `~500 KB–1.5 MB` | `M4`, `M5` | `VERIFIED` (Clean-room MIT) |
| `cov_bitsets.bin` | Per-line test-body coverage | Zlib-compressed `(file_id, line) -> int bitset` + collection bitset | `pytest` + `coverage.py` per-test context | `eb11aec` test run | `~500 KB–2 MB` (measure in P2) | `M4`, `M5` | `VERIFIED` (Explicitly permitted) |
| `fixture_map.json` | Fixture & `conftest` blast radius | `fixture_file/sym -> test_bitset`, `doc_reader_tests` | `pytest --fixtures` + AST `inspect`/`__doc__` scan | `eb11aec` `tests/` | `~50–150 KB` | `M4`, `M7` | `VERIFIED` compliant |

*Compliance Note:* **Zero** patch-specific failure-test lookup tables are generated or stored (`VERIFIED` rule compliance).
