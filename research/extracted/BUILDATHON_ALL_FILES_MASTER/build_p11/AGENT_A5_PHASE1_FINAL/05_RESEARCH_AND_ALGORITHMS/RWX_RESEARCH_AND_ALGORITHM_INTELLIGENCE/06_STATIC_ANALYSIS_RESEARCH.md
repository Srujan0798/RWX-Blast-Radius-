# 06 — STATIC PROGRAM ANALYSIS RESEARCH (RESEARCH AREA D)

P05 FILE 06 | AGENT A1 | 2026-11-21 | Sources: R016–R018, R023, plus granularity evidence from R006/R008/R010/R012.

## 1. Analysis granularity taxonomy — required information, blind spots, complexity

| Method | Required info | Missing information | False-positive sources | False-negative sources | Complexity | Suitable when |
| --- | --- | --- | --- | --- | --- | --- |
| File-level dependency (coverage/hash) | per-test executed-file sets + hashes | intra-file detail; never-run tests | eager-import inflation (mitigated by coverage vs imports); shared modules | unobserved dynamic behavior; new tests | O(tests × files) storage; O(changed) lookup | Library-scale projects with stable import structure [R006 FULL TEXT] |
| Symbol-level (name graph) | bytecode co_names + def sites | call semantics; local/attr split without bytecode | same-name collisions across modules (constrained by Visible[t]) | evidence-pruned shared state [pylint case] | O(elements + names) graph; DFS per patch | When name collisions are the exception, not the rule [R012 FULL TEXT] |
| Function-level call graph | precise call edges | Python defeats precise CG (69.9% recall ceiling [R016]) | imputed edges | missed dynamic edges (callbacks/getattr) | O(sites × callee-sets) | Only as refinement over a safe superset [R016] |
| Bytecode-based | .pyc + opcode tables | source-level intent | canonicalization choices | interpreter-version drift (opcode table changes) | O(instructions) | When local/external disambiguation and checksums are needed [R012, R023-dis] |
| AST-based | parse tree | runtime binding (locals vs globals unresolved) | aliasing/wildcard imports | dynamic constructs | O(nodes) | Structure extraction; never binding decisions [R023] |
| Hybrid static+coverage | both | — | union inflation | — | sum of both | Default for RWX [R006/R008/R010/R012 convergence] |

## 2. Tool evidence

### 2.1 PyCG (ICSE 2021) — the static call-graph ceiling

Salis, Sotiropoulos, Louridas, Spinellis, Mitropoulos, "PyCG: Practical Call Graph Generation in Python", ICSE 2021, pp. 1646–1657, DOI 10.1109/ICSE43902.2021.00146; arXiv 2103.00587 [FULL TEXT arXiv PDF + repo README]. Authors verified (P04's record was venue-correct; author list now fixed). Repo vitsalis/PyCG: archived Nov 2023, redesigned engine restarted 2026 (original engine preserved at tag `baseline-original-engine`). **NO LICENSE FILE in the repo** (flat listing of 542 files checked; PyPI license field empty) — effectively all-rights-reserved; use ideas, not code.

Approach: fully static; computes ALL assignment relations between identifiers of functions/variables/classes/modules inter-procedurally, then resolves every call site through those relations; handles modules/imports, generators, closures, multiple inheritance, higher-order functions via assignments, methods via class hierarchies.

Evaluation [exact numbers]: micro-benchmark 112 snippets / 16 categories — complete 111/112, sound 103/112; macro-benchmark 5 real packages (autojump, fabric, asciinema, face_classification, Sublist3r) — precision 99.5/98.3/100/99.5/98.8 (avg ~99.2%), **recall 68.2/61.9/68/89.7/61.6 (avg ~69.9%)**; 0.38 s per 1k LoC; ~61 MB memory. Baselines: Pyan recall 7.6–28.5%; Depends precision 98.7%, recall 14.4%. The "Callsign" benchmark name does NOT appear in the paper (internal pointer corrected).

Limitations [FULL TEXT]: eval/exec unresolved; built-in-type attribute calls unresolved; **getattr/setattr effects ignored**. RWX verdict: recall ceiling ~70% on real packages = disqualifying as a safety net; P04's "PyCG recall 69.9%" claim verified accurate.

### 2.2 Scalpel (arXiv 2202.11840) — the reusable framework

Li, Wang, Quan; arXiv title "Scalpel: The Python Static Analysis Framework"; the FSE'22 demo publication record could NOT be located via Crossref/S2 (UNVERIFIED venue); UMD affiliation unverified. Apache-2.0 [REPO]. Capabilities: call graph (depends on PyCG), intra-procedural CFG (StaticCFG-based), SSA with explicit use-def chains, alias analysis, constant propagation, fully-qualified-name inference (imports → dotted FQNs), type inference. No verifiable accuracy/overhead numbers in accessible texts. RWX verdict: FQN inference is the useful primitive for mapping call sites → sqlglot functions; validate on held-out tests before trusting.

### 2.3 DynaPyt (ESEC/FSE 2022) — dynamic analysis done right, wrong place for runtime

Eghbali & Pradel, "DynaPyt: A Dynamic Analysis Framework for Python", ESEC/FSE 2022 research track, pp. 760–771, DOI 10.1145/3540250.3549126 [FULL TEXT preprint software-lab.org + repo]. CITATION CORRECTIONS (V4): NOT ASE 2022; NOT a tool demo. Repo sola-st/DynaPyt, MIT. Mechanism: SOURCE-LEVEL (libcst) instrumentation — the paper explicitly considered and REJECTED bytecode-level instrumentation; 97 hierarchical hooks; pay-per-use selective instrumentation; execution modification (inject values, alter branches). Overhead on 9 open-source Python projects (1.27M LoC): runtime 1.2×–16× original; 5.6–88.6% faster than sys.settrace-based analyses. RWX verdict: disqualified at runtime (overhead + contract); the ideal BUILD-TIME calibration instrument — per-test dynamic dependency ground truth (imports read, attributes touched, functions called) to measure how much our static map misses (E-04).

### 2.4 CPython official semantics — the unsoundness checklist

All verified against docs.python.org [DOCS]: (1) import-time module initialization (LR ch. 5); (2) sys.modules cache §5.3.1; (3) import = `__import__()` call; importlib.import_module same machinery; (4) "name resolution of free variables occurs at runtime, not at compile time" (LR §4.2.6); locals determined by block scan (§4.2.2); (5) module `__getattr__` fallback (DM §3.3.2.1); (6) module namespace = mutable dict (DM §3.2.9.2–3) = monkey-patching substrate; (7) dis: LOAD_GLOBAL/LOAD_ATTR read names from `co_names`; bytecode is a CPython implementation detail (version drift risk — pin the build's Python version).

## 3. Python-specific dependency channels (build-time extractable)

- Import graph with parent `__init__.py` edges (NameRTS import_collector pattern [REPO]) — the single largest precision lever on collapsed import graphs.
- Name binding approximation: bytecode co_names for external names (locals auto-excluded) + tree-sitter for structure; tri-classification of attribute accesses (self/cls → hierarchy-constrained; other → keep all).
- Scope resolution: conservative — global writes are SharedVariable dependencies; class hierarchies extracted from LOAD_BUILD_CLASS/AST for sure-attr narrowing.
- Function/method deps: def-site records + usedNames; decorators as used names; registry decorators (heuristic keyword match) force conservative seeding.
- Global-variable deps: module/class attribute assignments recorded as shared state; any write from a changed module propagates to readers.
- Forward/backward slicing: backward slice = reverse reachability from changed elements to tests (our runtime direction); forward slice = changed elements' effects; both are graph reachability — see file 07.

## 4. Which ideas become "general baseline dependency maps" (RWX candidate)

The map (M1+M2+M3 composite) computed during the free build at the pin:
1. per-test file/line/arc coverage (coverage.py SQLite, dynamic_context=test_function [DOCS]);
2. per-test file-hash dependency sets (Ekstazi memoization pattern [FULL TEXT]);
3. module→module import graph with parent-package edges;
4. element-level (module/class/function/shared-var) name bipartite graph with Def/Use edges + tri-classification constraints;
5. reverse indexes: file→tests, element→tests, name→tests;
6. registries of dynamic-construct sites (dynamic imports, getattr registries, __getattr__, eval/exec audit) for expansion rules.

All of it is over-approximate; nothing at runtime re-derives bindings — runtime reads the patch, hashes touched files, walks reverse indexes, expands per trigger rules, and emits the plan.

## 5. Complexity arithmetic at sqlglot scale [REPO counts + kit]

~180 package modules + ~58–66 test files → element graph V ≈ 2–3k nodes, E ≈ 10–40k edges (functions+classes+modules+tests). Adjacency-list DFS/reverse-reachability ≈ 10⁴–10⁵ operations → single-digit ms in CPython. Bitset transitive closure ≈ 3k × 3k bits ≈ 1.1 MB → fits comfortably; word-parallel closure ≈ V·E/64 ≈ 10⁶ word-ops → <1 s. Floyd–Warshall O(V³) ≈ 3×10¹⁰ → not viable in pure Python (and unnecessary). LPT sort of 1620 tests ≈ 1.4×10⁴ comparisons → ms. All graph machinery is effectively free against the 2 s worker fees and the 3-minute wall budget; the only CPU item worth optimizing is interpreter startup and map loading (lazy-load only needed sections).

## 6. Area-D conclusion list

1. Static precision has a hard ceiling in Python (PyCG recall 69.9%); every static mechanism must be a superset-builder, not a resolver. [R016]
2. Bytecode is the highest-value static signal for RTS (names without resolution, checksums without source text); it is CPython-version-sensitive — pin it. [R012, R023]
3. Hybrid static+coverage is the field-converged default; our artifact should derive BOTH views from ONE build-time instrumented run. [R006/R008/R010/R012 + R022 DOCS]
4. DynaPyt-style source instrumentation is the calibration instrument of choice at build time; never at runtime. [R018]
5. Licenses shape the toolbox: PyCG (no license) and NameRTS (Apache-2.0, unfilled copyright) push to re-implementation; Scalpel (Apache-2.0) and DynaPyt (MIT) are legally usable as build-time tools. [REPO audits]
