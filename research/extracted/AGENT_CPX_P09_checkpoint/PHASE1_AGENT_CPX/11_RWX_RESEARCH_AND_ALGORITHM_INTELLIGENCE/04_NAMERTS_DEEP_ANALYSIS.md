# 04 — NameRTS Deep Analysis (P05 v1.0)

**Record (VERIFIED from arXiv page, PDF and repo, 2026-11-21 ~11:05Z):**
- Title: "Name-Based Dependency Propagation for Regression Test Selection in Python".
- Authors: You Wang (Zhejiang University), Michael Pradel (CISPA), Zhongxin Liu (Zhejiang University).
- arXiv:2605.25356v1, submitted 2026-05-25, comment "Accepted at ISSTA 2026". Final proceedings DOI not yet seen (U-P5-02).
- PDF: https://www.software-lab.org/publications/issta2026_NameRTS.pdf
- Repo: https://github.com/ZJU-CTAG/NameRTS @ f1acdae (2026-05-20), Apache-2.0.
- Replication package: same repo (`dataset/`, `ground truth/`, `results/rq1–rq4`).
- Reproducibility status: RQ1 aggregates **reproduced from the released result files** (E-P5-6). The tool itself was **not executed** by me.

**All figures in this file marked PAPER-REPORTED are results on the paper's 10 Python projects / 500 commits. They are not RWX results.**

## 1. Model (VERIFIED, paper §3)
- **Code elements** \(e = \langle name, type, checksum, usedNames, file, defClass?\rangle\), with type ∈ {Module, Class, Function, SharedVariable}.
  - `usedNames` come from bytecode instructions with name operands (`co_names`); locals in `co_varnames` are excluded.
  - Comments do not reach bytecode, so they do not affect the checksum.
- **Bipartite graph** \(G = (E \cup N, D \cup U)\):
  - Def edges \(n \to e\) when e defines n.
  - Use edges \(e \to n\) when \(n \in usedNames(e)\).
- **Modified set** \(M\) = elements whose normalised-bytecode checksum changed, or that are absent from the previous run.
- **Visibility** \(Visible[t]\): the modules reachable from test file t through the import graph, including parent `__init__.py` files.
- **Accessed names** \(AN[t]\): names observed at run time through instrumentation (monkey-patched `getattr` and introspection, intercepted `importlib.import_module`). Operator dunders and import-time accesses go under the shared key "*".
- **Selection** (Algorithm 1): a fixed point over reachable names from the test file's elements and \(AN[t] \cup AN[*]\), restricted to \(Visible[t]\). Class-member gating means members of a class are reachable only once the class is reachable, and the class's attribute names are then refilled.
  - t is selected iff \(Reach(t) \cap M \ne \varnothing\).

## 2. Pruning (Algorithm 2), with its safety argument
1. **Critical functions (CF).**
   - In the initialisation run, the aggregated expansion of each name over all its candidate elements is computed. The top-N names (N = 500 by default, RQ4) are "critical".
   - Probes at the entries of critical functions record the first invocation per test file (or under "*" if it happens at import).
   - At selection time, a critical function element is **pruned unless it was invoked** for that test. Two exceptions are never pruned: new functions, and functions whose overriding implementations were removed.
   - Safety argument (VERIFIED, §5 Threats): "before propagation reaches a modified code element, the executed code remains unchanged, and previously observed invocations remain valid."
   - INFERENCE: this is the B02 modification-traversing argument applied per test file. It relies on the same "controlled regression testing" assumptions, plus per-file process isolation.
2. **Context-aware name→element matching (NEM).**
   - non-attr names resolve to the same-module definition or the explicit import target.
   - sure-attr (`self.`/`cls.`) names resolve within the class hierarchy.
   - amb-attr names keep all candidates.
3. **Decorators.** A functional decorator becomes a used name. A registry decorator (keyword heuristic; `REGISTRY_DECORATOR_KEYWORDS` is empty by default in `config.py`) puts the class into AN[*]. If a registry decorator itself changes, all tests are selected.
4. **Fixtures.** Injected pytest fixture names are added to usedNames. Ancestor `conftest.py` files are visible.

## 3. Evaluation (PAPER-REPORTED unless marked)
| Metric | NameRTS | EkstaP (safe file-level dynamic) | BabelRTS (static) | Ground truth |
| --- | --- | --- | --- | --- |
| TestR (test-file reduction) | 69.90% | 7.42% | 28.36% | 80.69% |
| TimeR | 45.59% | 3.10% | 21.95% | — |
| SafeR (commits with no missed affected test file) | 99.6% | — | 76.6% | — |
| Re-aggregated by me from released JSON (E-P5-6) | **69.91%, 498/500 safe** | **7.42%, 500/500** | **28.36%, 383/500** | — |

- Overhead (RQ2): 10.04% of RunAll in total (run time 4.45%, selection 3.22%, initialisation 2.38%).
- Ablation (RQ3): without CF, TestR is −30.67% (relative); without NEM, −2.24%; without both, −36.46% TestR and −46.75% TimeR.
- The 2 unsafe commits: (a) pylint, through a shared `astroid.MANAGER` cache with isolation disabled; (b) sphinx/docutils callback dispatch (`dispatch_visit`).
- Ground truth: instrumentation of modified functions plus a language server for variables, with manual inspection of import-only invocations.
- **Important:** "safe" here means "selects every test file that *executes* a modified element" (an affected-test ground truth). It does not mean "every failing test". In RWX only failing tests count (file 02 §6).

## 4. Mathematics and complexity (INFERENCE from Algorithm 1)
- Algorithm 1 is graph reachability. Each name and element enters the worklist at most once per test file, so the cost per test file is \(O(|E| + |N| + |D| + |U|)\).
- Over all test files that is \(O(|T_f|\cdot(|E|+|D|+|U|))\), embarrassingly parallel.
- MEASURED on sqlglot (E-P5-3, no pruning, no NEM): 9,184 elements, 6,559 defined names, 73,022 use edges, 10,770 def edges. Build 2.66 s; propagation for all 60 test files 0.21–0.22 s in total; graph 1.87 MB JSON.
- **Cascade, measured:**
  - Unpruned propagation reaches a median **53.9%** of source elements per test file under static visibility, and **67.4%** with all modules visible.
  - Starting from a single test function instead of the whole file (E-P5-3b, 1,621 test functions) gives **the same 68.13% median**, a ratio of 1.00.
  - Granularity alone does not help: one call to a central helper (for example `validate_identity` → `parse_one` → parser core) saturates the reachable set.
  - This confirms on sqlglot the paper's motivation that CF pruning is the dominant mechanism (RQ3: −30.67% without CF).

## 5. License and reuse (VERIFIED; detail in 13)
- The repo is Apache-2.0, but the LICENSE copyright line is the unfilled template "Copyright [yyyy] [name of copyright owner]", and there is no NOTICE file.
- `src/pytest-xdist-isolation` is vendored MIT ("Copyright (c) 2010 Holger Krekel and contributors").
- Runtime dependencies include tree-sitter, xxhash, networkx, pandas, numpy, jedi-language-server, gitpython and pydantic. They violate our stdlib-only product decision (D-19) and could not run offline at 2 cores without a large image.
- Decision: **understand and re-implement the idea independently** in stdlib `ast`/`dis`/`hashlib`, with no copied code, and cite NameRTS in our README (D-26). Apache-2.0 code could legally be combined with an MIT release only with Apache's notice and attribution terms kept. That conflicts with a plain "MIT release" and is unnecessary.

## 6. Transfer to RWX: gaps and adaptations
| NameRTS property | RWX reality | Adaptation (HYPOTHESIS → file 15) |
| --- | --- | --- |
| Test-file granularity | RWX selects test IDs (`tests.json` numbers) and pays per second | Propagate per test function: start from the test function, its class body/setUp, and the module body. E-P5-3b shows this needs pruning to help. |
| CF probes need run-time invocation data from a previous run | We may ship a **baseline** coverage map (A1, allowed); there is no per-commit history | Use the baseline per-test function coverage as the "invocation evidence". It is the same safety argument: the execution before the first modified element is unchanged. |
| AN[t] via monkey-patching while tests run | Running tests at selection time costs CPU 1:1 | Record AN[t] at build time under coverage (B-a) or ship it as a map. It is keyed by code location, so it falls under A1/A4. |
| Registry-decorator keywords (empty default) | sqlglot registers dialects by metaclass `_Dialect` and `MODULE_BY_ATTRIBUTE` lazy loading | Model the dialect registry explicitly: dialect name string → module (A4). Without this, static visibility misses modules for 38/60 test files (E-P5-2b). |
| "*" shared key for import-time accesses | 28.7% of covered lines are attributed to no test (E-P5-4) | Treat module/class-body elements (tables like `TRANSFORMS`, `FUNCTIONS`) as SharedVariables, keyed by *name*. A test depends on the table entry it reads, not on the whole module. |
| Safety measured as "affected" | RWX safety = "failing ⊆ selected" | The affected-set is a superset, so it stays safe. RWX may allow extra pruning of affected-but-passing tests, but only through prediction, which brings the 300 s risk (file 09). |
| Python 3.12/3.13 bytecode | target python:3.13-slim, amd64 | Compute checksums inside the target image at build time, never on the Mac (3.14 adds `__annotate__`). |

NameRTS is **not** assumed to be our final algorithm (P05 rule). It is the strongest Python-specific evidence, and its core ideas are evaluated alongside coverage- and import-based alternatives in file 16.
