# 07 — Graph Engineering Map

Agent CPX · P04 v1.0 · 2026-11-21 ~10:45 UTC

## Principle
A graph earns its place only if it changes a selection decision (recall or seconds) or the order of work. Product graphs are **plain dicts and bitsets in data files**. They are built from the pinned commit eb11aec (allowed A1–A4, 08/06) and loaded at run time. No graph library and no graph database go in the image (P01 blueprint §7, unchanged).

## Measured baselines
- **E-P4-1** (`tools/graph_cost_probe.py`, `evidence/E-P4-1_graph_cost.json`): stdlib `ast` over `sqlglot/` + `tests/` at eb11aec (sandbox, x86_64, Py 3.14.8). Result: **250 modules, 1,155 internal import edges, 2,201 top-level symbols, 74,561 bytes JSON, 1.33 s CPU, byte-identical over 2 runs.**
- **E-P4-2** (`evidence/E-P4-2_graphify_run.json`): Graphify 0.9.114 AST-only over `sqlglot/` (184 files). Result: **5,838 nodes, 21,658 edges (calls 5,003 · references 4,518 · method 2,554 · contains 2,269 · uses 2,208 · inherits 1,932 · imports 1,416 · imports_from 1,005 …), 6.86 MB, 9.4–10.5 s wall, identical hash over 2 runs. 2,632 edges (12 %) are INFERRED**, without any LLM.
- **Pre-P01 coverage DB** (`/tmp/br/cov.db`, IR-010): coverage.py with per-test contexts. 1,616 contexts, 184 measured files, 25,988 line-bit rows, 7.4 MB raw. The full suite under coverage took 219 s in the sandbox (08/07).
- Fixture tree: 63 files, 5.7 MB under `tests/fixtures`. 60 `test_*.py` files.

## Candidate graphs

| # | Graph | Nodes | Edges (direction) | Weights | Construction | Storage (est.) | Build cost | Run-time cost | Expected accuracy benefit | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| G1 | Source-file graph | files (sqlglot/, tests/) | containment file → package | none | `os.walk` | < 10 KB | ms | negligible | baseline: changed file → owning package | ship (as part of G2) |
| G2 | Module-import graph | 250 modules | importer → imported (reverse for impact) | none, or hop count | stdlib `ast` (E-P4-1) | ~25 KB of the 74.6 KB | 1.3 s (all of E-P4-1) | load + reverse BFS ≈ ms (HYPOTHESIS) | catches import-breaking edits (fail every test in importing files, 08/05) | **ship** |
| G3 | Function/symbol graph | 2,201 top-level symbols (+ methods if needed) | definer → readers (attribute/name reads); class → subclasses (`inherits`) | none | stdlib `ast`, name resolution within module + `from x import y` | ~50–500 KB (HYPOTHESIS; depends on methods) | seconds | ms | O-4 read-site maps: class-body constant, `TRANSFORMS` entries, dialect inheritance. Narrows module-level over-selection without misses. | **ship if E-P4-4 shows Δseconds < 0 at Δmisses = 0** |
| G4 | Test → source coverage graph | tests (1,616 contexts) × source lines | source line → tests (reverse index) | optional: test duration from `tests.json` | coverage.py contexts, or `sys.monitoring` (S-083), at eb11aec in the labelling image | compact bitset ≪ 20 MB (HYPOTHESIS, 08/07 §7.2) | ≈219 s offline (sandbox) | ms per changed hunk | the primary selector signal (Ekstazi/STARTS family, S-015/S-021) | **ship** |
| G5 | Fixture dependency graph | 63 fixture files, tests | fixture → tests that read it | none | static search for fixture loaders + dynamic file-open tracing during the coverage run | < 50 KB | part of G4 run | ms | fixture edits are not code, so coverage misses them; A3 named "fixtures" is allowed | **ship** |
| G6 | Change-impact graph | union view of G2+G3+G4+G5 for one patch | changed entity → candidate tests | confidence class (direct-cover / import-only / unknown) | computed **at run time** from the patch × maps | none stored | — | ms | makes uncertainty explicit, which feeds D-11 (never empty on unknown) and free-capacity fill (O-2) | **ship as a computation, not a stored artefact** |
| G7 | Test execution graph | tests and workers | test → worker assignment | recorded duration (ms) from `tests.json` | packer at run time (LPT/fill-to-max-load, Graham S-022) | none | — | µs–ms | seconds only (no recall effect); exact search over 1–8 workers (O-7) | **ship (packer)** |
| G8 | Agent task DAG | Phase 2 tasks N1…N12 | prerequisite → dependent | estimated hours | hand-written in `PLAN.md` | text | — | — | wall-clock, conflict-free parallelism (04) | **dev-time only** |
| G9 | Graphify knowledge graph | 5,838 | 11 relation types | EXTRACTED / INFERRED | `graphify update` | 6.86 MB | ~10 s | — | dev-time exploration and cross-check of G2/G3 | **dev-time only; never ship** (INFERRED edges, size, non-stdlib dependency) |
| G10 | Call graph (full) | functions/methods | caller → callee | none | static, unsound in Python (dynamic dispatch) | MB | seconds–minutes | ms | low over G4: coverage already observes executed calls. Static calls add only for code not executed by any test. | **REJECTED** for the product (complexity > benefit). G9 provides it for exploration. |

## Data-structure choices
- **Adjacency as `dict[str, list[int]]`** with tests as integer ids. Test sets are Python `int` bitsets (bitwise OR for union). 1,616 tests means a 202-byte int per set.
- **Serialisation:** one JSON file (or `marshal`, if E-P4-5 shows a measurable load-CPU gain), sorted keys, built by a script that records the sqlglot commit, tool versions and command (08/06 §6.3).
- **No keys from patches or edit kinds.** Every key is a code location in eb11aec: a module, symbol, line range or fixture path.

## Algorithms
| Need | Algorithm | Cost |
| --- | --- | --- |
| impacted modules | reverse BFS on G2 from changed modules | O(V+E) = ~1.4 k steps |
| impacted tests via coverage | per changed line range: OR of bitsets | O(lines changed) |
| uncertainty class | rule ladder: covered-line → symbol-reader → import-only → unknown → fallback set | O(1) per entity |
| packing | LPT + fill-to-max-load. Exact branch-and-bound for small sets. | trivial at ≤ 1,616 items |

## Proposed experiments (Phase 2)
- **E-P4-4:** G3 symbol-reader refinement vs module-level G2 on the held-out corpus. Metric: Δseconds at Δmisses = 0.
- **E-P4-5:** map load CPU (JSON vs marshal vs pickle) inside the python:3.13-slim amd64 image on native x86. Metric: ms CPU per process start.
- **E-P4-6:** Graphify vs our G2 import edges. Every edge present in one graph and missing from the other must be explained. Metric: count of unexplained edges, target 0.
