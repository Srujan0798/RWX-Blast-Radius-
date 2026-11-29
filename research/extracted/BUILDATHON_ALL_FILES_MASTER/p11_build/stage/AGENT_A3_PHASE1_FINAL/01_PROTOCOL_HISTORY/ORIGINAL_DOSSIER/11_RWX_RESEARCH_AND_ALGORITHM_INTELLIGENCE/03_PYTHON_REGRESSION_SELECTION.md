# 03 — PYTHON-SPECIFIC REGRESSION TEST SELECTION (RESEARCH AREA B, part 1)

P05 FILE 03 | AGENT A1 | 2026-11-21 | Companion to file 04 (NameRTS dedicated analysis). Sources: R012, R013, R016, R019–R023, R008.

## 1. Why Python defeats the classic techniques

### 1.1 The call-graph ceiling

Python regression-test-selection at function level traditionally assumes a usable call graph. The verified evidence says that assumption fails:

- **PyCG** (best-in-class static Python call grapher, ICSE 2021): macro-benchmark **precision ~99.2%, recall ~69.9%** averaged over 5 real-world packages; explicitly ignores `getattr`/`setattr` effects and attribute calls resolved through concrete built-in types. [FULL TEXT, arXiv 2103.00587]
- NameRTS §1 cites (Bouzenia et al. 2024): PyCG fails outright on 11/50 real projects (timeouts/memory/crashes) and finds only **49% of the call edges DynaPyt observes at runtime**. [FULL TEXT, quoted from R012]

A 69.9%-recall call graph is a **miss generator**, not a safety net: at 300 s per miss, under-selection by 30% of true edges is the most expensive failure mode available. Call-graph-based function-level RTS is therefore disqualified as the RWX safety mechanism (fine as a precision refinement on top of a safe superset).

### 1.2 Eager-import collapse defeats file-level analysis

NameRTS measured on its 10-project corpus: "on average a single test file imports **83.27%** of source files, and **80.92%** of source files are imported by every test file" (§4.2). Mechanism: importing any submodule of a package executes every parent `__init__.py` on the path (e.g., `import sympy.core.numbers` runs `sympy/__init__.py`, `sympy/core/__init__.py`), so the static import scope of nearly every test inflates to nearly the whole library. [FULL TEXT]

Consequences verified in the same paper's baselines: a regex-based file-level RTS (BabelRTS) reaches only 76.6% safety because it ignores implicit parent-package imports and importlib plugin loading; the authors' own safe file-level baseline (EkstaP) achieves 100% safety but only **7.42% test-file skipping** on these projects — the import collapse leaves file-level diff selection almost no room. [FULL TEXT]

RWX caution: these numbers come from sympy/matplotlib/sphinx-class projects. Pinned sqlglot has a flatter structure (~180 package modules; imports concentrated through `sqlglot/__init__` re-exports), so the collapse may be less severe — **must be measured on the pin, not assumed** (E-01, file 16). [kit facts + repo inspection [REPO]]

### 1.3 The verified CPython unsoundness list (what any static model must over-approximate)

All from official CPython documentation [DOCS: docs.python.org, Language Reference ch. 5 "The import system", §4.2 "Resolution of names"/§4.2.6 "Interaction with dynamic features", Data Model §3.3.2, Library dis]:

1. **Import-time execution**: first import searches, creates, and initializes the module object — module bodies are code that runs on import; a "file change" can act through import side effects without any call path.
2. **sys.modules cache** (§5.3.1): repeated imports do not re-execute; an imported module may replace itself in sys.modules — time-of-import semantics matter.
3. **Dynamic imports**: the import statement is a call to `__import__()`; `importlib.import_module()` invokes the same machinery; string-computed module names are invisible to AST import graphs.
4. **Runtime name resolution**: "name resolution of free variables occurs at runtime, not at compile time" (§4.2.6); locals are determined by scanning the block, but free/global names bind at run time.
5. **Module `__getattr__`** (Data Model §3.3.2.1): failed attribute lookup on a module falls back to a module-level `__getattr__` — attribute references can dispatch to arbitrary code.
6. **Module dictionaries are mutable** (§3.2.9.2/3): any name can be rebound at run time — the monkey-patching substrate.
7. **`LOAD_ATTR`/`LOAD_GLOBAL`** (dis): attribute access compiles to instructions whose name operands live in `co_names` — bytecode exposes the identifier set without needing type resolution (NameRTS exploits exactly this).

RWX consequence: every "unsafe" class above must map to a **conservative default** (expand, never prune) in our dependency model, and each must have a measured incidence on pinned sqlglot.

### 1.4 The test-side specifics (pytest)

- Fixtures inject dependencies the test body never names: NameRTS handles this by injecting fixture names into test `usedNames` and seeding propagation from `conftest.py`. [FULL TEXT]
- Parametrized/derived test ids multiply per-file entries; the scoring contract's test numbers come from `/data/tests.json`, which we read directly. [kit SCORING]
- Test isolation matters for dependency collection semantics: NameRTS used a modified pytest-xdist ("--dist=isolation", one process per test file) precisely because shared-process runs pollute per-test capture. [FULL TEXT + REPO]

## 2. Why file-level analysis selects too many tests

The chain: test file imports package root (eager parents) → import scope ≈ whole library → any changed source file is "in scope" of nearly every test → file-level import diff selects almost everything. Verified numbers: EkstaP 7.42% skipping on the NameRTS corpus; BabelRTS 28.36% but unsafe. [FULL TEXT]

File-level COVERAGE (not imports) does not collapse the same way — a test that never executes `sqlglot/dialects/postgres.py` has no coverage of it even though it imports the root. Coverage identity is the fix for over-selection that pure static file graphs cannot provide (file 08). The two signals are complementary, not redundant.

## 3. Why incomplete call graphs miss tests

Under-selection happens through unmodeled edges: callbacks (functions stored and invoked later), dynamic dispatch (method resolution through inheritance or duck typing), reflection (`getattr` with computed names), monkey-patching (rebinding at runtime), and dynamic imports. PyCG's limitations list and CPython docs (§1.3) enumerate the same causes from two directions. [P + DOCS]

NameRTS's answer is the structural insight P05 adopts: **do not try to resolve names — over-approximate them.** Any reference to name `n` may reach ANY code element defined under `n`; match by string equality; let reachability plus conservative pruning (only where evidence justifies) cut the superset down. No type inference anywhere. [FULL TEXT]

## 4. The Python tool landscape (production)

| Tool | Mechanism | Granularity | Safety posture | RWX verdict |
| --- | --- | --- | --- | --- |
| pytest-testmon v2.3.1 [DOCS+METADATA] | coverage.py per-test coverage → per-block checksums (line ranges with holes) → select tests whose blocks changed | block (file/function-ish) | Empirical; "no heuristics involved" claim relies on coverage completeness; no published safety eval [DOCS] | Concept donor (Ekstazi-for-pytest); artifact design differs (we get patch paths at runtime; checksumming everything each run is unnecessary); repo github.com/tarpas/pytest-testmon (MIT) |
| pytest-picked v0.5.1 [REPO+METADATA] | git status/branch diff → run test files whose NAMES changed | file (name only) | Unsafe by design; ARCHIVED | Rejected |
| pytest --lf [DOCS] | reruns `.pytest_cache/v/cache/lastfailed` | failure-history | Banned pattern in RWX (historical failure→test lookup) | Rejected; documented for exclusion |
| pytest-rts [FULL TEXT: NameRTS §4 setup] | coverage-based RTS | test-function | Excluded from NameRTS comparison for granularity mismatch | Unknown; not evaluated |
| EkstaP / NameRTS (research) | file-level deps / name-graph propagation | file / name-graph | EkstaP safe+imprecise; NameRTS 99.6% empirical | Primary donors (file 04) |

## 5. Area-B conclusion list

1. Python RTS must be name-over-approximate, not type-resolved. [R012 FULL TEXT]
2. Pure static file-level selection is either unsafe (regex/BabelRTS) or nearly useless (EkstaP 7.42%) on collapsed import graphs; coverage identity breaks the collapse. [R012, R013]
3. Pure static call graphs ceiling at ~70% recall — never a safety net. [R016]
4. The seven CPython unsoundness classes are the checklist for our conservative-expansion rules. [R023 DOCS]
5. Fixture/parametrize handling must be explicit in any pytest-targeted extraction. [R012]
6. Transferability caveat: all quantitative claims are from other projects; the pin's own numbers come first in Phase 2 (E-01/E-02).
