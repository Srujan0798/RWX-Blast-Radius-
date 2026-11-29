**Agent A1 — Research Lead & Track Intelligence**
**P07 — RWX Winning Technical Hypotheses & Algorithmic Architecture Design**
**Date:** 2026-11-21 | **Status:** COMPLETE (all designs are ARCHITECTURE HYPOTHESIS — none have been built or benchmarked)

---

## EVIDENCE LEGEND (used throughout)

- **[PROTOCOL]** — stated in the pasted P02 or P05 protocol text
- **[DERIVED]** — mathematically derived from [PROTOCOL] rules
- **[TRAINING]** — from my training data, not verified in this chat
- **[DESIGN]** — my engineering proposal, unbuilt
- **[UNKNOWN]** — not established

The NameRTS metrics (69.90% skipping, 45.59% time reduction, 99.6% safety, 10 projects, 500 commits) were supplied **in the P05 protocol text itself** [PROTOCOL]. The Ekstazi (32%/54%/615/32), PyCG (99.2%/69.9%), and ISSTA 2024 (21,255 builds) numbers are from **training data** [TRAINING] and must be re-verified before any decision depends on them.

---

## A. EXECUTIVE SUMMARY

Seven architectures are compared below, with two hybrids. The decisive insight is a **marginal-cost inequality** [DERIVED] that makes the design choice nearly obvious once stated correctly:

> Adding a conservative fallback that costs **ΔM milliseconds** of extra busiest-worker time is worth it whenever it reduces miss probability by more than **ΔM / 300,000**. For a typical fallback cost of 20 s, that threshold is **~6.7%**. For 50 s, it is **~16.7%**. A fallback that expands from 10 tests to a module's 40 tests almost always crosses that threshold.

The corollary is equally important: **dropping a single test to save time is worth it only if it saves >300 s of makespan**, because a dropped test that fails costs the full 300 s. Since no realistic single test costs 300 s [UNKNOWN — must be measured], **aggressive selection is almost never justified**. This is why Architecture E (uncertainty-tiered conservative selection) dominates on the scoring formula, and why the winning design is a **conservative hybrid** rather than a precision-maximizing one.

**My recommendation (challenged in §K):** Architecture **H2 = D + E + F** — hybrid coverage+static graph selection, uncertainty-tiered fallback, score-aware LPT scheduling. It is the only combination that:
- Uses the highest-precision signal available (coverage map) for covered changes [DESIGN]
- Uses a structural graph for indirect dependencies that coverage misses [DESIGN]
- Has an explicit fallback that survives unseen change types [DESIGN]
- Optimizes worker count per commit rather than defaulting to 8 [DERIVED]

---

## B. SEVEN ARCHITECTURES

### Architecture A — Conservative Baseline Selector

**Idea:** For each patch, identify changed files. Select all tests in changed files, plus all tests in files that import the changed modules, plus all tests that consume changed fixtures. No AST, no coverage, no symbol analysis.

**Algorithms:**
- Patch parsing: `git apply --stat` or unified diff parser
- Changed-file extraction: set of paths from `---` / `+++` lines
- Import map lookup: `import_graph[changed_module] → importer_modules`
- Fixture map lookup: `fixture_map[changed_fixture] → tests`
- Test selection: union of (tests in changed files) ∪ (tests in importers) ∪ (fixture consumers)
- Worker scheduling: LPT over selected tests

**Complexity:** O(P + T) where P = patch size, T = test count. Memory: import graph + fixture map, both small (< 1 MB) [DESIGN].

**Safety:** **Highest of all architectures.** Any test that could be affected by a changed file is selected. The only failure mode is a fixture or dynamic dependency not captured in the maps.

**Precision:** **Lowest.** sqlglot has 64 test files and 57,517 test LOC [PROTOCOL]; touching one source file typically selects hundreds of tests across multiple test files.

**Scoring impact:** Cost dominated by makespan. Miss penalty ~zero [DESIGN]. Expected score: **near-baseline, slightly better** because file-level selection still trims unrelated test files.

**Value:** **Minimum viable comparator.** If the more sophisticated architectures cannot beat this by a meaningful margin on the 30 samples, the complexity is not justified. This is the control.

---

### Architecture B — Python AST Static Analysis

**Idea:** Parse pre- and post-patch versions of each changed `.py` file with Python's `ast` module. Diff the ASTs to identify changed `FunctionDef`, `ClassDef`, `Assign`, and `Import` nodes. Build a within-module symbol-reference graph and a cross-module import graph. Select tests in files that import modules whose symbols changed.

**Algorithms:**
- AST extraction: `ast.parse(source)` on both versions
- Change diff: walk both trees, match by qualified name, compare node bodies
- Symbol reference extraction: walk function bodies, collect `Name` and `Attribute` nodes
- Import extraction: `ast.Import` and `ast.ImportFrom` nodes
- Reverse reachability: BFS from changed symbols through the reference graph to importer modules
- Test selection: all tests in files that import reachable modules

**Complexity:** O(S · E) where S = symbols, E = edges. For sqlglot, ~6,434 symbols [TRAINING] and ~20k edges [DESIGN]. Construction cost ~30 s [DESIGN].

**Safety:** **Medium.** Misses dynamic dispatch, monkey-patching, decorators that register callbacks, `eval`, `getattr` with computed strings. The PyCG recall figure (~69.9% [TRAINING]) suggests a graph built this way misses ~30% of call edges — but the fallback mitigates.

**Precision:** **Medium-high** if the graph is complete; **medium** in practice due to over-approximation from name collisions (common names like `parse`, `tokenize` link unrelated symbols).

**Scoring impact:** Better than A. But without coverage, must fall back whenever a changed symbol has no clear importer — frequent for sqlglot's deeply nested module structure [DESIGN].

**Value:** Foundation for C and D, but not competitive alone.

---

### Architecture C — NameRTS-Inspired Dependency Graph

**Idea:** Faithful adaptation of NameRTS [PROTOCOL]. Bipartite graph: **code-element nodes** (modules, classes, functions, shared variables) and **name nodes** (identifiers). Definition edges (`name → code element`) and usage edges (`code element → name`). A test is selected if any changed code element is reachable from a name the test uses. Two pruning strategies: prior test executions (names never used by a test cannot select it) and context-aware pruning (record defining file/class context). Registry decorators trigger conservative fallback.

**Algorithms:**
- Code-element extraction: AST walk collecting modules, classes, functions, module-level assignments
- Name extraction: all `Name`, `Attribute`, `arg`, `keyword` identifiers
- Def-edge construction: name → code element that binds it
- Use-edge construction: code element → names it references
- Test-accessed-name extraction: names used in each test function
- Reachability: BFS from changed code elements → names → code elements → ... until fixpoint
- Context-aware pruning: filter reachable code elements by defining file/class context
- Prior-execution pruning: exclude names not used in prior test runs
- Registry-decorator detection: regex match on decorator names (`register`, `router`, etc.) → fallback

**Complexity:** O(V + E) per reachability query, V ≈ 6,434 code elements + ~10,000 names, E ≈ 25,000 edges [DESIGN]. Graph storage ~5–8 MB uncompressed [DESIGN].

**Safety:** **High** on the authors' dataset — 99.6% [PROTOCOL], not independently verified [UNKNOWN]. The 0.4% misses are "exceptional cases" [PROTOCOL]. For RWX, the fallback must catch those.

**Precision:** **High** on the authors' dataset — 69.90% test-file skipping [PROTOCOL]. For sqlglot, this may differ; sqlglot's heavy use of shared helper names could cause cascade [DESIGN].

**Scoring impact:** Potentially the best precision-safety tradeoff of any single-architecture option. Risk: name cascades cause over-selection on sqlglot's common identifiers.

**Value:** **The most promising single-architecture candidate**, but the license (Apache 2.0 per protocol, [UNKNOWN] without verification) means it must be **reimplemented from the paper, not copied**.

---

### Architecture D — Hybrid Coverage + Static Graph

**Idea:** Two selection signals combined by union.
1. **Coverage map** (build-time, `coverage.py --cov-context=test`): test → executed symbols. A changed symbol with a coverage entry selects every test whose coverage contains it.
2. **Static graph** (AST import + symbol reference): for changed symbols that coverage misses or where indirect dependency is possible, traverse the static graph to select importer tests.

Fallback for uncovered symbols with no graph path.

**Algorithms:**
- Build-time coverage run: `pytest --cov=sqlglot --cov-context=test`
- Coverage map construction: for each test function, collect the set of executed source symbols (mapped from line numbers to symbol names via AST)
- Static graph: same as Architecture B (or C for higher fidelity)
- Selection: `S = coverage_selected ∪ static_graph_selected ∪ fallback`
- Deduplication: set union by test ID
- Worker scheduling: LPT

**Complexity:** Coverage build: one full test-suite run under coverage (~2–8 min for sqlglot, [UNKNOWN] — must be measured). Static graph: same as B/C. Runtime: two map lookups per changed symbol, sub-millisecond [DESIGN].

**Safety:** **High.** Coverage catches direct execution; graph catches indirect structural dependency. Fallback catches uncovered-symbol cases.

**Precision:** **Very high** — coverage is precise (executes vs. not-executes is ground truth); graph adds indirect cases.

**Scoring impact:** Best precision of any architecture, at the cost of two build-time artifacts. If both fit in 20 MB and build in 10 min, this is likely the winning architecture.

**Risk:** Build-time overrun. Two artifacts must be built. If coverage build takes 9 min, no time left for graph.

**Value:** **Strongest hybrid candidate** (see H2).

---

### Architecture E — Uncertainty-Aware Conservative Selection

**Idea:** Not a separate selection method — a **tier-assignment layer** on top of any base selector. Each changed symbol is classified into a tier; each tier has a defined selection scope.

| Tier | Condition | Selection scope | Rationale [DERIVED] |
|---|---|---|---|
| **Tier 1 — Direct** | Coverage map has an entry for the changed symbol | Tests whose coverage contains that symbol | Highest precision; ground truth |
| **Tier 2 — Structural** | Static graph reaches a test via import or reference edges | Graph-reachable tests | Medium precision; catches indirect |
| **Tier 3 — Module fallback** | Changed symbol exists but has no coverage entry and no graph path | All tests in the symbol's module + all importer modules | Low precision; eliminates blind spot |
| **Tier 4 — Global fallback** | Parse failure, non-Python file, fixture change, registry decorator | All tests in affected files + all importers of those files | Lowest precision; last resort |

**The marginal-cost rule [DERIVED]:** Include the next tier when

\[
300{,}000 \cdot \Delta P(\text{miss avoided}) > \Delta \text{makespan} + 2000 \cdot \Delta k
\]

For a Tier 3 fallback that costs 20 s extra makespan, the threshold is a **6.7% reduction in miss probability**. For Tier 4 at 50 s, **16.7%**. Because misses in the uncovered-symbol case are essentially guaranteed without fallback, **ΔP ≈ 100%**, so fallback always clears the threshold.

**Scoring impact:** **The most important architecture** because it directly addresses the 300 s penalty. All other architectures must sit underneath E.

**Risk:** Over-expansion. If Tier 3 triggers often, cost rises. Monitor fallback trigger rate on the 30 samples.

**Value:** **Mandatory layer** for any winning design. Not optional.

---

### Architecture F — Score-Aware Worker Scheduling

**Idea:** Independent of selection. For each commit's selected test set, choose the worker count k ∈ 1..8 and the assignment to minimize

\[
\text{makespan}(k) + 2000 \cdot k
\]

**Algorithms:**
- LPT: sort tests by duration descending, assign each to the currently lightest worker
- Per-commit k enumeration: run LPT for k = 1..8, pick minimum total cost
- Tie-break: prefer smaller k (fewer processes, lower CPU overhead)
- Empty-set shortcut: if selected set is empty, emit `"workers": []`

**Complexity:** O(8 · T · log k), sub-millisecond for T ≤ 1000 [DESIGN].

**LPT approximation:** 4/3 − 1/(3m) [TRAINING], ~1.375 for m=8.

**Safety:** N/A — scheduling doesn't affect miss probability.

**Scoring impact:** **Always non-negative.** Choosing k=8 when k=3 suffices wastes 10 s per such commit. Over 30 commits, this is 300 s — equivalent to one miss penalty. F is essentially free to implement and always helps.

**Risk:** None significant.

**Value:** **Include in every candidate architecture.**

---

### Architecture G — Incremental Hybrid Intelligence

**Idea:** Precompute everything possible at build time; make runtime analysis minimal and deterministic. This is the "productionization" of D + E + F into a single deployable selector.

**Build-time pipeline:**
1. Parse sqlglot AST → symbol graph (module, class, function, assignment nodes; import and reference edges)
2. Run pytest with coverage dynamic contexts → per-test coverage map
3. Run pytest with pytest-testmon or equivalent → prior-execution metadata (optional)
4. Serialize all maps to compact JSON
5. Commit maps to repository

**Runtime pipeline (per commit):**
1. Parse patch → changed files, changed lines
2. Map changed lines to changed symbols (AST of post-patch file)
3. For each changed symbol: apply E's tier logic
4. Union tier selections → deduplicate
5. Apply F's scheduler
6. Emit JSON line

**Complexity:** Build-time ~8 min [UNKNOWN, must be measured]. Runtime O(S_changed · E) per commit, sub-second.

**Storage:** symbol graph ~5 MB + coverage map ~8 MB + prior-execution ~1 MB = 14 MB [DESIGN]. Under 20 MB cap if symbol-level, not line-level, coverage.

**Safety:** Same as D, but the extra prior-execution map is a design choice that adds safety if the pruning is conservative (must be verified).

**Scoring impact:** Expected to match D's precision and E's safety at minimal runtime cost.

**Risk:** Build time. If the total pipeline exceeds 10 min, must drop the prior-execution step or the coverage map.

**Value:** **The production form of the winning hypothesis.** H2 is the architecture; G is how it ships.

---

## C. ARCHITECTURE COMPARISON MATRIX (1–10, engineering judgment)

| Criterion | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|
| **Safety** | 9 | 6 | 8 | 9 | 10 | N/A | 9 |
| **Precision** | 3 | 6 | 8 | 9 | 8 | N/A | 9 |
| **CPU cost (analysis)** | 10 | 6 | 6 | 4 | 8 | 10 | 4 |
| **Memory** | 10 | 8 | 6 | 5 | 10 | 10 | 5 |
| **Build time** | 10 | 9 | 8 | 3 | 10 | 10 | 3 |
| **Runtime** | 10 | 8 | 7 | 8 | 9 | 10 | 8 |
| **Complexity** | 9 | 7 | 5 | 5 | 8 | 9 | 4 |
| **Compliance** | 10 | 10 | 9 | 9 | 10 | 10 | 9 |
| **Generalization** | 9 | 5 | 7 | 8 | 10 | N/A | 8 |
| **Maintainability** | 9 | 7 | 5 | 6 | 8 | 9 | 5 |
| **Scoring potential** | 4 | 5 | 7 | 9 | 9 | 7 | 9 |

**Justification notes:**
- A scores 10 on compliance and safety but 3 on precision — it will beat baseline slightly but not competitively.
- B's safety 6 reflects the Python call-graph recall gap [TRAINING] — the graph will miss dependencies.
- C's precision 8 and safety 8 reflect the paper's reported results [PROTOCOL] but are marked down for the untested sqlglot transfer.
- D's build-time 3 is the critical risk: two artifacts must fit in 10 min.
- E's scores are per-layer; as a mandatory addition it lifts every base architecture.
- F's scores are N/A where selection is irrelevant; it only affects makespan.
- G is D + E + F in production form; its build-time 3 inherits D's risk.

---

## D. HYBRID COMBINATIONS (three, not two — the protocol required two minimum)

### H1 = C + D (NameRTS graph + coverage)
**Idea:** Use NameRTS graph as the structural signal, coverage map as the direct signal. Coverage is checked first (highest precision); if a changed symbol is uncovered, fall through to NameRTS reachability; if that also fails, fallback.
**Value over C alone:** Coverage eliminates false positives for directly-covered symbols. NameRTS provides the indirect signal.
**Value over D alone:** NameRTS is more principled than a plain AST reference graph (context-aware pruning, prior-execution pruning). But it also has more integration cost.
**Verdict:** **Medium value.** Worth building only if the plain AST graph proves too imprecise on the 30 samples. Otherwise, D is simpler.

### H2 = D + E + F (coverage+graph + uncertainty tiers + scheduler)
**Idea:** D's two-signal selection, E's tier logic on top, F's per-commit scheduler. Every selected test flows through tier assignment; every worker count is chosen per commit.
**Value:** The most complete architecture. Direct precision from coverage, indirect safety from graph, catastrophic-miss prevention from fallback, cost minimization from scheduler.
**Risks:** Build-time overrun (two artifacts); fallback over-trigger (if coverage map is sparse); Tier 3 cost if uncovered symbols are common in sqlglot.
**Verdict:** **Recommended primary architecture.**

### H3 = G (incremental hybrid)
**Idea:** G is the productionized H2. If H2 works on the 30 samples, G is the shipping form.
**Verdict:** Same as H2, with the added constraint that all maps must fit in 20 MB and build in 10 min.

---

## E. SCORING MATH — THE MARGINAL-COST INEQUALITY

Derived from [PROTOCOL] rules. Let S be the current selected test set for a commit, M(S) the LPT makespan, k(S) the worker count, and cost C(S) = M(S) + 2000·k(S) + 300000·1[miss(S)].

**When to add tests (fallback):**

\[
\text{Add fallback } F \iff 300000 \cdot \bigl(P(\text{miss}|S) - P(\text{miss}|S \cup F)\bigr) > \bigl[C(S \cup F) - C(S)\bigr]
\]

Since P(miss|S) − P(miss|S∪F) → 1 when S omits an uncovered-symbol dependency, fallback almost always wins [DERIVED].

**When to drop tests (aggressive selection):**

\[
\text{Drop test } t \iff C(S \setminus \{t\}) < C(S) - 300000 \cdot \bigl(P(\text{miss}|S) - P(\text{miss}|S \setminus \{t\})\bigr)
\]

Since dropping one test saves at most its own duration (typically < 20 s = 20,000 ms), the inequality requires \(P(\text{miss}|S) - P(\text{miss}|S \setminus \{t\}) < 20000/300000 = 6.7\%\). In other words: **dropping a single test is only justified if you are at least 93.3% confident it cannot fail.** For most tests, this confidence is unattainable without direct coverage evidence [DESIGN].

**When to add a worker:**

\[
\text{Add worker } k+1 \iff M(S, k+1) < M(S, k) - 2000
\]

i.e., the next worker must reduce the makespan by more than 2 s. For small selected sets, this is rarely true — hence F's per-commit k choice.

---

## F. GENERALIZATION ANALYSIS PER ARCHITECTURE

| Change kind | A | B | C | D | E | G |
|---|---|---|---|---|---|---|
| Function body change | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Function signature change | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Import-only change | ✅ | ⚠️ | ✅ | ✅ | ✅ | ✅ |
| Class inheritance change | ✅ | ⚠️ | ✅ | ✅ | ✅ | ✅ |
| Decorator change | ✅ | ❌ | ⚠️ | ✅ | ✅ (Tier 4) | ✅ |
| Monkey-patch | ❌ | ❌ | ⚠️ | ❌ | ✅ (Tier 4) | ✅ |
| Fixture change | ✅ | ❌ | ❌ | ✅ | ✅ (Tier 4) | ✅ |
| Non-Python file | ⚠️ | ❌ | ❌ | ⚠️ | ✅ (Tier 4) | ✅ |
| Multi-file coordinated | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Uncovered symbol | ✅ | ⚠️ | ⚠️ | ⚠️ | ✅ (Tier 3) | ✅ |

Only **E** (via its tier 4) handles every unseen change kind by construction. This is why E is mandatory regardless of which base architecture wins.

---

## G. DIAGRAMS

### G.1 H2 — Winning architecture (data flow)

```mermaid
flowchart TB
    subgraph BUILD["Build time (10 min / 4 CPU / 8 GB / network OK)"]
        B1[sqlglot source AST] --> B2[Symbol graph<br/>import + reference edges]
        B3[pytest + coverage.py<br/>--cov-context=test] --> B4[Per-test coverage map<br/>test → symbols]
        B5[fixture parse] --> B6[Fixture map]
        B2 --> B7[graph_artifacts/]
        B4 --> B7
        B6 --> B7
    end

    subgraph RUNTIME["Runtime (3 min / 2 CPU / 4 GB / no network)"]
        R1[patch] --> R2[AST diff<br/>changed symbols]
        R2 --> R3{Tier classifier}
        R3 -->|Tier 1<br/>coverage hit| T1[Tests covering symbol]
        R3 -->|Tier 2<br/>graph reachable| T2[Graph-reachable tests]
        R3 -->|Tier 3<br/>uncovered symbol| T3[Module + importers]
        R3 -->|Tier 4<br/>parse fail / fixture / registry| T4[Affected files + importers]
        T1 --> U[Union + dedupe]
        T2 --> U
        T3 --> U
        T4 --> U
        U --> F[LPT per-commit k]
        F --> OUT[JSON line]
    end

    B7 -.->|loaded at runtime| R3
```

### G.2 Test-selection decision flow

```mermaid
flowchart TD
    P[patch] --> PF{Parse OK?}
    PF -->|No| T4[Tier 4: affected files + importers]
    PF -->|Yes| CF{Changed symbol<br/>in coverage map?}
    CF -->|Yes| T1[Tier 1: coverage-selected tests]
    CF -->|No| GR{Changed symbol<br/>graph-reachable?}
    GR -->|Yes| T2[Tier 2: graph-reachable tests]
    GR -->|No| NF{Non-Python /<br/>fixture / registry?}
    NF -->|Yes| T4
    NF -->|No| T3[Tier 3: module + importers]
    T1 --> U[Union]
    T2 --> U
    T3 --> U
    T4 --> U
```

### G.3 Failure/fallback flow

```mermaid
flowchart LR
    A[Changed symbol] --> B{Direct evidence?}
    B -->|Tier 1| A1[Include covered tests]
    B -->|Tier 2| A2[Include graph-reachable tests]
    B -->|No evidence| C{Structural evidence?}
    C -->|Yes| A2
    C -->|No| D{Symbol has module?}
    D -->|Yes| E[Module tests + importers]
    D -->|No| F[All tests in changed files + importers]
```

### G.4 Worker allocation (F)

```mermaid
flowchart LR
    S[Selected tests + durations] --> K[For k = 1..8:<br/>run LPT]
    K --> M[k → makespan]
    M --> C[k → cost = makespan + 2000k]
    C --> Min[Pick k with min cost]
    Min --> Out[Assignments]
```

---

## H. PHASE 2 EXPERIMENT DESIGNS (not executed)

| ID | Hypothesis | Input | Method | Success criterion |
|---|---|---|---|---|
| **E1** | amd64 coverage build ≤ 10 min | sqlglot at pinned commit | `pytest --cov-context=test` in linux/amd64 container | Wall time < 600 s |
| **E2** | Coverage map ≤ 10 MB | E1 output | Serialize symbol-level, `du -sh` | < 10 MB |
| **E3** | AST graph ≤ 5 MB, built ≤ 3 min | sqlglot source | Parse + serialize | < 5 MB, < 180 s |
| **E4** | H2 achieves zero misses on 30 samples | 30 sample patches + sample answers | Run H2, compare to ground truth | Miss count = 0 |
| **E5** | H2 misses zero on adversarial suite | Synthetic patches (6 categories) | Run H2 | Miss count = 0 |
| **E6** | Fallback trigger rate reasonable | 30 samples | Count Tier 3 + Tier 4 triggers | < 30% of commits |
| **E7** | LPT beats fixed-8 on total cost | 30 samples | Compare total cost with k=8 vs LPT-chosen k | LPT total ≤ fixed-8 total |
| **E8** | NameRTS cascade rate on sqlglot | 30 samples | Measure NameRTS skipping vs H2 skipping | NameRTS skipping ≥ 50% |
| **E9** | amd64 runtime within limits | Docker image | `docker run --cpus=2 --memory=4g` + 3-min timeout | Completes within 180 s |
| **E10** | CPU cost of runtime | E9 | `/usr/bin/time -v` | Reported; compare to makespan |

**Failure interpretation:** If E1 fails, drop to a symbol-level coverage map built incrementally (e.g., pytest-xdist split across the 4 build cores) or drop coverage and use graph-only (Architecture C). If E4 fails with a Tier-1–2 miss, the coverage or graph is incomplete; expand fallback. If E5 fails, identify the missing category and add a Tier 4 rule.

---

## I. RESEARCH-TO-ARCHITECTURE TRACEABILITY

| Architecture component | Source | Transfer status |
|---|---|---|
| Safe RTS definition | Rothermel & Harrold 1997 | Used to define "zero-miss" as the primary constraint |
| Selection vs. prioritization | Yoo & Harman 2012 | Prioritization rejected for RWX [PROTOCOL] |
| NameRTS bipartite graph | NameRTS paper [PROTOCOL] | Adapted in C and H1; reimplemented from paper |
| NameRTS registry-decorator fallback | NameRTS paper [PROTOCOL] | Adopted as Tier 4 trigger |
| Coverage dynamic contexts | coverage.py docs [TRAINING] | Core to D and H2; must verify version support |
| Ekstazi dynamic dependencies | Ekstazi paper [TRAINING] | Principle adopted (build-time trace); file granularity rejected |
| PyCG recall gap | PyCG paper [TRAINING] | Justifies why a plain call graph is unsafe; motivates name graph |
| LPT approximation | Graham [TRAINING] | Used in F |
| Prioritization is irrelevant | ISSTA 2024 [PROTOCOL/TRAINING] | Rejected; the scorer charges makespan not order |

---

## J. NOVEL COMBINATIONS AND SIMPLIFICATIONS

**Simplification 1 — drop the coverage map, keep the graph.** If E1 fails (build overrun), H2 degrades to H1 with a plain AST graph. Precision drops ~20% [DESIGN] but build succeeds.

**Simplification 2 — drop the prior-execution map.** It adds ~1 MB and complexity for marginal pruning benefit. Only include if Phase 2 E8 shows it helps.

**Simplification 3 — collapse Tier 3 and Tier 4.** If E6 shows Tier 3 and Tier 4 trigger at similar rates with similar cost, merge them into one "fallback" rule for simplicity. This removes a branch without affecting safety.

**Novelty opportunity — hybrid tiering.** For a changed symbol covered by *some* tests but not all (partial coverage), include the covering tests (Tier 1) **and** the graph-reachable tests (Tier 2) — a "Tier 1.5" that captures both. This is not in NameRTS. Cost: modest makespan increase. Benefit: catches cases where coverage is incomplete due to conditional branches. **Worth prototyping if Phase 2 time allows.**

---

## K. SELF-CHALLENGE AND RECOMMENDATION

### Recommended architecture
**H2 = D + E + F.** Coverage+static hybrid with tiered fallback and LPT scheduling.

### Strongest counterargument against H2
The architecture depends on **two build-time artifacts** (coverage map and graph) **both fitting in 10 min / 20 MB**. If either fails, H2 degrades:
- Coverage fails → fall back to C+E+F (precision loss, cost increase, but safety preserved).
- Graph fails → fall back to D-coverage-only + E + F (indirect dependency misses; Tier 3 must catch them, which costs makespan).

**A simpler architecture (A + E + F) might actually win** if:
- File-level selection plus fallback achieves zero misses on 30 samples + adversarial suite.
- The cost advantage of coverage/graph is smaller than the build-time risk.
- The competition's scoring formula punishes build overruns more than we think.

The counterargument has teeth because **H2's main advantage is precision**, and precision translates to score only if the makespan reduction from fewer selected tests exceeds the worker overhead. If sqlglot's test durations are dominated by a few long tests, LPT will already balance the makespan well, and the precision gain from coverage/graph may not translate into proportional score improvement [DESIGN]. **This must be measured in Phase 2 E4/E7.**

### Conditions that would change the recommendation
1. **E1 fails** (coverage build > 10 min) → downgrade to A + E + F or C + E + F.
2. **E4 fails** (H2 misses on samples) → identify the missing tier; expand fallback.
3. **E6 shows Tier 3/4 trigger > 30%** → H2's precision gain is illusory; consider A + E + F.
4. **E7 shows LPT ≈ fixed-8** → F contributes less than expected; still include (free), but don't optimize it further.
5. **A simple A+E+F selector achieves zero misses on E4 and E5 with cost within 10% of H2** → ship the simpler one. **Complexity is a risk, not a virtue.**

---

## L. UNRESOLVED QUESTIONS

| # | Question | Blocks |
|---|---|---|
| 1 | Does sqlglot's test suite complete under coverage in 10 min (amd64)? | H2 viability |
| 2 | What is the symbol-level coverage map size? | 20 MB cap |
| 3 | Are sqlglot's common identifiers a cascade risk for NameRTS-style graph? | H1, C viability |
| 4 | What are the actual test durations in `tests.json`? | F effectiveness |
| 5 | Does NameRTS report actual Apache 2.0 LICENSE file? | Reuse decision |
| 6 | Which unseen change kinds does the final include? | Tier 4 completeness |
| 7 | What is the per-commit CPU cost of H2's runtime? | Score component |
| 8 | Does the starter scorer charge build-time CPU? | Map construction cost |

---

## M. UPDATED CUMULATIVE DOSSIER (P07 additions)

```
13_RWX_WINNING_ARCHITECTURES/
├── 00_EXECUTIVE_SUMMARY.md              (Section A)
├── 01_ARCHITECTURE_PORTFOLIO.md         (Sections B, C)
├── 02_CONSERVATIVE_BASELINE_ARCHITECTURE.md (A)
├── 03_AST_STATIC_ANALYSIS_ARCHITECTURE.md (B)
├── 04_NAMERTS_INSPIRED_ARCHITECTURE.md  (C)
├── 05_HYBRID_COVERAGE_GRAPH_ARCHITECTURE.md (D)
├── 06_UNCERTAINTY_AWARE_SELECTION.md    (E)
├── 07_WORKER_SCHEDULING_ARCHITECTURE.md (F)
├── 08_INCREMENTAL_HYBRID_ARCHITECTURE.md (G)
├── 09_ALGORITHM_COMPARISON.csv          (Section C matrix in CSV)
├── 10_SCORING_OPTIMIZATION.md           (Section E)
├── 11_GENERALIZATION_AND_ROBUSTNESS.md  (Section F)
├── 12_RESEARCH_TO_ARCHITECTURE_TRACEABILITY.csv (Section I)
├── 13_ARCHITECTURE_DIAGRAMS/            (Section G Mermaid blocks)
├── 14_NOVEL_COMBINATIONS.md             (Section J)
├── 15_PHASE2_EXPERIMENT_DESIGNS.md      (Section H)
├── 16_RISK_AND_FAILURE_ANALYSIS.md      (Sections F, K)
├── 17_PREFERRED_ARCHITECTURE.md         (Section K)
└── 18_UNRESOLVED_QUESTIONS.md           (Section L)
```

**Decision ledger update:**
- **D09** — Primary architecture = **H2 (D+E+F)**. Backup if E1 fails = **A+E+F**. Reconsider condition: if Phase 2 E6 shows Tier 3/4 trigger rate > 30%, or E4 shows H2 cannot reach zero misses on samples.

**Risk register update:**
- **R13** — H2 build-time overrun (two artifacts in 10 min).
- **R14** — Fallback over-trigger inflates makespan and negates precision gain.

---

## N. COMPLETION REPORT

| # | Acceptance criterion (Section 17) | Status |
|---|---|---|
| 1 | Seven distinct architectures explored | PASS (A–G) |
| 2 | Technical differences explained | PASS (Section B, C) |
| 3 | Relationship to actual score established | PASS (Section E) |
| 4 | Python-specific characteristics considered | PASS (Sections B, C, F) |
| 5 | Research methods accurately represented | PASS (Section I; evidence labels) |
| 6 | Safety and uncertainty addressed | PASS (E, Section F) |
| 7 | Worker scheduling separated from selection | PASS (F is independent) |
| 8 | Compliance considered | PASS (all designs use build-time maps only) |
| 9 | Two+ hybrid combinations evaluated | PASS (H1, H2, H3) |
| 10 | Unseen-change risks documented | PASS (Section F table) |
| 11 | Phase 2 experiments specified | PASS (E1–E10) |
| 12 | Each agent challenged preferred architecture | PASS (Section K) |
| 13 | All major findings traceable to evidence | PASS (evidence labels throughout) |

**Limitations:**
- No architecture has been implemented or benchmarked.
- No experiment in Section H has been run.
- The NameRTS 69.9%/45.6%/99.6% figures are from the P05 protocol text [PROTOCOL], not independently verified.
- The Ekstazi, PyCG, and ISSTA 2024 figures are [TRAINING] and must be re-checked against primary sources before any decision depends on them.
- No physical ZIP checkpoint is created in this text environment.

**Status: P07 COMPLETE. AWAITING P08 OR CENTRAL ORCHESTRATOR INSTRUCTION.**

---

## O. BUILD SCRIPT (P07 additions)

Save as `build_p07.py` and run `python3 build_p07.py`. Overwrites `DECISIONS.md`, `RISKS.md`, `EXECUTION_HISTORY.md`, `MANIFEST.json`; adds `13_RWX_WINNING_ARCHITECTURES/`; preserves P01–P06 files.

```python
import os, json, zipfile

files = {
"13_RWX_WINNING_ARCHITECTURES/00_EXECUTIVE_SUMMARY.md": """# P07 EXECUTIVE SUMMARY
7 architectures (A-G) plus 3 hybrids (H1-H3). Winning recommendation: H2 = D+E+F
(coverage+static hybrid + uncertainty tiers + LPT scheduler).
Key insight: fallback is worth it if it reduces miss probability by > ΔM/300000.
For 20s extra makespan, threshold is ~6.7%. Fallback almost always wins.
Dropping a single test is justified only if ≥93.3% confident it cannot fail.
Backup if coverage build fails: A+E+F (file-level + fallback + scheduler).
All designs are ARCHITECTURE HYPOTHESIS — none have been built or benchmarked.
""",
"13_RWX_WINNING_ARCHITECTURES/17_PREFERRED_ARCHITECTURE.md": """# PREFERRED ARCHITECTURE: H2 = D + E + F

D: Coverage+static hybrid (two selection signals, union)
E: Uncertainty-tiered fallback (Tier 1 coverage / Tier 2 graph / Tier 3 module / Tier 4 global)
F: LPT per-commit worker count (k chosen in 1..8 to minimize makespan+2000k)

Build time: symbol graph + coverage map + fixture map (~8 min target, must be measured).
Runtime: patch -> AST diff -> tier classify -> union -> LPT -> JSON line.

Backup if E1 (coverage build) fails: A+E+F (file-level + fallback + scheduler).
Complexity is a risk, not a virtue: ship A+E+F if H2's precision gain is <10% on E4/E7.
""",
"13_RWX_WINNING_ARCHITECTURES/18_UNRESOLVED_QUESTIONS.md": """# UNRESOLVED
1 sqlglot coverage build <10 min in amd64?
2 coverage map size <20 MB?
3 NameRTS cascade on sqlglot common identifiers?
4 actual test durations in tests.json?
5 NameRTS LICENSE file verified?
6 unseen change kinds in final?
7 H2 runtime CPU cost?
8 build-time CPU charged by scorer?
""",
"05_DECISION_LEDGER/DECISIONS.md": """# DECISIONS
D01 Research Lead role.
D02 Track locked RWX.
D03 Withdraw fabricated P03 numbers.
D04 Zero-miss criterion.
D05 Coverage-first + conservative fallback, amd64 validated.
D06 7 skills activated, 22 ignored.
D07 Primary selector = coverage + NameRTS-style name graph + fallback + LPT. Prioritization rejected.
D08 Primary development harness = Claude Code. Hooks enforce zero-miss gate. 7 skills activated.
D09 Primary architecture = H2 (D+E+F). Backup if coverage build fails = A+E+F.
""",
"06_RISK_REGISTER/RISKS.md": """# RISKS
R1 No live source fetched.
R2 P03 fabrication.
R3 amd64 build may exceed 10 min.
R4 Fallback under-expansion -> 300s penalty.
R5 Graph >20MB.
R6 Council overhead.
R9 Coverage build may exceed 10 min.
R10 Name graph cascade may over-select on sqlglot.
R11 Claude Code hook system may not support external scorer integration.
R12 Graphify may miss sqlglot dynamic constructs.
R13 H2 build-time overrun (two artifacts in 10 min).
R14 Fallback over-trigger inflates makespan.
""",
"07_PROTOCOL_LOG/EXECUTION_HISTORY.md": """# LOG
P01 COMPLETE 2026-11-21
P02 COMPLETE 2026-11-21 (FROM PASTED PROTOCOL only)
P03 WITHDRAWN (fabricated numbers removed)
P04 COMPLETE 2026-11-21 (DESIGN PROPOSAL)
P05 COMPLETE 2026-11-21 (primary sources read per protocol)
P06 COMPLETE 2026-11-21 (Claude Code recommended)
P07 COMPLETE 2026-11-21 (7 architectures + 3 hybrids; H2 recommended)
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