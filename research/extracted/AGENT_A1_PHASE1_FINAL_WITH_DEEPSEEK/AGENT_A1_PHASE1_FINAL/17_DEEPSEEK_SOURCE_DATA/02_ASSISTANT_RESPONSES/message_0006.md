Based on the official scoring rules and the technical research, here is the blueprint. The core architecture is settled: **a build-time graph pipeline that produces conservative, risk-tiered test selections, with a deterministic scheduling layer.** Everything below is structured as sequential **protocols** — you run one, pass its gate, then move to the next. Your boss's protocols can be slotted in at any protocol boundary as a **dual-track integration checkpoint**.

---

# BLAST RADIUS — MASTER BLUEPRINT & PROTOCOL ROADMAP

## The one constraint that shapes everything

The scoring formula is brutal in one specific way: **a missed commit costs 300 seconds** — more than the entire runtime of most individual test suites. The baseline is 1,614.1 seconds. A selector that misses even **two** commits on a batch of 30 adds 600 seconds of penalty. That means the winning selector is not the one that runs the fewest tests. It is the one that **never misses a failing test while running meaningfully fewer than all of them.** Every protocol below is designed around that asymmetry.

The rules also give you the escape hatch: **maps built from the pinned commit (coverage, imports, fixtures) are explicitly allowed**. You are forbidden only from building a lookup table from patches to failing tests. The architecture must be **graph-derived, not memorized.**

---

## PHASE 0 — FOUNDATION (before any selector code)

### PROTOCOL 0: Environment & Baseline Reproduction

**Objective:** Prove the starter kit runs and reproduce the 1,614.1 s baseline on the 30 sample commits.

**Inputs:** `blast-radius-sample.tar.gz` from the track page. Docker, `make`, Python 3.9+.

**Steps:**
1. Unpack into an empty directory. Run `make sample` exactly as instructed.
2. Confirm the starter selector prints one JSON line per commit to stdout and logs to stderr.
3. Score the output with the bundled local scorer. Record the total simulated seconds, CPU seconds, and missed-commit count.
4. Verify the runtime limits: 2 CPU / 4 GB RAM / 3-minute batch. Your local reproduction must respect these even though your Mac has more resources.

**Acceptance gate:** Baseline total is approximately **1,614.1 s** (within rounding), with **zero missed commits** (the starter runs every test, so it cannot miss). If the baseline does not reproduce, stop and diagnose the environment before proceeding.

**Deliverable:** `BENCHMARK_LEDGER` entry #0: `commit=starter, total=1614.1s, missed=0, cpu=X s`.

---

### PROTOCOL 1: Rule & Scoring Contract Lock

**Objective:** Freeze a machine-readable contract of every rule that can invalidate a submission, so no later protocol violates it silently.

**Lock these facts (verified from official sources):**

| Contract item | Value | Source |
|---|---|---|
| Output format | One JSON line per commit; `{"commit":"...","workers":[[...],...]}`; `"workers":[]` = run nothing |  |
| Max workers | 8 |  |
| Cost per commit | busiest worker test seconds + **2 s per worker** + 300 s per missed test + CPU seconds |  |
| Miss definition | pytest failure, error, timeout, or **file cannot be imported** |  |
| Comment-only patches | **Not promised to be harmless** — treat conservatively |  |
| Repository size cap | 20 MB; no Git LFS/submodules |  |
| Build resources | 4 cores, 8 GB RAM, 10 minutes, network allowed |  |
| Runtime resources | 2 cores, 4 GB RAM, 3 min batch / 4.5 min final; **no network**; read-only disk; 64 MB `/tmp`; 256 processes |  |
| Allowed lookup | Maps from pinned commit (coverage, imports, fixtures) |  |
| Forbidden lookup | Table from patch (or kind of edit) to failing tests |  |
| Tie-break | Earlier submission wins; final uses 5 runs, middle total |  |

**Acceptance gate:** Every team member can recite the **300-second miss penalty** and the **no-patch-to-test-lookup rule** without checking notes. No selector design that relies on memorized patch→test mappings proceeds past this gate.

**Deliverable:** `DECISION_LEDGER` entry: “Scoring contract locked. All subsequent protocols must produce selections via graph reachability or deterministic static analysis, never via patch-pattern lookup.”

---

## PHASE 1 — GRAPH ENGINEERING (the engine of the selector)

### PROTOCOL 2: AST Change Extraction

**Objective:** For any unified diff against sqlglot commit `eb11aec`, extract the set of **changed code elements** (functions, classes, module-level names, imports) as structured data.

**Why sqlglot’s own AST matters:** sqlglot parses SQL into an AST and provides `walk`, `find`, and `find_all` for traversal. The AST diff functionality can be used to compare expressions structurally, which is more robust than line-based diff for SQL-level changes. For Python source changes (sqlglot is pure Python), you will parse the patched Python files with Python’s `ast` module; for SQL expression changes inside those files, sqlglot’s AST diff provides the semantic delta.

**Two-tier extraction:**
- **Python AST tier:** Parse the pre- and post-patch versions of each changed `.py` file. Diff the `ast` trees to identify changed `FunctionDef`, `ClassDef`, `Assign`, and `Import` nodes. Output: `{file, symbol_name, change_type}`.
- **sqlglot expression tier (where applicable):** If the patch touches SQL-building code, use sqlglot’s `parse` and AST comparison to identify changed expression subtrees.

**Conservative rule:** If parsing fails on either version, mark the **entire file** as changed. Do not silently drop a file because the AST parser errored. A missed symbol is a 300-second penalty.

**Acceptance gate:** Run extraction on all 30 sample patches. **Zero parse failures that are silently ignored.** Every changed file produces at least one changed symbol or a `whole_file_changed` flag. Log the distribution of change types (function body, signature, import, fixture, comment-only).

**Deliverable:** `change_graph.json`: one entry per sample commit, listing changed symbols and files. This is a build-time artifact, not runtime.

---

### PROTOCOL 3: Dependency & Reachability Graph Construction

**Objective:** Build the graph that maps **changed symbols → potentially affected tests**.

The research basis is clear: test selection for Python can be modeled as **reachability on a bipartite graph of code elements and test names**. A test is selected if a modified code element is reachable from the names used in that test. This is more principled than pure coverage, because it handles the case where a change affects a symbol that is imported or re-exported indirectly.

**Graph layers to build (all from the pinned commit, at build time):**

1. **Module import graph:** For every module in sqlglot, record which other modules it imports (both `import X` and `from X import Y`). Directed edges: `importer → imported`.
2. **Symbol reference graph (within-module):** For each function/class, record which other symbols it calls or references. Use Python `ast` name resolution. Edges: `referencer → referenced`.
3. **Test-to-symbol link (coverage map):** Run sqlglot’s test suite once during the **build** (allowed, 4 cores / 8 GB / 10 min) with coverage instrumentation. Record, per test, the set of Python symbols executed. This gives a `test → executed_symbols` mapping.
4. **Fixture graph:** Parse sqlglot’s fixture files and map fixtures to the tests that consume them. A change to a fixture can affect every test that uses it.

**Reachability selection:** For a changed symbol `S`, a test `T` is selected if `S` is reachable from any symbol that `T` exercises (reverse reachability on the combined graph). Add a **conservative expansion**: if `S` has no coverage entry at all, select all tests in the same module **and** all tests in modules that import that module. This is the “no-coverage fallback” that prevents blind spots.

**Acceptance gate:** The graph construction completes within the **10-minute build limit**. The committed graph files total **under 20 MB** (repo cap). On a held-out subset of sample commits, the reachability selector **misses zero failing tests** when the conservative fallback is active.

**Deliverable:** `graph_artifacts/` directory with `import_graph.json`, `symbol_graph.json`, `coverage_map.json`, `fixture_map.json`. These are committed to the repository as plain files so the final build needs no test execution.

---

## PHASE 2 — SELECTION & SCHEDULING

### PROTOCOL 4: Risk-Tiered Selector (Conservative First)

**Objective:** Turn the graph into a selection policy with **explicit safety tiers**, and measure missed commits on all 30 samples.

The risk-tiering principle is validated by production RTS practice: a safe selector layers fast affected tests with **mandatory checks, conservative full-suite fallbacks, and randomized audits**. Your selector should have three tiers:

| Tier | Trigger | Action | Why |
|---|---|---|---|
| **Tier 1 — Direct impact** | Changed symbol has a coverage entry | Select all tests whose coverage set contains that symbol | Highest precision; standard TIA |
| **Tier 2 — Graph-reachable impact** | Changed symbol is reachable from a test’s exercised symbols via import or reference edges | Select those tests | Catches indirect dependencies |
| **Tier 3 — Conservative fallback** | **Any** of: parse failure, changed symbol has no coverage entry, change touches a fixture with unknown consumers, comment-only patch | Select the **entire module’s test set** plus tests in importing modules | Eliminates the blind spot that causes 300 s penalties |

**Critical design rule:** Tier 3 is **not a failure state**. It is a deliberate safety valve. A selector that falls back on 20% of commits but misses zero is infinitely better than a selector that is aggressive on 100% and misses one. The scoring formula makes this mathematically true: one miss costs 300 s; falling back on a typical module’s tests costs far less than that in most cases.

**Measurement protocol:** Run all 30 sample commits with **Tier 3 enabled**. Record:
- Total simulated seconds (using the official formula).
- Missed commits (must be **zero**).
- How often Tier 3 was triggered and on which change types.

**Acceptance gate:** **Zero missed commits** on all 30 samples. If any commit is missed, the missed test reveals a graph gap; return to Protocol 3 and add the missing edge type or fallback condition. **Do not proceed to optimization until this gate passes.**

**Deliverable:** `selector_v1.py` (or equivalent) + benchmark results per commit. The selector must run as a pure function of `(patch, tests.json, graph_artifacts) → workers`, with no network and no test execution at runtime.

---

### PROTOCOL 5: Worker Scheduling Optimization

**Objective:** Given a selected test set per commit, distribute tests across up to 8 workers to **minimize the busiest worker’s recorded time** plus the 2 s-per-worker overhead.

This is a classic **makespan minimization** problem. The scoring formula charges the busiest worker’s test seconds plus a fixed 2 s per worker used. The tradeoff is explicit: using more workers adds 2 s each but may reduce the busiest worker’s load. The optimal number of workers is **data-dependent per commit**.

**Algorithm:**
1. For a selected test set with recorded runtimes from `tests.json`, compute the **minimum makespan** for each `k` from 1 to 8 using LPT (Longest Processing Time first) bin-packing.
2. Compute total cost for each `k`: `makespan(k) + 2*k`.
3. Choose the `k` that minimizes total cost.
4. If the selected set is empty, emit `"workers":[]` (cost 0).

**Why LPT is sufficient:** The makespan problem is NP-hard in general, but for 8 bins and realistic test counts, LPT is near-optimal and runs in microseconds. The scoring tolerance is rounded to 0.1 s; LPT’s approximation ratio is bounded and will not leave meaningful time on the table for this scale.

**Acceptance gate:** On the 30 samples, the scheduler’s computed cost must be **within 1%** of a brute-force optimal assignment for at least 25 of the 30 commits (brute force only for validation, not production). The production selector uses LPT only.

**Deliverable:** `scheduler.py` integrated into the selector. `BENCHMARK_LEDGER` records cost per commit with `k` chosen and makespan.

---

## PHASE 3 — HARDENING & FINAL PREPARATION

### PROTOCOL 6: Adversarial Patch Generation (Red Team)

**Objective:** Generate synthetic patches that are **not** in the 30 samples but are plausible “kinds of change not in practice”. The final includes unseen change types. Your fallback must survive them.

**Adversarial categories to generate:**
1. **Comment-only patches** (explicitly warned as not harmless).
2. **Import-only changes** (add/remove an import; no function body change).
3. **Fixture changes** (modify a fixture that many tests consume).
4. **Multi-file coordinated changes** (a function signature change plus all call-site updates).
5. **Dead-code changes** (modify a function no test directly covers — should trigger Tier 3).
6. **Parse-breaking patches** (malformed diff or unsupported syntax — should trigger whole-file fallback).

For each category, construct a patch against the pinned sqlglot commit, run your selector, and check whether any test that **actually fails** on that patch is omitted. If a miss occurs, the fallback rule for that category is insufficient.

**Acceptance gate:** **Zero misses** across all adversarial categories **except** those where a miss is provably impossible to avoid without running the full suite. For any unavoidable miss, document the condition in `DECISION_LEDGER` and decide whether to broaden Tier 3.

**Deliverable:** `adversarial_patches/` directory + `RED_TEAM_REPORT.md` with miss analysis per category.

---

### PROTOCOL 7: Docker Packaging & Build Validation

**Objective:** Produce a submission-ready Docker image that builds