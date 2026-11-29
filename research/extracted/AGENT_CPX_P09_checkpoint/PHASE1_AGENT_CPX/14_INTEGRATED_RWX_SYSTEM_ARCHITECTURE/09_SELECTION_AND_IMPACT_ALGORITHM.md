# 09 — Selection and Impact Algorithm
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Status: ARCHITECTURAL DECISION for the structure; HYPOTHESIS for safety and cost.** Nothing here has been run against hidden commits. Safety is to be shown by X-02/X-06/X-09 on a blind held-out corpus (13/15; D-27 adoption gate).

## 1. Principles
1. **Evidence only from the pinned commit.** Coverage, spans, names, imports and fixture traces are keyed by code location or test id. Nothing is keyed by patch content or edit kind. The official rule reads: "No answers worked out ahead of time and looked up by patch: no table from a patch, or from a kind of edit, to the tests it breaks. Maps built from the pinned commit (coverage, imports, fixtures) are allowed." (S-174, S-186) [VF]. The classification below (`RegionKind`) chooses *which map to query*. It never maps to tests directly.
2. **Never drop a test that has evidence.** Uncertainty can only enlarge the set (widen) or prove emptiness (T1). [AD, D-11, P07 06 §36]
3. **Module-level and class-level coverage lines are never used as test evidence.** These lines run once, at import, in whichever context imports the module. That is the collection phase (the empty context) or the first test that triggers a lazy import, for example `sqlglot/dialects/__init__.py:120–126`, which caches lazily loaded dialects in globals (S-185) [VF]. E-P8-1 counts 18,721 (file, line) hits that occur only in the empty context. Using such lines would attribute an import-time effect to one arbitrary test [AD D-58]. Only **function-body** lines are evidence, and import-time effects go through R2.
4. **Deterministic:** sorted iteration, no clock, no RNG (D-13).

## 2. Change classification (M3)
**File kind** (by path, at the pinned tree):

| Path pattern | FileKind |
| --- | --- |
| `sqlglot/**/*.py` | SRC_PY |
| `tests/**/test_*.py` | TEST_PY |
| `tests/**/*.py` (helpers, `__init__`) | TEST_SUPPORT_PY |
| `conftest.py` anywhere; `pyproject.toml`, `setup.cfg`, `pytest.ini`, `tox.ini` | RUNNER_CONFIG |
| `setup.py`, `sqlglotrs/**`, `Makefile` | BUILD_FILE |
| `tests/**` non-.py | FIXTURE |
| anything else (docs, *.md, CI, new top-level dirs) | OTHER |

**Region kind** (SRC_PY and TEST_PY). The pre-image and post-image are parsed from **bytes** with `ast.parse`. Each statement is a node in a span tree (module → class → def). Every removed line, which has old coordinates, and every added line, which has new coordinates, is located in the innermost node that contains it:

| Location of the changed line | RegionKind | Notes |
| --- | --- | --- |
| inside a `def` body (after the signature line) | FUNC_BODY | qualname of the innermost def |
| decorator, signature, default values, annotations of a `def` | DEF_TIME | runs at import/class creation; names_defined = {def name} |
| class body statement that is not a def | CLASS_STMT | names_defined = assignment targets |
| module statement that is not def/class/import | MODULE_STMT | names_defined = targets |
| `import` / `from … import` | IMPORT_STMT | |
| a def/class present only in the post-image / only in the pre-image | ADDED_DEF / REMOVED_DEF / ADDED_CLASS | compared by qualname |
| test function in TEST_PY | TEST_FUNC | via test spans (A9) |
| other lines in TEST_PY (imports, class attrs, `setUp`, helpers) | TEST_MODULE_LEVEL | |
| non-Python or whole-file events (add/delete/rename/binary/mode) | FILE_LEVEL | |

**Dynamic flags.** A changed region's AST is scanned for `exec`, `eval`, `globals()`, `setattr`/`getattr` with non-constant names, `importlib`, `sys.modules`, metaclass `__new__`, `__init_subclass__` and module `__getattr__`. Flags trigger widening (13).

## 3. The T1 no-op proof (R7)
`EMPTY` (`"workers": []`) is emitted **only** if all of the following hold [AD D-45, unchanged from P07]:
1. Every changed file is SRC_PY or TEST_PY, and **no other file changed**. E-P8-2 addendum: 2 of the 5 sample commits whose `.py` changes are AST-identical also edit a fixture `.sql` file and break a test. Without this condition T1 would emit a false `[]` (answers.json read for evaluation only) [VF].
2. Pre and post ASTs are equal (`ast.dump(..., include_attributes=False)`), parsed from bytes so that encoding cookies count.
3. Bytecode is equal under the target interpreter (Python 3.13 in the image): recursive comparison of `co_code`, `co_consts`, `co_names`, `co_varnames`, `co_flags`, `co_argcount`-family, `co_freevars`, `co_cellvars`, ignoring line tables.
4. No test opens the changed file as data (`source_readers`, A8). `tests/test_typing.py:56–60` reads `sqlglot/typing/*.py` source text (S-185) [VF].
5. No test is known to depend on line numbers of the file. This comes from the same open trace: `linecache`/`inspect.getsource` read the file through `open`.

The official track page says a change that only adds a comment "is not promised to be harmless" (S-174) [VF]. Conditions 4–5 are what make T1 defensible. They are **HY until X-06** passes (0 false `[]`).

## 4. Impact rules (M5), per region
Notation:
- `cov(span)` = tests that executed a function-body line of the span at baseline (A3/A4).
- `users(C)` = `class_users` of class C and its subclasses.
- `F(p)` = `file_users(p)`.

| Rule | Trigger | Direct (T2) | Transitive (T3) | Widen |
| --- | --- | --- | --- | --- |
| **R1** | FUNC_BODY(f) | `cov(f)`, whole function (a changed line may be newly reachable) | **R1b:** if f is `memoized` or `order_dependent` (A10), add `cov` of every reader span of `f.__name__` | — |
| **R2** | CLASS_STMT / MODULE_STMT / DEF_TIME with names N in container C of module m | — | BFS over the def-graph from {(m, C, n)} (10 §4) → names R. For each name: if a hub → `users(C)`; else ∪ `cov(reader)` over readers of R. If any reader is `import_time_only` → add `users(C)`, or `F(m)` if C is the module | BFS budget → L1 |
| **R3** | FIXTURE / OTHER file p (modified, added or deleted) | `fixture_users(p)` ∪ `dir_listers(parent dirs of p)` | — | if p is in a registry path → L3 |
| **R4** | TEST_FUNC t | t itself; tests of subclasses that inherit t | — | — |
| R4b | TEST_MODULE_LEVEL in test file T, class K | all tests of K + `test_subclass_users(T, K)`; if module scope → all tests of T + its static importers' tests | — | — |
| R4c | TEST_SUPPORT_PY h | tests of every test module that statically imports h (reverse import BFS within `tests/`) | — | `conftest.py` → RUNNER_CONFIG |
| **R5** | ADDED_DEF/REMOVED_DEF name n in class C | REMOVED: `cov(C.n)` | ADDED: ∪ `cov(B.n)` over MRO bases B of C that define n, ∪ `users(C)` (lookups that used to resolve elsewhere, including `getattr(self, f"{key}_sql")` dispatch, `generator.py:4421`, S-185); a module-level def → `readers_of(n)` | ADDED_CLASS whose base has a registering metaclass → L3 |
| **R6** | IMPORT_STMT in m; any change to `registry_paths` | — | m not in `eager_closure`: `F(m)` ∪ `F` of its static importers (1 hop) | m in `eager_closure` or a registry file → L3 |
| **R7** | T1 proof holds (§3) | EMPTY | | |
| **R8** | unsupported: BUILD_FILE, RUNNER_CONFIG, BINARY, MODE_ONLY on .py, apply failure, post syntax error, unknown path inside `sqlglot/`, a deleted or renamed SRC_PY, `__all__` changes | | | **L3 (RUN_ALL)** |

Additions to every **non-empty** selection:
- `unmapped_numbers()`: catalog tests with no map entry. There are 6 on the sample, totalling 0.494 s, and all are subprocess/`setup.py`-running tests [VF measured, D-60].
- `flaky ∩ selection`: no action. Flaky tests are not dropped and not added (a flaky failure is the scorer's verdict; UN-P7 / R-38).
- `zero_ms` fill and `slack` fill happen in M8 (11), not here.

New SRC_PY file (ADDED, not referenced by any other changed file): `dir_listers(dir)` only. The case of a new file that **is** imported by another changed file is covered by that file's IMPORT_STMT (R6). [HY: X-02 stratum "new module"]

## 5. From evidence to decision (M6 → M7)
```mermaid
flowchart TD
  A[ChangeAnalysis] --> B{T1 proof?}
  B -- yes --> E[EMPTY: workers = empty list]
  B -- no --> C{any L3 request or R8 issue?}
  C -- yes --> R[RUN_ALL]
  C -- no --> D[S = union of direct and transitive evidence + unmapped tests]
  D --> W{L1/L2 requests?}
  W -- yes --> X[S := S + file/package users of the affected paths]
  W -- no --> P
  X --> P[pack S]
  P --> G{"cost(S) >= cost(ALL)?"}
  G -- yes --> R
  G -- no --> O[SELECT S, with fill pool = next level minus S]
```

## 6. Worked shape on a sample commit (no answers used)
Sample commit `9u5k` changes only `sqlglot/generators/sqlite.py`, and E-P8-2 found that file AST-identical.
- Under the primary design it reaches T1 only if conditions 3–5 also hold.
- If they hold, the commit costs 0 ms of tests, 0 workers, and the CPU of one parse/compile pair.
- If `source_readers` lists that file, the commit falls to R1 over the changed lines' spans instead.

This is a walk-through of the decision path, not a benchmark claim.

## 7. What can make this unsafe (and the experiment that would show it)
| Hazard | Rule exposed | Detection experiment |
| --- | --- | --- |
| a reader through dynamic attribute names (not in `co_names`) | R2 | X-02 stratum "class table edits"; widen on `getattr_dyn` |
| memoized/cached function bodies attributed to one test | R1 | X-07 shuffled second coverage pass flags order-dependent spans |
| tests in subprocesses invisible to coverage | R1/R2 | X-12 blind-list measurement (coverage `patch = subprocess`, `concurrency = multiprocessing`, S-191) |
| fixture read by a path built at run time and not traced | R3 | audit-hook trace (open/listdir/scandir, S-184) + X-02 fixture stratum |
| T1 wrong for a comment/docstring edit | R7 | X-06 |
| line-number-sensitive tests | R7 | open-trace of linecache; X-06 |
