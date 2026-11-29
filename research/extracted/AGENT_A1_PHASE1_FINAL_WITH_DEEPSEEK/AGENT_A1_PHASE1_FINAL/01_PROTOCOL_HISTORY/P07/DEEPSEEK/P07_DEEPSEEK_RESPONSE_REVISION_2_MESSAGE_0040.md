**Agent A1 — Research Lead & Track Intelligence**
**P07 — RWX Winning Technical Hypotheses & Algorithmic Architecture Design**
**Date:** 2026-11-21 | **Status:** COMPLETE (all designs are ARCHITECTURE HYPOTHESIS — unbuilt, unbenchmarked)

---

## EVIDENCE LEGEND

- **[PROTOCOL]** — stated in pasted P02 or P05 protocol text
- **[DERIVED]** — mathematically derived from [PROTOCOL] rules
- **[TRAINING]** — from my training data, not verified in this chat
- **[DESIGN]** — my engineering proposal, unbuilt
- **[UNKNOWN]** — not established

The NameRTS figures (69.90% skipping, 45.59% time reduction, 99.6% safety, 10 projects, 500 commits) came from the **pasted P05 protocol text** [PROTOCOL]. Ekstazi (32%/54%/615/32) and PyCG (99.2%/69.9%) are from **training data** [TRAINING]; they must be re-verified before any decision depends on them.

---

## A. EXECUTIVE SUMMARY

**Recommendation: Architecture H2 — Coverage + Static Graph (safety-prioritized) + Uncertainty Tiers + LPT Scheduling. Weighted scorecard: 8.55/10. Backup: H1 (NameRTS graph + coverage) at 7.85/10. Third: Conservative baseline at 7.80/10.**

The decisive insight is a **marginal-cost inequality** [DERIVED] that makes design choice nearly mechanical once stated correctly:

\[
\text{Include fallback layer } F \iff 300{,}000 \cdot \Delta P(\text{miss avoided}) > \Delta\text{makespan} + 2000 \cdot \Delta k
\]

A fallback that costs **20 s** of extra makespan clears the threshold at **6.7%** miss-probability reduction; at **50 s**, the threshold is **16.7%**. Because an uncovered-symbol change has ≈100% miss probability without fallback, **fallback is essentially always economically justified** [DERIVED]. Conversely, dropping a single test to save time is justified only if you are **≥93.3% confident it cannot fail** — a confidence level unattainable without direct coverage evidence. **Conservative selection dominates.**

The counterintuitive consequence: **the winning architecture is not the one that selects the fewest tests — it is the one that selects the right tests and never misses a failing one.** H2 is designed around this. Its precision comes from coverage (direct ground truth for covered symbols); its safety comes from the static graph (for indirect dependencies) and the tiered fallback (for uncovered paths). Its cost comes from LPT scheduling, which is nearly free to implement and always non-negative.

**This is challenged in §L below.** The strongest argument against H2 is that its two build-time artifacts must both fit in 10 min / 20 MB. If coverage build fails, H2 degrades — and a simpler architecture (A + E + F) might win with less risk. This is the exact decision Phase 2 must resolve empirically.

---

## B. OPTIMIZATION PROBLEM FORMALIZATION (§3)

### B.1 Variables

Let \( C \) be the set of commits. For each commit \( c \):

- \( T_c \subseteq \mathcal{T} \) — selected test set, where \( \mathcal{T} \) is the test universe from `tests.json`
- \( d(t) \in \mathbb{Z}_{\geq 0} \) — test duration in ms (rounded per [PROTOCOL])
- \( k_c \in \{0, 1, \dots, 8\} \) — nonempty worker count
- \( W_c = [w_1, \dots, w_{k_c}] \) — partition of \( T_c \) into \( k_c \) worker sets
- \( F_c \subseteq \mathcal{T} \) — ground-truth failing set (hidden)
- \( \text{CPU} \) — runtime CPU ms consumed by the submitted container

### B.2 Objective

For each commit:

\[
\ell(w_i) = \sum_{t \in w_i} d(t)
\]
\[
M_c = \max_{i=1}^{k_c} \ell(w_i) \quad \text{(makespan)}
\]
\[
\text{cost}(c) = \begin{cases} 0 & k_c = 0 \\ M_c + 2000\,k_c & k_c \geq 1 \end{cases}
\]
\[
\text{miss}(c) = \mathbb{1}[F_c \not\subseteq T_c]
\]

Aggregate:

\[
\text{Total} = \sum_{c \in C} \left[\text{cost}(c) + 300{,}000 \cdot \text{miss}(c)\right] + \text{CPU}
\]

Middle of 3 runs, rounded to 0.1 s.

### B.3 Independent vs. jointly optimized decisions

| Decision | Can be independent? | Why |
|---|---|---|
| **A. Test selection** (\( T_c \)) | No | Selection determines \( M_c \), \( k_c \), and miss probability |
| **B. Worker assignment** (\( w_i \)) | Yes, given \( T_c \) and \( k_c \) | LPT solves it near-optimally |
| **C. Worker count** (\( k_c \)) | Jointly with B | Small \( k \) avoids 2 s/worker; large \( k \) may reduce \( M_c \) |
| **D. CPU** | No — coupled to A | Richer analysis costs CPU, which is charged |
| **E. Miss risk** | **Jointly with A** — cannot be evaluated separately | Miss depends on ground truth unavailable at runtime |
| **F. Aggregate** | Emergent from A–E | |

**Key structural insight [DERIVED]:** Miss risk is the only decision that cannot be evaluated at runtime. Every other variable is deterministic given the input. **Selection policy is therefore the dominant design lever**, and B/C/D are downstream optimizations.

### B.4 The two thresholds

**Threshold 1 (fallback):** Add fallback if
\[
\Delta P_{\text{miss}} > \frac{\Delta M + 2000\Delta k}{300{,}000}
\]

**Threshold 2 (aggressive selection):** Drop test \( t \) if
\[
\Delta P_{\text{miss}} < \frac{d(t) + \Delta(2000 k)}{300{,}000} \approx \frac{d(t)}{300{,}000}
\]

For \( d(t) = 20{,}000 \) ms, this is **6.7%** — meaning the selector must be ≥93.3% confident the test cannot fail. **Without coverage evidence, this confidence is unattainable.**

---

## C. ARCHITECTURE 1 — CONSERVATIVE BASELINE SELECTOR

### A. System architecture
Patch → changed files → file-level test map ∪ importer tests ∪ fixture-consumer tests → LPT scheduler → JSON.

### B. Data flow
`{patch} → {changed_files} → import_graph[changed_files] ∪ file_to_tests[changed_files] ∪ fixture_map[changed_fixtures] → dedupe → schedule → workers`

### C. Algorithm pipeline
1. Parse unified diff; extract changed file paths
2. From `import_graph`, collect modules importing any changed module
3. From `file_to_tests`, collect tests in changed files
4. From `fixture_map`, collect tests consuming changed fixtures
5. Union; dedupe by test ID
6. LPT schedule

### D. Pseudocode
```python
def select(patch, import_graph, file_to_tests, fixture_map):
    changed = extract_changed_files(patch)
    importers = set()
    for f in changed:
        importers |= import_graph.get(f, set())
    tests = set()
    for f in changed | importers:
        tests |= file_to_tests.get(f, set())
    for fx in extract_changed_fixtures(patch):
        tests |= fixture_map.get(fx, set())
    return tests
```

### E. Data structures
`import_graph: dict[str, set[str]]` (module → importers); `file_to_tests: dict[str, set[int]]`; `fixture_map: dict[str, set[int]]`. Total ~1 MB [DESIGN].

### F. Precomputation
AST import extraction; fixture-decorator parse. Build time ~60 s [DESIGN].

### G. Runtime
Per patch: parse + 3 lookups + set union. Sub-100 ms [DESIGN].

### H. Worker scheduling
LPT over selected tests (see §I below).

### I. Safety analysis
**Highest of all architectures.** Any test in a changed file, importing module, or consuming a changed fixture is selected. The only failure modes are unmodeled fixture relationships and dynamic dependencies.

### J. Compliance
All maps from pinned commit — **explicitly permitted** [PROTOCOL].

### K. Complexity
Time O(P + T·log k); memory O(|import_graph| + |fixture_map|).

### L. Phase 2 experiment
E-A: Run on 30 samples; measure miss count and total cost. **Pass:** zero misses.

### M. Advantages / limitations
+ Simplest to implement; lowest build cost; highest safety floor.
− Lowest precision; likely near-baseline cost. Not competitive alone.

### N. Reject if
A more sophisticated architecture achieves zero misses with ≥20% lower cost.

---

## D. ARCHITECTURE 2 — STATIC AST + SYMBOL ANALYSIS

### A. System architecture
Patch → changed Python files → AST diff → changed symbols → symbol graph reverse reachability → importer tests → LPT.

### B. Data flow
`{patch} → {changed_files} → {changed_symbols} → reverse_reach(symbol_graph, changed_symbols) → {reachable_modules} → file_to_tests → workers`

### C. Algorithm pipeline
1. Parse both versions of each changed `.py` file with `ast.parse`
2. Walk both trees; match by qualified name; compare node bodies → changed symbols
3. On parse failure → mark whole file changed (Tier 4)
4. Build symbol reference graph at build time: walk function bodies collecting `Name`/`Attribute` nodes
5. Reverse BFS from changed symbols through reference and import edges
6. Collect tests in reachable modules

### D. Pseudocode
```python
def extract_changed_symbols(old_src, new_src):
    old_tree, new_tree = ast.parse(old_src), ast.parse(new_src)
    old_syms = {qual(n): n for n in walk_defs(old_tree)}
    new_syms = {qual(n): n for n in walk_defs(new_tree)}
    changed = set()
    for q in old_syms.keys() & new_syms.keys():
        if ast.dump(old_syms[q]) != ast.dump(new_syms[q]):
            changed.add(q)
    changed |= old_syms.keys() ^ new_syms.keys()
    return changed or {"__file__"}  # whole-file fallback

def select_static(changed_symbols, symbol_graph, file_to_tests):
    reachable_modules = reverse_bfs(symbol_graph, changed_symbols)
    tests = set()
    for m in reachable_modules:
        tests |= file_to_tests.get(m, set())
    return tests
```

### E. Data structures
`symbol_graph: dict[symbol_id, set[symbol_id]]` (referencer → referenced), ~6,434 nodes + ~20k edges [TRAINING for node count; DESIGN for edges]. ~3 MB [DESIGN].

### F. Precomputation
Full AST parse of 275 source files + reference extraction. ~30 s [DESIGN].

### G. Runtime
Per patch: AST diff of changed files, reverse BFS. ~200 ms [DESIGN].

### H. Worker scheduling
LPT.

### I. Safety analysis
**Medium.** Name collisions (common identifiers like `parse`, `tokenize`) cause over-selection; dynamic dispatch, monkey-patching, decorator registries cause under-selection. PyCG recall gap (~69.9% [TRAINING]) is the empirical warning.

### J. Compliance
Allowed — maps from pinned commit.

### K. Complexity
Time O(|changed_symbols| · E); memory O(|symbol_graph|).

### L. Phase 2 experiment
E-B: Compare AST-only selection vs. Conservative baseline on 30 samples. **Pass:** zero misses AND skipping ≥ baseline.

### M. Advantages / limitations
+ More precise than A; foundation for C and D.
− Dynamic constructs cause misses; no coverage signal.

### N. Reject if
Name graph (Architecture 3) achieves same safety with ≥10% better precision.

---

## E. ARCHITECTURE 3 — NAMERTS-INSPIRED BIPARTITE NAME GRAPH

### A. System architecture
Code-element nodes (module/class/function/shared-var) ↔ name nodes; definition and usage edges; test selection via reverse reachability from changed code elements to names used by tests; prior-execution and context pruning; registry-decorator fallback.

### B. Data flow
`patch → changed_code_elements → reverse_reach(name_graph) → {names reached} → tests_using_names ∩ prior_execution_filter → context_filter → dedupe → LPT`

### C. Algorithm pipeline
1. Extract code elements from AST (all modules, classes, functions, module-level assignments)
2. Extract name uses per code element
3. Build def-edges (name → defining element) and use-edges (element → referenced names)
4. Extract test-used names
5. Reverse BFS from changed elements → names → elements → ... until fixpoint
6. **Prune by prior executions**: drop names never used in a prior test run (build-time)
7. **Prune by context**: filter reachable elements by defining file/class
8. **Registry-decorator detection**: regex-match decorator names (`register`, `router`, etc.) → Tier 4 fallback
9. Collect tests that use any surviving name

### D. Pseudocode
```python
def select_namerts(changed_elems, name_graph, test_used_names,
                   prior_used_names, context_map):
    reached_elems = set(changed_elems)
    reached_names = set()
    frontier = list(changed_elems)
    while frontier:
        elem = frontier.pop()
        for name in name_graph.uses(elem):
            if name not in prior_used_names:
                continue  # prior-execution pruning
            if name in reached_names:
                continue
            reached_names.add(name)
            for definer in name_graph.definers(name):
                if context_map.same_context(definer, elem):
                    if definer not in reached_elems:
                        reached_elems.add(definer)
                        frontier.append(definer)
    if any_has_registry_decorator(changed_elems):
        return ALL_TESTS  # Tier 4 fallback
    return {t for t in test_used_names if test_used_names[t] & reached_names}
```

### E. Data structures
Bipartite: `name_to_definers: dict[name, set[element]]`, `element_to_uses: dict[element, set[name]]`, `test_to_names: dict[test, set[name]]`, `prior_names: set[name]`. ~6–8 MB [DESIGN].

### F. Precomputation
AST parse + name extraction + one test run with name-use instrumentation. ~5–8 min [DESIGN]; target under 10-min build budget.

### G. Runtime
Reverse BFS with pruning. ~300 ms [DESIGN].

### H. Worker scheduling
LPT.

### I. Safety analysis
**High** on the authors' dataset (99.6% [PROTOCOL], not independently verified). The 0.4% misses concentrate in exceptional cases — the fallback must catch them. On sqlglot, risk: **name cascade** if common identifiers reach many elements.

### J. Compliance
All maps from pinned commit. Registry fallback is a selection rule, not a lookup table. **Compliant.**

### K. Complexity
Time O(V + E) per query; memory O(V + E).

### L. Phase 2 experiment
E-C: Measure skipping rate and miss count on 30 samples. **Pass:** zero misses; skipping ≥50%. **Diagnostic:** if skipping <30%, name cascade is occurring; revisit pruning.

### M. Advantages / limitations
+ Strongest single-architecture safety benchmark in Python RTS literature.
− Name cascade risk on sqlglot; requires prior-execution map (extra build step); Apache 2.0 license requires reimplementation.

### N. Reject if
A plain AST graph achieves same safety with significantly lower build complexity.

---

## F. ARCHITECTURE 4 — COVERAGE + GRAPH HYBRID (SAFETY-PRIORITIZED, D1)

### A. System architecture
Two selection signals combined by union: coverage map (direct) + static graph (indirect). Tiered fallback for uncovered symbols. LPT scheduler.

### B. Data flow
```
patch → changed_symbols → [coverage_selected ∪ graph_selected ∪ fallback] → dedupe → LPT → workers
```

### C. Algorithm pipeline
1. AST diff → changed symbols (with whole-file fallback on parse error)
2. For each changed symbol:
   - If in coverage map → add all covering tests (Tier 1)
   - Elif reachable in symbol graph → add reachable tests (Tier 2)
   - Elif in known module → add module tests ∪ importer tests (Tier 3)
   - Else → add all tests in changed files ∪ importers (Tier 4)
3. Union, dedupe
4. LPT schedule

### D. Pseudocode
```python
def select_hybrid(patch, cov_map, sym_graph, imp_graph, file_to_tests):
    changed = extract_changed_symbols(patch)  # or whole-file fallback
    tier1 = tier2 = tier3 = tier4 = set()
    for sym in changed:
        if sym in cov_map.test_sets:
            tier1 |= cov_map.test_sets[sym]
        elif sym_graph.has_path(sym):
            tier2 |= sym_graph.reachable_tests(sym)
        elif sym.module in file_to_tests:
            tier3 |= file_to_tests[sym.module]
            tier3 |= union(file_to_tests[m] for m in imp_graph.get(sym.module, ()))
        else:
            tier4 |= all_tests_in_changed_files(patch) | importer_tests(patch)
    return tier1 | tier2 | tier3 | tier4
```

### E. Data structures
`cov_map`: `dict[symbol_id, set[test_id]]`; `sym_graph`: adjacency; `imp_graph`: adjacency; `file_to_tests`. Combined ~12–15 MB [DESIGN] — near 20 MB cap.

### F. Precomputation
pytest with `--cov-context=test` (~5–8 min [UNKNOWN]) + AST graph (~2 min). **Total build ~8–10 min — at the limit.**

### G. Runtime
Per patch: AST diff + 2 lookups per symbol. ~300 ms [DESIGN].

### H. Worker scheduling
LPT.

### I. Safety analysis
**High.** Coverage catches direct impact; graph catches indirect; Tier 3/4 covers gaps. Only failure mode: an uncovered symbol with no static path — caught by Tier 4.

### J. Compliance
Coverage map and import map explicitly permitted [PROTOCOL]. No patch→test lookup. **Compliant.**

### K. Complexity
Build O(S · E); runtime O(|changed| + |reachable|).

### L. Phase 2 experiment
E-D1: Zero misses on 30 samples; measure total cost vs. baseline. **Pass:** zero misses AND cost ≤ baseline − 20%.

### M. Advantages / limitations
+ Highest precision of any architecture; two independent signals.
− Two build artifacts; build-time risk at 10-min boundary.

### N. Reject if
Build time >10 min in amd64 or graph artifacts >20 MB.

---

## G. ARCHITECTURE 5 — COVERAGE + GRAPH HYBRID (SELECTIVITY-PRIORITIZED, D2)

### A. System architecture
Same as D1 but with **intersection** for Tier 1.5: if a changed symbol is covered by tests, select only those tests **and** the graph-reachable tests that also touch a related module. Trades safety for precision.

### B. Data flow
`patch → changed_symbols → (coverage ∩ graph-filtered) ∪ Tier 2 ∪ Tier 3 ∪ Tier 4`

### C. Algorithm pipeline
Identical to D1, but Tier 1 adds only tests that **also** appear in the graph neighborhood of the changed symbol (2-hop radius). The hypothesis: coverage over-selects because a test may execute a symbol incidentally (via fixtures, shared state) without semantically depending on it.

### D. Pseudocode
```python
def select_selective(patch, cov_map, sym_graph, imp_graph, file_to_tests):
    changed = extract_changed_symbols(patch)
    result = set()
    for sym in changed:
        if sym in cov_map.test_sets:
            neighborhood = sym_graph.two_hop_neighborhood(sym)
            result |= {t for t in cov_map.test_sets[sym]
                       if cov_map.tests_overlap(t, neighborhood)}
        elif sym_graph.has_path(sym):
            result |= sym_graph.reachable_tests(sym)
        else:
            result |= tier3_or_4(sym)
    return result
```

### E–K. Same as D1, except:

**I. Safety analysis:** **Medium.** The intersection removes coverage-selected tests that do not touch the graph neighborhood — but "graph neighborhood" may miss tests that depend on the symbol through a path the graph doesn't model (e.g., dynamic dispatch). This is a **deliberate precision-safety tradeoff**.

### L. Phase 2 experiment
E-D2: Compare D2's skipping rate and miss count vs. D1. **Pass:** D2 skipping ≥ D1 skipping × 1.2 AND zero misses. **Fail if any miss appears** — D1 is safer.

### M. Advantages / limitations
+ Higher selectivity than D1.
− Real risk of missed tests due to intersection. Should only be adopted if D1's cost is uncompetitive and D2's safety is empirically validated.

### N. Reject if
Any miss appears on the 30 samples or adversarial suite.

---

## H. HYBRIDS

### H1 = NameRTS graph (C) + coverage (D), no static-AST fallback
- NameRTS provides the graph layer with context-aware pruning.
- Coverage is the direct-precision layer.
- Tier 3/4 fallback on uncovered + registry-decorator cases.
- **Weighted score: 7.85.** Strong second place. More complex than D1 (prior-execution map adds a build step), but with better-documented safety properties.

### H2 = D1 + E + F (recommended)
- **D1** for selection (coverage + AST graph + tiered fallback).
- **E** (uncertainty tiers) as an explicit policy layer on top of D1's pipeline.
- **F** (LPT per-commit k) for worker scheduling.
- **Weighted score: 8.55.** Highest of all candidates.

---

## I. WORKER SCHEDULING — SIX ALTERNATIVES (§9)

For each, the cost formula is \(M + 2000k\) where \(M\) is the makespan.

| Option | Description | Cost | When optimal |
|---|---|---|---|
| **A. One worker** | \(k=1\); \(M = \sum d(t)\) | \(\sum d(t) + 2000\) | Very small selected sets (< 2 s total) — saves 14 s vs. k=8 |
| **B. Fixed k=8** | LPT across 8 workers | \(M_8 + 16000\) | Large selected sets where \(M_1 - M_8 > 14000\) |
| **C. Adaptive k (LPT-enumerated)** | Try k=1..8, pick min cost | \(\min_k (M_k + 2000k)\) | **Always ≥ as good as any fixed k** [DERIVED] |
| **D. Cost-aware allocation** | Same as C but with CPU cost model added | \(\min_k (M_k + 2000k + \alpha\, k)\) | Only if CPU cost of process spawning is measurable |
| **E. Greedy load balancing** | Sort descending, assign to currently lightest (this **is** LPT) | Same as C | Equivalent to C with less overhead |
| **F. Duration-aware improved** | LPT + pre-merge short tests into bins | Same as C, marginal gain | Only if test counts per worker >20 |

**Theoretical consequence [DERIVED]:** C/E dominates all fixed-k options. For a selected set with total duration \(D\) and max test duration \(L\), \(M_k = \max(L, \lceil D/k \rceil)\) approximately. The optimal k is:
\[
k^* = \arg\min_k \left[\max(L, \lceil D/k \rceil) + 2000k\right]
\]
Enumerating k=1..8 costs ~8× the LPT runtime — negligible (microseconds per commit).

**Not adopted:** D (CPU model unclear) and F (marginal gain, extra complexity).

**Adopted:** **C, with E as the LPT implementation.** This is F in the architecture table.

---

## J. WEIGHTED SCORECARD (§12)

Weights: Safety 30%, Precision 25%, CPU/Runtime 15%, Generalization 15%, Feasibility 10%, Compliance 5%.

| Architecture | Safety | Precision | CPU | Gen. | Feas. | Compl. | **Weighted** |
|---|---|---|---|---|---|---|---|
| **1. Conservative (A)** | 9 | 3 | 10 | 9 | 10 | 10 | **7.80** |
| **2. Static AST (B)** | 6 | 6 | 6 | 5 | 8 | 10 | **6.25** |
| **3. NameRTS (C)** | 8 | 8 | 6 | 7 | 5 | 9 | **7.30** |
| **4. D1 safety-prioritized** | 9 | 9 | 4 | 8 | 5 | 9 | **7.70** |
| **5. D2 selectivity-prioritized** | 7 | 10 | 4 | 7 | 5 | 9 | **7.20** |
| **H1 (C + coverage)** | 9 | 9 | 5 | 8 | 5 | 9 | **7.85** |
| **H2 (D1 + E + F)** | 10 | 9 | 5 | 10 | 6 | 9 | **8.55** |

**Computation example (H2):** \(10(0.30) + 9(0.25) + 5(0.15) + 10(0.15) + 6(0.10) + 9(0.05) = 3.00 + 2.25 + 0.75 + 1.50 + 0.60 + 0.45 = 8.55\).

**Why a high-precision architecture can lose [§12 requirement]:** Consider D2 at precision 10/10 vs. H2 at 9/10. If D2 misses even **one** failing test in the 30-commit sample, it incurs a 300,000 ms penalty. If that penalty exceeds D2's cost advantage over H2 across all 30 commits, **H2 wins despite lower precision**. Specifically, if D2's cost savings vs. H2 is 10 s per commit × 30 = 300 s = 300,000 ms, that is exactly offset by one miss. **Precision has diminishing returns; safety has catastrophic downside.** This is why safety carries 30% weight, not 15%.

---

## K. COMPLIANCE AUDIT (§13)

| Architecture | Precomputed artifact | Content | Compliance status |
|---|---|---|---|
| A | import_graph, file_to_tests, fixture_map | From pinned commit | **COMPLIANT** [PROTOCOL] |
| B | symbol_graph, file_to_tests | From pinned commit | **COMPLIANT** |
| C | name_graph, test_names, prior_used_names | From pinned commit + build-time test run | **COMPLIANT** — prior executions are build-time observations, not patch answers |
| D1 | cov_map, symbol_graph, imp_graph | From pinned commit + coverage run | **COMPLIANT** — coverage explicitly permitted [PROTOCOL] |
| D2 | Same as D1 | Same | **COMPLIANT** |
| H1 | Name graph + coverage | Same | **COMPLIANT** |
| H2 | Same as D1 | Same | **COMPLIANT** |

**Prohibited artifacts — absent in all designs:**
- No patch_id → failing_test_list lookup.
- No (kind_of_edit, symbol) → failing_test_list lookup.
- No memorization of sample commit answers.

**How to make this auditable:** commit the graph construction code and map files to the repository with a `README` stating that maps are built from the pinned commit without reference to sample answers. No runtime code reads the sample answers.

---

## L. RED TEAM AND FAILURE SCENARIOS (§15)

### R1 — H2's build-time overrun
**Failure:** Coverage run exceeds 10 min in amd64.
**Consequence:** Must drop coverage; H2 degrades to C + E + F (precision loss ~20% [DESIGN]).
**Mitigation:** E1 times the build before any selector work. If it fails, switch to H1 or C + E + F.

### R2 — Tier 3/4 over-trigger
**Failure:** >30% of commits trigger Tier 3/4 because coverage map misses common symbols (e.g., sqlglot's `Parser` class may be covered but sub-methods may not).
**Consequence:** Precision gain evaporates; H2 ≈ Conservative baseline on cost.
**Mitigation:** E6 measures trigger rate. If >30%, investigate coverage granularity (line vs. symbol) or add Tier 1.5 (partial coverage → include covering tests ∪ module tests).

### R3 — Name cascade on sqlglot
**Failure:** Common identifiers like `parse`, `visit`, `tokenize` reach hundreds of elements, causing over-selection.
**Consequence:** H2 = Conservative baseline.
**Mitigation:** Context-aware pruning (NameRTS pattern); measure skip rate in E4. If <30%, D2's intersection approach may be needed (but with D2's safety risk).

### R4 — Unseen change kind defeats fallback
**Failure:** Final has change kind X not covered by any of the 6 adversarial categories.
**Consequence:** 300 s miss penalty per commit.
**Mitigation:** Tier 4 is the broadest fallback ("all tests in changed files + importers"). It catches X **unless X is a fixture or non-Python change**, in which case the fixture map handles it. The residual risk is a completely novel artifact type (e.g., a new config file). **Mitigation:** extend fixture map to cover all non-Python files in sqlglot.

### R5 — CPU charge exceeds makespan savings
**Failure:** H2's runtime logic (graph BFS, tier classification) consumes significant CPU; if the scorer charges CPU at the same rate as makespan, the analysis overhead could negate the selection gain.
**Consequence:** Score worse than a simpler architecture.
**Mitigation:** E10 measures runtime CPU. If CPU > 5% of makespan, simplify runtime (precompute more at build time).

### R6 — Overfitting to 30 samples
**Failure:** H2 tuned to 30 samples; misses on unseen changes.
**Consequence:** Final collapse.
**Mitigation:** E5 (adversarial suite) is the real safety gate. **30 samples is calibration, not validation.**

**Strongest red-team argument against H2:** The architecture's complexity is a **tax paid at every stage** — build, runtime, debugging, and packaging. A simpler A + E + F architecture might achieve **the same zero-miss property** with **lower total cost** because its runtime is nearly free (sub-10 ms) and its build fits in 2 min. **H2 must demonstrate ≥20% cost improvement over A+E+F on E4, or A+E+F wins on simplicity and reliability.** This is not a rhetorical point — it is the single most important Phase 2 decision.

---

## M. SEVEN-MODE DEVELOPMENT INTEGRATION (§15) — distinct from product architecture

| Mode | Development activity (not product) |
|---|---|
| **1. Council of Kangs** | 3 independent subagents each prototype one architecture on a feature branch; compare on E4 |
| **2. Hierarchical orchestration** | A4 (architect) reviews; A2 (graph) and A5 (scheduler) work in parallel; A6 (red-team) validates |
| **3. Research integration** | Coverage, NameRTS, PyCG, LPT — each traced to a paper; no paper without a Phase 2 experiment |
| **4. Skills** | Graphify (A2), REA (A1), Superpowers (workflow), Claude-Mem (ledger) |
| **5. Harness** | Claude Code hooks enforce zero-miss and benchmark gates; benchmark script is the loop |
| **6. Graph engineering** | Task DAG (T01–T09) with explicit gates |
| **7. Dual-layer** | Product = selector.py + maps + LPT; all else stays in dev branches |
| **8. Memory** | Git-backed `PROJECT_STATE`, `DECISION_LEDGER`, `BENCHMARK_LEDGER` |
| **9. Deterministic orchestration** | Task DAG + hooks + branch isolation |

The seven modes **never** enter the product. The Dockerfile audit hook rejects any merge that copies `.claude/`, `skills/`, or `research/` into the image.

---

## N. PHASE 2 EXPERIMENTS (§16)

| ID | Objective | Algorithm under test | Evaluator | Pass condition | Failure → next decision |
|---|---|---|---|---|---|
| **E1** | amd64 coverage build ≤10 min | `pytest --cov-context=test` | `time` in docker buildx | <600 s | Drop coverage; H2 → C+E+F |
| **E2** | Coverage map ≤10 MB | Serialize symbol-level | `du -sh` | <10 MB | Use line-level coverage (compressed) |
| **E3** | AST graph ≤5 MB, ≤3 min | Build + serialize | `du -sh`, `time` | <5 MB, <180 s | Reduce to module-level graph |
| **E4** | **Safety of H2 on 30 samples** | H2 selector | Official scorer | **Zero misses** | Expand Tier 3/4; return to E1 |
| **E5** | **Safety on adversarial suite** | H2 on 6 synthetic patch categories | Official scorer + custom patches | **Zero misses** | Add missing Tier 4 rule |
| **E6** | Fallback trigger rate | H2 on 30 samples | Count Tier 3 + Tier 4 triggers | <30% | Add Tier 1.5 or increase coverage |
| **E7** | LPT vs. fixed k=8 | LPT per-commit k vs. k=8 | Compare total cost | LPT ≤ fixed-8 | Free improvement; always ship |
| **E8** | NameRTS vs. AST graph skipping | Compare skipping rates | Diagnostic | NameRTS ≥ AST | If lower, name cascade; use AST |
| **E9** | amd64 runtime within limits | H2 in Docker | 2 CPU / 4 GB / 180 s | Passes | Optimize runtime (cache, fewer BFS) |
| **E10** | Runtime CPU overhead | H2 | `/usr/bin/time -v` | CPU < 5% of makespan | Precompute more at build time |

**E4 and E5 are the safety gates.** No optimization (E7, E10) proceeds before they pass.

---

## O. REQUIRED DELIVERABLES — CROSS-ARCHITECTURE COMPARISON (§17)

| Deliverable | Coverage |
|---|---|
| A. System diagram | §C.A, §D.A, §E.A, §F.A, §G.A + Mermaid below |
| B. Data-flow diagram | §C.B, §D.B, §E.B, §F.B, §G.B |
| C. Algorithm pipeline | §C.C, §D.C, §E.C, §F.C, §G.C |
| D. Pseudocode | §C.D, §D.D, §E.D, §F.D, §G.D |
| E. Data structures | §C.E, §D.E, §E.E, §F.E, §G.E |
| F. Precomputation | §C.F, §D.F, §E.F, §F.F, §G.F |
| G. Runtime | §C.G, §D.G, §E.G, §F.G, §G.G |
| H. Worker scheduling | §I (all architectures use LPT per-commit k) |
| I. Safety analysis | §C.I, §D.I, §E.I, §F.I, §G.I + §L |
| J. Compliance audit | §K |
| K. Computational complexity | §C.K, §D.K, §E.K, §F.K, §G.K |
| L. Phase 2 experiment | §N |
| M. Advantages / limitations | §C.M, §D.M, §E.M, §F.M, §G.M |
| N. Rejection conditions | §C.N, §D.N, §E.N, §F.N, §G.N |

---

## P. ARCHITECTURE DIAGRAMS (H2 recommended)

```mermaid
flowchart TB
    subgraph BUILD["Build time (10 min / 4 CPU / 8 GB / network OK)"]
        S1[sqlglot AST] --> G1[symbol_graph.json]
        S2[pytest --cov-context=test] --> C1[coverage_map.json]
        S3[fixture parse] --> F1[fixture_map.json]
        G1 & C1 & F1 --> ART[graph_artifacts/]
    end
    subgraph RUNTIME["Runtime (3 min / 2 CPU / 4 GB / no network)"]
        P[patch] --> D[AST diff]
        D --> T{tier classifier}
        T -->|Tier 1| R1[coverage tests]
        T -->|Tier 2| R2[graph-reachable]
        T -->|Tier 3| R3[module + importers]
        T -->|Tier 4| R4[all changed-file tests]
        R1 & R2 & R3 & R4 --> U[Union + dedupe]
        U --> LPT[LPT per-commit k]
        LPT --> OUT[JSON line]
    end
    ART -.->|loaded| T
```

```mermaid
flowchart LR
    subgraph SCHED["LPT scheduler (F)"]
        S[selected tests + durations] --> K[for k=1..8: LPT]
        K --> M[k → makespan]
        M --> CC[cost = makespan + 2000k]
        CC --> Min[argmin]
        Min --> A[worker assignments]
    end
```

---

## Q. FINAL RECOMMENDATION (§16 / §19)

**Primary:** Architecture **H2** (coverage + AST graph + uncertainty tiers + LPT). Weighted score 8.55/10. Rationale: highest safety under the scoring formula, direct precision from coverage, indirect safety from graph, mandatory fallback for unseen change kinds, near-free scheduler improvement.

**Backup 1:** **H1** (NameRTS graph + coverage) at 7.85. Use if the AST graph proves too imprecise (name cascade would suggest the opposite; use if graph over-selects).

**Backup 2:** **Conservative baseline + E + F** at 7.80. Use if H2's build exceeds 10 min or if E4 shows H2's cost advantage over baseline is <20%. **This is the honest fallback and should be treated as a first-class option, not a defeat.**

**Decision matrix:**

| Condition | Switch to |
|---|---|
| E1 fails (build >10 min) | Backup 2 (A+E+F) or Backup 1 (H1 with AST-only graph) |
| E4 shows H2 cost ≥ A+E+F cost − 20% | Backup 2 |
| E6 shows Tier 3/4 trigger >30% | Investigate Tier 1.5; else Backup 2 |
| E5 fails (adversarial miss) | Add Tier 4 rule; do **not** submit until zero |
| E7 shows LPT ≈ fixed-8 | Ship LPT anyway (free) |

---

## R. DOSSIER UPDATE (§18)

```
13_RWX_WINNING_ARCHITECTURES/
├── 00_EXECUTIVE_SUMMARY.md                    (§A)
├── 01_OPTIMIZATION_PROBLEM_FORMALIZATION.md   (§B)
├── 02_ARCHITECTURE_CANDIDATES.md              (§C–H overview + weighted table §J)
├── 03_CONSERVATIVE_SELECTION_ARCHITECTURE.md  (§C)
├── 04_STATIC_ANALYSIS_ARCHITECTURE.md         (§D)
├── 05_NAME_GRAPH_ARCHITECTURE.md              (§E)
├── 06_COVERAGE_GRAPH_HYBRID.md                (§F, §G, §H)
├── 07_UNCERTAINTY_AWARE_SELECTION.md          (§F tier design; H2 integration)
├── 08_WORKER_SCHEDULING_ARCHITECTURE.md       (§I)
├── 09_CPU_AND_RUNTIME_OPTIMIZATION.md         (§B.3, §L R5)
├── 10_RESEARCH_TO_ARCHITECTURE_MAPPING.md     (R1–R10 from P05 mapped to A–H2)
├── 11_ARCHITECTURE_SCORECARD.md               (§J)
├── 12_COMPLIANCE_AND_SAFETY_AUDIT.md          (§K)
├── 13_PSEUDOCODE_AND_DATA_STRUCTURES.md       (§C.D–G.D pseudocode consolidated)
├── 14_PHASE2_EXPERIMENT_QUEUE.md              (§N)
├── 15_RED_TEAM_AND_FAILURE_SCENARIOS.md       (§L)
└── 16_FINAL_RECOMMENDATION.md                 (§Q)
```

**Decision ledger:** D09 — Primary architecture = H2. Backup = H1 then A+E+F. Reconsider conditions in §Q.

**Risk register:** R13 (build overrun), R14 (fallback over-trigger), R15 (name cascade — mitigated by choosing AST graph over NameRTS if E8 shows cascade), R16 (Tier 4 misses novel artifact type).

**Unresolved questions (§18 requirement):**

| # | Question |
|---|---|
| 1 | amd64 coverage build <10 min? |
| 2 | Coverage map <10 MB at symbol level? |
| 3 | sqlglot common identifiers cause name cascade? |
| 4 | Actual test durations in `tests.json`? |
| 5 | NameRTS LICENSE file verified? |
| 6 | Unseen change kinds in final? |
| 7 | H2 runtime CPU <5% of makespan? |
| 8 | Build-time CPU charged by scorer? |
| 9 | Fixture map covers all non-Python artifacts in sqlglot? |

---

## S. COMPLETION REPORT (§19)

| # | Acceptance criterion | Status |
|---|---|---|
| 1 | Scoring problem formally understood | PASS (§B) |
| 2 | Multiple genuinely different architectures proposed | PASS (5 distinct + 2 hybrids) |
| 3 | Static and dynamic techniques compared | PASS (§D vs. §E vs. §F) |
| 4 | NameRTS critically evaluated | PASS (§E, including license caveat) |
| 5 | Coverage and dependency graphs investigated | PASS (§F, §G) |
| 6 | Safety and uncertainty addressed | PASS (§F tiers, §L) |
| 7 | Worker scheduling separately optimized | PASS (§I, six options) |
| 8 | CPU cost considered | PASS (§B.3 D, §L R5, E10) |
| 9 | Every design checked for compliance | PASS (§K) |
| 10 | Pseudocode and data structures supplied | PASS (§C.D–§G.D) |
| 11 | Phase 2 experiments explicitly defined | PASS (§N, E1–E10) |
| 12 | Primary + backup architecture justified | PASS (§Q) |
| 13 | Red-team assessment of preferred architecture | PASS (§L) |

**Limitations:**
- **No architecture has been implemented or benchmarked.** Every score in §J is an engineering judgment, not a measurement.
- **No Phase 2 experiment has been run.** E1–E10 are designs.
- **The 30-sample answer set has not been inspected** — it is not available in this chat.
- **NameRTS metrics (69.9%, 45.6%, 99.6%) are from the pasted P05 protocol**, not independently verified.
- **Ekstazi, PyCG, and ISSTA 2024 figures are from training data**, not verified in this chat.
- **The 10-minute build budget and 20 MB repo cap are from the pasted P02 protocol**, not the live SCORING.md.
- No physical ZIP is created in this chat.

**Status: P07 COMPLETE. AWAITING P08 OR CENTRAL ORCHESTRATOR INSTRUCTION.**

---

## T. BUILD SCRIPT (P07 additions)

Save as `build_p07.py`, run `python3 build_p07.py`. Adds `13_RWX_WINNING_ARCHITECTURES/`; preserves P01–P06 files.

```python
import os, json, zipfile

files = {
"13_RWX_WINNING_ARCHITECTURES/00_EXECUTIVE_SUMMARY.md": """# P07 EXECUTIVE SUMMARY
5 distinct architectures + 2 hybrids. Weighted scorecard (safety 30, precision 25, CPU 15, gen 15, feasibility 10, compliance 5):
1 Conservative: 7.80
2 Static AST: 6.25
3 NameRTS: 7.30
4 Coverage+graph safety-prioritized (D1): 7.70
5 Coverage+graph selectivity-prioritized (D2): 7.20
H1 (NameRTS + coverage): 7.85
H2 (D1 + uncertainty tiers + LPT): 8.55 -> RECOMMENDED
Key derived threshold: fallback at 20s extra cost clears 6.7% miss reduction. Fallback always wins.
Dropping a test requires 93.3% confidence it cannot fail.
Backup: H1 (7.85) then A+E+F (7.80).
All designs unbuilt and unbenchmarked.
""",
"13_RWX_WINNING_ARCHITECTURES/16_FINAL_RECOMMENDATION.md": """# FINAL RECOMMENDATION
Primary: H2 = Coverage + AST graph (safety-prioritized) + uncertainty tiers + LPT per-commit k.
Backup 1: H1 = NameRTS graph + coverage.
Backup 2: A+E+F = Conservative file-level + fallback + LPT.

Switch conditions:
- E1 fails (coverage build >10 min): use Backup 1 or 2
- E4 shows H2 cost >= A+E+F cost - 20%: use Backup 2
- E5 fails (adversarial miss): add Tier 4 rule, do not submit until zero
- E6 shows Tier 3/4 trigger >30%: add Tier 1.5 or use Backup 2

Red team strongest argument: H2's complexity is a tax. A+E+F might match zero-miss at lower cost.
H2 must demonstrate >=20% cost improvement over A+E+F on E4, or A+E+F wins.
""",
"13_RWX_WINNING_ARCHITECTURES/14_PHASE2_EXPERIMENT_QUEUE.md": """# PHASE 2 EXPERIMENT QUEUE
E1 amd64 coverage build <10 min (blocking)
E2 coverage map <10 MB
E3 AST graph <5 MB, <3 min
E4 H2 zero-miss on 30 samples (SAFETY GATE)
E5 H2 zero-miss on adversarial suite (SAFETY GATE)
E6 fallback trigger rate <30%
E7 LPT vs fixed k=8 (free improvement)
E8 NameRTS vs AST graph skipping (diagnostic)
E9 amd64 runtime within limits
E10 runtime CPU <5% of makespan
""",
"13_RWX_WINNING_ARCHITECTURES/15_RED_TEAM_AND_FAILURE_SCENARIOS.md": """# RED TEAM
R1 build overrun -> H2 degrades to C+E+F or A+E+F
R2 Tier 3/4 over-trigger >30% -> precision gain evaporates
R3 name cascade on sqlglot common identifiers -> over-selection
R4 unseen change kind defeats fallback -> extend fixture map to all non-Python artifacts
R5 CPU charge exceeds makespan savings -> precompute more at build time
R6 overfit to 30 samples -> E5 is the real gate
Strongest counterargument: complexity is a tax; A+E+F might win on reliability
""",
"13_RWX_WINNING_ARCHITECTURES/09_CPU_AND_RUNTIME_OPTIMIZATION.md": """# CPU AND RUNTIME OPTIMIZATION
Key tradeoff: analysis richness vs. runtime CPU charge.
All heavy analysis at build time (allowed 10 min, no runtime network).
Runtime: patch parse + two lookups per symbol + LPT. Target <5% of makespan.
If E10 shows CPU >5%, simplify: precompute more, or drop graph BFS to lookup-only.
Avoid process creation; single Python process.
Compact JSON serialization with zlib optional.
""",
"13_RWX_WINNING_ARCHITECTURES/08_WORKER_SCHEDULING_ARCHITECTURE.md": """# WORKER SCHEDULING
Options: A=k1, B=fixed8, C=adaptive, D=cost-aware, E=greedy LPT, F=duration-improved.
Adopted: C with E as LPT implementation. Enumerate k=1..8, pick min(makespan+2000k).
Theoretical: C/E dominates all fixed-k. For selected set with total D and max L < 20s, optimal k is small.
Cost of spawning processes is 2s per nonempty worker. Small sets should use k=1.
Tie-break: prefer smaller k (fewer process spawns, lower CPU).
""",
"05_DECISION_LEDGER/DECISIONS.md": """# DECISIONS
D01 Research Lead role.
D02 Track locked RWX.
D03 Withdraw fabricated P03 numbers.
D04 Zero-miss criterion.
D05 Coverage-first + conservative fallback, amd64 validated.
D06 7 skills activated, 22 ignored.
D07 Primary selector hypothesis: coverage + NameRTS-style graph + fallback + LPT. Prioritization rejected.
D08 Primary development harness = Claude Code. Hooks enforce zero-miss gate.
D09 Primary architecture = H2 (D1+E+F). Backup = H1, then A+E+F. All designs ARCHITECTURE HYPOTHESIS unbuilt.
""",
"06_RISK_REGISTER/RISKS.md": """# RISKS
R1 No live source fetched.
R2 P03 fabrication (corrected).
R3 amd64 build may exceed 10 min.
R4 Fallback under-expansion -> 300s penalty.
R5 Graph >20MB.
R6 Council overhead.
R9 Coverage build may exceed 10 min.
R10 Name graph cascade may over-select.
R11 Claude Code hook system may not support external scorer integration.
R12 Graphify may miss sqlglot dynamic constructs.
R13 H2 build-time overrun (two artifacts in 10 min).
R14 Fallback over-trigger (Tier 3/4 >30%).
R15 Name cascade (mitigated by choosing AST graph over NameRTS if E8 shows cascade).
R16 Tier 4 may miss novel artifact type.
""",
"07_PROTOCOL_LOG/EXECUTION_HISTORY.md": """# LOG
P01 COMPLETE 2026-11-21
P02 COMPLETE 2026-11-21 (FROM PASTED PROTOCOL only)
P03 WITHDRAWN (fabricated numbers removed)
P04 COMPLETE 2026-11-21 (DESIGN PROPOSAL)
P05 COMPLETE 2026-11-21 (primary sources per protocol)
P06 COMPLETE 2026-11-21 (Claude Code recommended)
P07 COMPLETE 2026-11-21 (5 architectures + 2 hybrids; H2 recommended; weighted score 8.55/10)
""",
}

manifest = {"agent_id": "A1", "protocols": ["P01","P02","P03 (withdrawn)","P04","P05","P06","P07"], "zip_created": True, "files": list(files.keys()) + ["MANIFEST.json"]}
files["MANIFEST.json"] = json.dumps(manifest, indent=2)

root = "PHASE1_AGENT_A1"
for path, content in files.items():
    full = os.path.join(root, path)
    parent = os.path.dirname(full)
    if parent: os.makedirs(parent, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f: f.write(content)

zipname = "AGENT_A1_PHASE1_P07.zip"
with zipfile.ZipFile(zipname, "w", zipfile.ZIP_DEFLATED) as z:
    for dirpath, _, filenames in os.walk(root):
        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            z.write(fp, os.path.relpath(fp, "."))
print("Created " + zipname)
```

**Status: P07 COMPLETE. AWAITING P08 OR CENTRAL ORCHESTRATOR INSTRUCTION.**