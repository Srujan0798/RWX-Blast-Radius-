# RWX Blast Radius — Engineering Implications

**Evidence Type:** [INFERENCE] derived from [VERIFIED FACT] sources
**Sources:** SRC-002, SRC-002-SCORING
**Date:** 2026-11-21

---

## 1. The Core Optimization Problem

The scoring formula creates a three-way optimization:

```
minimize: sum over commits of [max_worker_load + 2*num_workers + 300*miss] + CPU_time
```

Subject to:
- At most 8 workers per commit
- No duplicate tests in a commit
- All test numbers from tests.json
- One output line per commit

This is a **stochastic set cover problem** with a worker scheduling subproblem.

---

## 2. The Miss Penalty Dominates

**Mathematical fact:** One miss = 300 seconds.
The baseline is 1,614 seconds for running ALL tests.
The best score is 138 seconds.

**Implication:** A selector that scores 200 seconds with 0 misses beats a selector that scores 100 seconds with 1 miss (200 < 400).

**Strategic principle:** Zero misses is the absolute priority. Over-selection is strongly preferred over under-selection.

**Conservative threshold:** If a commit has > 1% chance of having a failing test that our selector would miss, we should over-select for that commit.

---

## 3. Worker Scheduling Optimization

For a selected test set S with test durations d(t):

**Problem:** Partition S into at most 8 subsets to minimize:
```
max(sum of d(t) in subset) + 2 * num_subsets
```

This is a **bin packing** problem. The greedy algorithm (largest-first fit) gives a reasonable approximation.

**Key insight:** The worker overhead is only 2 seconds. For a typical commit with 50 seconds of selected tests:
- 1 worker: 50 + 2 = 52s
- 2 workers (balanced): 25 + 4 = 29s
- 4 workers (balanced): 12.5 + 8 = 20.5s
- 8 workers (balanced): 6.25 + 16 = 22.25s

**Optimal worker count depends on test runtime distribution.** For uniform durations, 2-4 workers are often optimal. For skewed distributions (a few long tests), more workers may help.

**Engineering approach:** Try worker counts from 1 to min(8, |S|) and pick the one with lowest cost.

---

## 4. The Value of Static Analysis Maps

### Import Graph Value
**What it catches:** Tests that import changed modules (directly or transitively).
**Strength:** Catches import failures deterministically. Very fast to compute and use.
**Weakness:** Misses tests that depend on changed code through dynamic means (runtime imports, fixtures, conftest).

### Coverage Map Value
**What it catches:** Tests that execute changed source lines.
**Strength:** Catches runtime dependencies that import graphs miss. Directly maps patch lines to tests.
**Weakness:** Large file size. Build-time computation is expensive (must run full test suite with coverage). May miss tests affected by structural changes not captured at line level.

### Call Graph Value
**What it catches:** Tests that call changed functions.
**Strength:** More precise than import graph (function-level vs module-level). Can distinguish between changes to different functions in the same file.
**Weakness:** Building accurate call graphs for dynamic Python is hard. Decorators, dynamic dispatch, and runtime imports create blind spots.

### Fusion Strategy
**Recommended approach:** Union the results from all three maps.
```
selected = import_graph_tests UNION call_graph_tests UNION coverage_map_tests
```

**Why this works:** Each map catches different types of dependencies. The union maximizes recall (minimizes misses) at the cost of some over-selection.

---

## 5. Risk Stratification

Not all commits are equally risky. We can classify commits by features:

### High-Risk Features
- Changes to core modules (parser, expressions, optimizer)
- Changes to many files
- Changes with high entropy (distributed across codebase)
- Changes to test files themselves
- Changes with many added/removed lines

### Low-Risk Features
- Changes to a single isolated module
- Changes with few lines
- Changes to documentation-only files
- Changes to dialect-specific files (if dialects are well-isolated)

**Strategic implication:** For high-risk commits, select more tests (potentially all reachable tests). For low-risk commits, select fewer tests (only directly affected).

**Caveat:** Risk stratification based only on the 30 sample commits risks overfitting. Use general heuristics or external training data.

---

## 6. Build-Time vs Runtime Tradeoffs

### Build-Time (10 minutes, 4 CPU, 8 GB, network ON)
**Can do:**
- Clone sqlglot
- Run full test suite with coverage
- Build import graph
- Build call graph
- Build fixture map
- Serialize all maps

**Cannot do:**
- Analyze specific patches (patches are only available at runtime)
- Run tests for the actual competition commits

### Runtime (3 minutes, 2 CPU, 4 GB, network OFF)
**Must do:**
- Load precomputed maps
- Parse patches
- Look up affected tests
- Schedule workers
- Print output

**Should NOT do:**
- Run pytest (expensive in CPU time)
- Build new maps
- Download anything
- Spawn many subprocesses

**Time budget per commit:** If 100 commits in 3 minutes = 1.8 seconds per commit for parsing + lookup + scheduling + output.

---

## 7. Map Storage and Loading

### Size Considerations
- Import graph: ~modules × modules edges. For sqlglot (~100 modules), ~10KB.
- Call graph: ~functions × functions edges. Could be 100KB–1MB.
- Coverage map: ~source_lines × tests. Could be 1–10MB.

### Total map size estimate: 1–15 MB
**Fits in:** 20 MB repo limit and 4 GB runtime memory.

### Loading Strategy
- Load all maps into memory at startup
- Use Python dictionaries for O(1) lookup
- Consider using integer IDs instead of string keys for faster lookup

---

## 8. Patch Parsing Strategy

### What to Extract from Patches
1. Changed files (from `---` and `+++` headers)
2. Changed line numbers (from hunk headers `@@ -start,count +start,count @@`)
3. Content of added/removed lines (for risk stratification)

### Parsing Approach
- Read patch file as text
- Extract file names from diff headers
- Extract line ranges from hunk headers
- No need to apply the patch — just analyze it

### Performance
Patch parsing must be very fast (< 100ms per patch). Use simple string operations, not heavy regex.

---

## 9. Output Generation

### Requirements
- One JSON line per commit
- Valid UTF-8
- No extra stdout
- Fast generation

### Approach
- Build output objects in memory
- Use `json.dumps` or `orjson.dumps` for each line
- Write lines to stdout with `\n` separator
- Send any diagnostics to stderr

### Validation
Before final submission, validate:
- All commits have a line
- No duplicate commits
- All test numbers are valid integers
- No duplicate test numbers within a commit
- At most 8 workers per commit

---

## 10. Competitive Strategy

### Phase 1: Conservative Baseline
- Build import graph + coverage map
- Union all reachable tests for each commit
- Use 2-4 workers with greedy scheduling
- Target: < 500s with 0 misses

### Phase 2: Risk Stratification
- Add commit risk scoring
- Over-select for high-risk commits
- Under-select for low-risk commits
- Target: < 300s with 0 misses

### Phase 3: Worker Optimization
- Optimize worker count per commit
- Fine-tune bin-packing
- Target: < 200s with 0 misses

### Phase 4: Generalization Hardening
- Test on synthetic patches mimicking unseen types
- Ensure coverage map covers all source files
- Validate no patch-specific memorization
- Target: < 150s with 0 misses

---

## 11. Key Engineering Decisions

| Decision | Recommendation | Rationale |
|---|---|---|
| Language | Python 3.11+ | Fast development, excellent AST support, good JSON performance |
| JSON library | Standard `json` or `orjson` | `orjson` is faster but adds a dependency. Standard library is safer for compliance. |
| Map format | JSON | Human-readable, easy to debug, standard library support |
| Map compression | None (if < 10MB) | Decompression costs CPU time at runtime |
| Worker scheduling | Greedy largest-first | Simple, fast, good enough approximation |
| Patch parsing | Custom (not `unidiff` lib) | Avoid dependency; simple parsing is sufficient |
| Risk model | Hand-crafted heuristics | Avoids overfitting to 30 samples; generalizes better |
| Build-time test run | Full suite with coverage | Essential for coverage map; 10 min may be tight |
