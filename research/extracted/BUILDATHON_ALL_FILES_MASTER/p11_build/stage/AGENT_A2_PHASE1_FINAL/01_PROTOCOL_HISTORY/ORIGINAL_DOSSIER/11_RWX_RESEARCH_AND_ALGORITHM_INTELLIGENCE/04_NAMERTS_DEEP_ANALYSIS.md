# 04 — NAMERTS DEEP ANALYSIS (RESEARCH AREA B, part 2 — DEDICATED TECHNICAL INVESTIGATION)

P05 FILE 04 | AGENT A1 | 2026-11-21 | Investigation R2. Evidence: paper read IN FULL via arXiv HTML (339 KB, v1); repository read file-by-file via raw.githubusercontent.com. All numbers below are paper-reported results on the paper's own corpus — NOT RWX results.

## 0. Bibliographic record (verified)

| Field | Value |
| --- | --- |
| Title | Names Are All You Need: Effective and Safe Regression Test Selection for Python |
| Authors | You Wang (Zhejiang University), Michael Pradel (CISPA Helmholtz Center), Zhongxin Liu (ZJU, corresponding) |
| arXiv | **2605.25356v1 — protocol pointer VERIFIED CORRECT** (v1 submitted 2026-05-25; only version; "Accepted at ISSTA 2026" per arXiv Comments; no DOI on record) |
| Access | https://arxiv.org/abs/2605.25356 ; full text https://arxiv.org/html/2605.25356v1 ; ar5iv mirror also live |
| Code + data | https://github.com/ZJU-CTAG/NameRTS (branch `main`; last push 2026-05-20; org also hosts NameRTS-SWEB, SWE-bench-RTS-dev — contents not inspected) |
| License | LICENSE file = Apache-2.0 boilerplate, 11,357 bytes, **copyright line UNFILLED** ("Copyright [yyyy] [name of copyright owner]") — no licensor named anywhere in the repo [REPO] |
| Funding | NSFC 92582107; FRFCU 226-2025-00067; DFG 492507603/516334526/526259073 |

Corrections to the protocol's framing (V4, logged in DECISIONS D-027): the arXiv ID is valid (2605 = May 2026); the repo file list in the protocol is accurate but incomplete (adds `runall.py`, `utils.py`, `instance_logger.py`, `pytest-xdist-isolation/`); "45.59% end-to-end time reduction" and "69.90% test-file skipping" are 10-project averages, and the paper's precision is only 66.65% (substantial per-commit over-selection).

## 1. The 18-point investigation (protocol §4 list)

1. **Code-element extraction.** Source parsed with tree-sitter (`tree_sitter_python 0.23.6`); external names extracted from BYTECODE (below); every element record is `e = ⟨name, type, checksum, usedNames, file, optional(defClass)⟩`. [FULL TEXT §3.1 + REPO `src/parser.py`, `src/bytecode.py`]
2. **Module nodes.** Code-element type `Module`; a test file's propagation starts from its module's own external names (import-time effects of the module body). [FULL TEXT §3.1]
3. **Class nodes.** Type `Class` with `defClass` link for members; class reachability gates member elements during propagation (Algorithm 1 line 14: element selected only if `e.class = null ∨ e.class ∈ reachable_names`). [FULL TEXT]
4. **Function nodes.** Type `Function`; decorated functions additionally classified (functional decorators = used names; registry decorators handled specially — item 14). [FULL TEXT §3.6]
5. **Shared-variable nodes.** Type `SharedVariable` = global variables + class static variables, "initialized at import time and serve as shared state" — the paper's mechanism for import-time global state. [FULL TEXT §3.1]
6. **Name nodes.** `N` = "all name fields of code elements" — UNQUALIFIED identifiers matched by string equality, never resolved. The bipartite graph is over ⟨elements⟩ and ⟨names⟩. [FULL TEXT §3.1]
7. **Definition edges.** `Def = {(n,e) | e.name = n}` — from a name to every element defined under it. [FULL TEXT]
8. **Usage edges.** `Use = {(e,n) | n ∈ e.usedNames}` — from an element to the external names it references. Locals excluded via bytecode (item 15). [FULL TEXT]
9. **Test-accessed names (`AN[t]`).** Per test file: names the test accessed at runtime in prior executions — including reflection-captured names and operator-overloading dunder calls, both stored under the shared key `"*"`; import-time accesses also under `"*"`. This is RUNTIME data (prior executions). [FULL TEXT §3.1, §3.4]
10. **Import graph.** `IG: s ↦ {s' imported by s}` built statically with REAL module resolution (search roots for src-layouts, relative-import resolution, aliased/wildcard imports) and, critically, **parent-package `__init__.py` files recorded as imported when a submodule is imported** (`_emit_parent_packages`). `Visible[t]` = transitive closure of IG from test file t. [FULL TEXT + REPO `src/import_collector.py`]
11. **Dependency propagation.** Selection = work-stack DFS over names: candidates of name n = Def(n) ∩ Visible[t]; new reachable classes re-seed the stack with their attribute names (the two-phase trick handling attribute references to not-yet-reachable classes). Test selected iff any reachable element ∈ modified set M. [FULL TEXT §3.2–3.4, Algorithm 1]
12. **Reachability.** Over the bipartite graph constrained by Visible[t] — this is what converts a global name collision (two classes named `Parser`) into a per-test-scoped decision. [FULL TEXT]
13. **Critical-function pruning.** "Critical" names = top `NUM_DYNAMIC_MONITOR = 500` names by aggregated outgoing expansion (the names whose candidate elements introduce the most new names). Lightweight probes (source-rewritten flag lines) record first invocation per test; if a critical element was not invoked by test t, propagation through it is pruned. Never pruned: newly added functions; methods whose overriding implementations were removed. Ablation: removing critical pruning drops TestR 69.90% → 48.46%. [FULL TEXT §3.5 + REPO config/namebdp]
14. **Context-aware pruning (Name-Element Matching, NEM).** Bytecode access patterns classify each used name: `non-attr` (no LOAD_ATTR → resolve via defining file, else explicit import target, else keep all), `sure-attr` (preceding operand is `self`/`cls` → keep only elements whose class is in the defining class's hierarchy), `amb-attr` (anything else → keep all, safe). Ablation: w/o CF&NEM TestR = 44.42% (still beats both baselines). [FULL TEXT §3.5 + REPO `src/bytecode.py`]
15. **Bytecode analysis.** Compile to .pyc; select instructions whose source lines fall inside each element; read identifier operands from opcodes flagged by `opcode.hasname` (`co_names`). Why AST alone fails: locals live in `co_varnames` and are "naturally excluded" from `co_names` — bytecode gives the free local/external disambiguation that scope-tracing would otherwise require. `LOAD_ATTR` preceded by root-package name → `"?"`-prefixed package alias. Bytecode instructions are also the checksum basis (item 16). [FULL TEXT §3.2 + REPO `src/bytecode.py` 35.7 KB]
16. **Incremental metadata.** Checksum = xxhash `xxh3_64` over a canonical serialization of the element's disassembled instructions (EXTENDED_ARG excluded; nested code objects flattened; comments naturally absent). Two-tier: cheap .py text checksums find changed files → recompute pyc checksums only for those. Caches: `py_checksums_cache.json`, `nbdp_cache.json`, `critical_names.json`; per-commit caches tarballed. [FULL TEXT + REPO `src/checksum.py`]
17. **Safety and effectiveness.** Safety metric `SafeR` = fraction of ground-truth-affected test files selected (ground truth: instrument modified functions, run every test file, record invocation). Result: **99.6% — 2 of 500 commits unsafe**: pylint `7d6f3f2` (2 test files missed; `astroid.MANAGER` shared cache short-circuits → `AggregationsHandler.handle` wrongly pruned) and sphinx `c76c2ad` (docutils hard-codes a `dispatch_visit` callback inside sphinx; library code outside analysis). Explicitly unmodeled: `eval`/`exec`, external-library callbacks. Effectiveness: **TestR 69.90%** test-file skipping (86.63% of the ground-truth ceiling 80.69%; precision 66.65%), **TimeR 45.59%** end-to-end time reduction. Baselines: EkstaP 7.42% skipping / 3.10% time / 100% safe; BabelRTS 28.36% / 21.95% / 76.6% safe. Overhead (RQ2): total 10.04% of full-suite run time = 4.45% runtime probes + 3.22% selection + 2.38% initialization; cumulative relative testing time falls below 1.0 within 5 commits on average. [FULL TEXT §4, Tables 1–3]
18. **Experimental limitations.** 10 projects × 50 consecutive commits; 7 of 10 drawn from SWE-bench's project set (dataset bias); implementation "may not support less common language features"; `eval`/`exec` unmodeled; per-project config carries hardcoded assumptions (registry-decorator keywords per repo; test-command special cases; `ISOLATION_MULTIPROC_N`; INSTRUMENTATION_BLACKLIST for pvlib `spa.py` and @jit). Projects: sympy, scikit-learn, matplotlib, dask, xarray, sphinx, pylint, seaborn, pvlib, loguru (12k–426k LoC). **sqlglot is NOT among them.** [FULL TEXT §4–5 + REPO config.py]

## 2. The actual structure of the bipartite graph (concise restatement)

Two disjoint node sets; edges only between sets; no test nodes:
- Elements E: Module, Class, Function, SharedVariable (each with name, checksum, usedNames, file, optional defining class).
- Names N: unqualified identifiers (def names + used names + fixture-injected names + `"*"` runtime-access bucket).
- Def edges n→e (name defines/labels elements); Use edges e→n (element references names).
- Per test t: seeds = {usedNames of elements defined in t} ∪ {usedNames of visible Module elements} ∪ AN[t]; reachability alternates Use (element→name) and Def (name→element, filtered by Visible[t] + class gate); pruning shrinks Def and Use locally where evidence permits.
- Modified set M: elements whose bytecode checksum changed or are new. Select t iff Reach(t) ∩ M ≠ ∅.

Over-approximation is by construction: string-name matching with no type resolution can only add edges, never lose them, except where pruning (items 13–14) cuts with evidence — and NEM's `amb-attr` default keeps all candidates.

## 3. Repository architecture (per-file, verified by direct fetch)

| File | Verified contents and role |
| --- | --- |
| `src/parser.py` (21.8 KB) | `TreeSitterClient` singleton over tree-sitter-python; capture queries for classes/functions/decorated defs/imports/comments; `get_dynamic_import_statements`; `get_injected_fixtures` (pytest fixtures); outer-class detection; function fullname resolution. No stdlib `ast`. |
| `src/bytecode.py` (35.7 KB) | Core extraction: `load_code_from_pyc` (marshal); `parse_code_obj` recursive walk mapping instructions↔lines (merges tree-sitter structure: def lines, decorator ranges, superclasses from LOAD_BUILD_CLASS blocks); `get_used_names_instr` → hasname-opcode filter + tri-classification (non-attr / self-attr / amb / `?`-package aliases); `instr2checksum` = xxh3_64 of canonicalized instruction tuples; `CodeObject`/`ModuleObject`/`FunctionObject`/`ClassObject`/`VariableObject`; `has_registry_decorator`. |
| `src/checksum.py` (5.6 KB) | `extract_instructions` (recursive, LOAD_CONST → nested code objects), `pyc_checksum`, `get_changed_files` (two-tier: .py text xxh3_64 → recompute pyc checksums only for changed files); cache `py_checksums_cache.json`. |
| `src/import_collector.py` (17 KB) | Static import graph with real module resolution: search-root markers ("src","source","lib","python","py"), relative imports, `_emit_parent_packages` (implicit `__init__.py` edges), aliased/wildcard imports, entry points. |
| `src/namebdp.py` (49.5 KB) | `NameBDP` — the method: `algorithm()` per-test-file propagation (name types 0/1/2; context dicts; early exit when reachable ∩ modified; memoization; fixture seeds from conftest; registered-class and operator-overloading seeding; getattr/member names from runtime capture); `get_tests_to_run` (load caches → parse only changed pycs → checksum diff → propagate → select); on `init`, top-500 critical names → `critical_names.json`; `instrument_monitored_functions` (source-rewrites probes; file backups; INSTRUMENTATION_BLACKLIST). FALLBACK: any new decorator checksum → fall back to EkstaziP file-level selection. |
| `src/framework.py` (30 KB) + checksum per protocol list | `EkstaziP` — file-level RTS baseline + dependency-capture harness; injects a root `conftest.py` plugin monkey-patching `__import__` / `importlib.import_module` / `getattr` / `getmembers` plus pytest hooks, dumping per-test-file JSON (file deps a/b/l, dynamic imports, getattr names, member names, critical-invocation flags, decorator hashes) into `coverage/`; runs tests via conda env + xargs + pytest with modified xdist. |
| `src/instrumentor/` | pip package `nbdp_instrumentor` v0.1 — mostly a SKELETON: module-global flag store + `get_all_visited()`; many commented-out sys.settrace-style visitors; final design is source rewriting + flag globals, not tracing. No LICENSE inside (404). |
| `src/pytest-xdist-isolation/` | Modified pytest-xdist fork; nested LICENSE = MIT, "Copyright (c) 2010 Holger Krekel and contributors" (upstream header unchanged); adds `--dist=isolation` (one worker process per test file). |
| `src/config.py` | `NUM_DYNAMIC_MONITOR=500`; `PRUNE_CRITICAL_FUNCTIONS`/`PRUNE_NAME_RESOLUTION=True`; `SELECT_USE_PARALLEL=False`; operator-overloading dunder tables (10 categories) under `"*"`; hardcoded per-project assumptions (prefect/pandas leftovers; registry keywords sympy={register}, matplotlib={export}, dask={register}); `CACHE_PATH="/cache/"`. |
| `src/evaluate.py` (11.9 KB) | CLI (`--approach {namerts,ekstap}`); ablation driver (`prune_cf`, `prune_nem`); per-commit `git reset --hard`; cache tarballs; installs instrumentor + isolated xdist into the conda env. |
| `src/runall.py`, `src/utils.py`, `src/instance_logger.py` | Pre-selected-test runner (RQ2 timing); test discovery/compileall/pyc↔py helpers; logger singleton. |
| `dataset/`, `ground_truth/`, `results/` | 10 × `commit_pairs_*.json`; ground-truth packaging; rq1–rq4 result data (rq3 = ablations, rq4 = parameters). |

**Runtime requirements of the published method (decisive for RWX):** compiled .pyc for the whole project; injected root conftest.py monkey-patching import/getattr/getmembers on every test run; source-rewriting probes on up to 500 critical functions; modified pytest-xdist; per-project conda env. This is NOT trace-free.

## 4. License / IP audit

- LICENSE = Apache-2.0 text with **unfilled copyright line**; no NOTICE file; implied owners = ZJU-CTAG org / paper authors. Nested license: pytest-xdist-isolation = MIT (upstream). Instrumentor subpackage: no license file.
- Apache-2.0 obligations if code were copied: retain license, state changes, carry attribution; patent grant included. The Buildathon's MIT-release requirement makes clean MIT relicensing of Apache-derived code legally awkward (Apache-2.0 §4 compliance would survive inside an MIT project but the unfilled copyright line makes attribution indefinite).
- **Decision (recorded D-028): re-implement the algorithm ideas from the paper; do not copy repository code.** The paper itself describes the full method; the only repo-unique mechanical details we might otherwise have copied (probe rewriting, conftest injection) are exactly the parts RWX cannot use anyway.

## 5. RWX-specific applicability questions (protocol §4 list, answered)

1. **Does pinned sqlglot exhibit the targeted Python characteristics?** Yes — verified by repo inspection of sqlglot main (pin may differ slightly): ~180 package modules incl. 34–35 dialects; `getattr`-built dispatch tables (`generator.py:87`, `optimizer/simplify.py:2030`) = amb-attr (never prunable); `importlib.import_module` lazy loading (`optimizer/__init__.py:51-61`) = dynamic imports; no pylint-style eval/exec plugin loading observed. Eager-import inflation applies (pure-Python library). [REPO]
2. **Can name dependencies be extracted at build time?** The GRAPH, yes — static core (tree-sitter structure + bytecode names + import graph + checksum diffing + propagation + NEM) is fully build-time. The METHOD AS PUBLISHED, no — critical pruning needs prior-run invocation evidence, and AN[t] needs runtime monkey-patched capture. A build-time synthesis of prior runs (one probed suite execution during the free build) is a legal and feasible candidate (build: 4 CPU / 8 GB / 10 min; suite ≈103 s recorded) — E-03. [FULL TEXT + kit]
3. **Metadata requirements vs competition?** Caches are JSON name-dicts; artifact scale for a ~180-file project is KB–MB — the 20 MB submission-repo limit is not binding. [kit + REPO]
4. **Runtime traces required?** By the full method, yes; by our adaptation, no — replaced by conservative expansion (amb-attr keeps all; dynamic imports add both static parents and runtime-unbound fallback). The pylint/sphinx safety failures both stem from evidence-pruning cutting through shared state / external callbacks — our variant, which prunes strictly less, degrades toward over-selection, i.e., toward safety. [FULL TEXT]
5. **Pruning rules vs our permitted information?** NEM survives (pure build-time). Critical-function pruning survives only via build-time synthesized runs. AN[t]-style runtime name capture does NOT survive at runtime; its safety role must be replaced by treating getattr/getmembers/importlib sites as always-reachable seeds. [FULL TEXT + kit rules]
6. **20 MB constraint?** Non-binding (item 3). [kit]
7. **Expected preprocessing cost?** Parsing ~180 pycs + name extraction + propagation tables: seconds-scale; the expensive build-time item is only the optional probed baseline run (one full-suite execution ≈ minutes on 4 build CPUs) — fits the 10-minute build with margin, to be verified in Phase 2. [kit + REPO]
8. **Can a lightweight approximation provide similar structural benefits?** The paper's own ablation answers: pure name propagation WITHOUT critical pruning and WITHOUT NEM still achieves 44.42% skipping / 24.27% time reduction — better than both published baselines. Our rational cut: keep bytecode names + checksums (cheap, high-value), skip runtime probes (expensive, contract-breaking), keep NEM-style conservatism, land in the 44–48% band on comparable projects — subject to measurement on the pin. [FULL TEXT Table rq3]

## 6. Failure-mode ledger for our adaptation

| Paper's own failures | Our adaptation's exposure | Mitigation hypothesis |
| --- | --- | --- |
| pylint: shared-cache short-circuit pruned a live handler | Any pruned element reachable via shared mutable state | Disable evidence-pruning on shared-variable paths; SharedVariable nodes always propagate [H-02] |
| sphinx: external-library callback unmodeled | sqlglot's dispatch tables / visitor callbacks | Treat getattr-built registries as seed-generators; registry-construction modules always propagate |
| eval/exec unmodeled | sqlglot appears free of eval/exec in dispatch paths [REPO] | Grep-audit the pin at build; if present, force full-suite fallback for touching files |
| File-level SafeR vs per-test penalty | One missed test-function inside a selected file is fine; a missed FILE loses all its tests | Add function-level reachability within selected files for order/assignment only; safety stays file-plus-name level [H-02] |

## 7. Open questions carried to file 17

UQ-05: does the pinned sqlglot commit match kit counts (1620 tests/58 files) vs main (1666/66) — extraction must run on the pin. UQ-06: feasibility of the build-time probed run inside 10 min on 4 CPUs. UQ-07: whether the authors' SWE-bench-RTS artifacts include sqlglot-adjacent data (one follow-up fetch). UQ-08: registry-decorator keywords must be derived for sqlglot at build time (no per-project hardcoding allowed in our product).
