# CPU and Runtime Optimization

**Protocol:** P07 — Architecture Family G
**Date:** 2026-11-21
**Classification:** TECHNICAL INFERENCE

---

## 1. Problem Statement

The selector's own CPU consumption contributes to the competition score. With a 3-minute (180-second) practice batch limit and 4.5-minute (270-second) final execution limit for 30 commits, the selector must process each commit in approximately 6–9 seconds on average, including all analysis, map loading, graph traversal, and output generation.

However, the official scoring formula is:
```
commit_cost = max(worker_load_ms) + 2000 * num_workers + 300,000,000 * missed
```

CPU time is NOT explicitly listed as a separate term in the scoring formula. The CPU consumption of the selector itself during the batch execution window may be implicitly constrained by the time limit but does not directly add to the score in the same way as worker load or penalties.

**Key insight:** CPU optimization is primarily about staying within the execution time limit, not about directly reducing the score. The selector must be fast enough to process 30 commits within 3–4.5 minutes.

---

## 2. Runtime Budget Analysis

### Total Runtime Budget
- Practice batch: 3 minutes = 180 seconds = 180,000 ms for 30 commits
- Final execution: 4.5 minutes = 270 seconds = 270,000 ms for 30 commits
- Per-commit average: 6,000 ms (practice) / 9,000 ms (final)

### Expected Selector Runtime Breakdown (per commit)

| Operation | Estimated Time | % of Budget |
|---|---|---|
| Patch parsing | 1–5 ms | < 0.1% |
| Map loading (first commit only, cached after) | 50–200 ms | 2–3% (amortized) |
| Coverage lookup | 1–5 ms | < 0.1% |
| Import graph lookup | 1–5 ms | < 0.1% |
| NameRTS propagation | 10–100 ms | 1–2% |
| Call graph lookup | 5–50 ms | 0.5–1% |
| Risk classification | < 1 ms | < 0.1% |
| Fallback application | 1–10 ms | < 0.1% |
| Worker scheduling (LPT) | 1–5 ms | < 0.1% |
| Output generation | 1–5 ms | < 0.1% |
| **Total per commit** | **~70–400 ms** | **5–7% of budget** |
| **Total for 30 commits** | **~2–12 seconds** | **1–7% of total budget** |

**Conclusion:** The selector runtime is well within the execution time limit. CPU optimization of the selector itself provides minimal direct score benefit. The primary optimization targets are selection precision (reducing makespan) and worker count (reducing worker penalty).

---

## 3. Optimization Strategies

### Strategy 1: Precomputed Metadata (Build-Time)
**Approach:** All heavy analysis (AST parsing, graph construction, coverage processing) happens at Docker build time, not at runtime.
**Benefit:** Runtime only loads JSON files and performs lookups/traversals. Reduces per-commit CPU from seconds to milliseconds.
**Trade-off:** Increases Docker build time (must complete within 10 minutes).
**Status:** ESSENTIAL — This is the primary CPU optimization.

### Strategy 2: Compact Data Structures
**Approach:** Use efficient in-memory representations for maps.
**Specific techniques:**
- Sets for test number collections (O(1) membership, fast union)
- Dictionaries for lookups (O(1) average case)
- Lists for ordered collections (sorting test numbers)
- Avoid nested object hierarchies; use flat dictionaries where possible
**Benefit:** Faster lookups, lower memory usage, better cache locality
**Trade-off:** Slightly more complex map generation at build time
**Status:** RECOMMENDED — Low effort, moderate benefit

### Strategy 3: Lazy Map Loading
**Approach:** Load maps on first use and cache in memory for subsequent commits.
**Benefit:** Amortizes loading cost across 30 commits. First commit: 50–200ms. Subsequent commits: 0ms.
**Trade-off:** Requires global state or singleton pattern. Minimal complexity.
**Status:** RECOMMENDED — Essential for batch processing

### Strategy 4: Efficient Set Operations
**Approach:** Use Python's built-in set operations for union and deduplication.
**Specific techniques:**
- `set.union(*sets)` for unioning multiple layers
- `sorted(set)` for deduplication and ordering
- Avoid manual loops for set operations
**Benefit:** Python's set operations are C-optimized and very fast
**Trade-off:** None
**Status:** STANDARD PRACTICE

### Strategy 5: Limit Graph Propagation Depth
**Approach:** For NameRTS propagation, limit transitive closure depth to prevent excessive CPU usage on dense graphs.
**Benefit:** Prevents pathological cases where common names cause massive transitive closures.
**Trade-off:** May miss deep indirect dependencies. Mitigated by coverage and import fallback.
**Status:** CONSIDER — Only if experiments show propagation is slow

### Strategy 6: Avoid Unnecessary String Processing
**Approach:** Precompute string mappings at build time (e.g., file paths to module names, function names to test numbers).
**Benefit:** Eliminates runtime string parsing and manipulation.
**Trade-off:** Slightly larger map files.
**Status:** RECOMMENDED — Especially for patch parsing

### Strategy 7: Deterministic Output Without Sorting
**Approach:** If test numbers are naturally generated in order, avoid final sorting step.
**Benefit:** O(n log n) → O(n) for output generation.
**Trade-off:** Must ensure determinism through generation order, not just sorting.
**Status:** OPTIONAL — Sorting is fast for small n

---

## 4. Memory Optimization

### Runtime Memory Budget
- Competition runtime: 4 GB RAM
- Selector memory usage should be < 500 MB to leave headroom for test execution

### Expected Memory Usage

| Component | Estimated Size |
|---|---|
| Coverage map (function-level) | 100–500 KB loaded → ~2–10 MB in memory |
| Import graph | 50–100 KB loaded → ~1–2 MB in memory |
| NameRTS graph | 200–500 KB loaded → ~5–15 MB in memory |
| Call graph | 100–300 KB loaded → ~2–5 MB in memory |
| Fixture map | 10–50 KB loaded → ~0.5–1 MB in memory |
| Risk thresholds | < 1 KB |
| Test durations | < 100 KB |
| Working sets (selected tests, etc.) | < 1 MB |
| **Total** | **~10–35 MB** |

**Conclusion:** Memory usage is well within the 4 GB limit. No memory optimization is critical.

---

## 5. Build-Time CPU Optimization

### Build-Time Budget
- Docker build: 10 minutes = 600 seconds
- Must complete: coverage recording + AST parsing + graph construction + map serialization

### Expected Build-Time Breakdown

| Operation | Estimated Time | Optimization |
|---|---|---|
| Clone sqlglot | 5–10s | Shallow clone if possible |
| Install dependencies | 10–30s | Minimal dependencies (stdlib + pytest-cov) |
| Run test suite with coverage | 300–480s | pytest-xdist with 4 workers |
| Process coverage data | 10–30s | Efficient JSON serialization |
| AST parse all files | 2–5s | Single pass extraction |
| Build import graph | 1–2s | From AST data |
| Build NameRTS graph | 2–5s | From AST data |
| Build call graph | 1–2s | From AST data |
| Serialize all maps | 5–10s | Compact JSON with minimal whitespace |
| **Total** | **~340–570s** | **Tight but achievable** |

### Build-Time Risk Mitigation
1. **Parallel execution:** Run coverage recording while preparing other build steps (if possible in Docker)
2. **Function-level coverage:** Faster to record and process than line-level
3. **Pre-build locally:** Build maps on local machine and commit them, bypassing build-time execution
4. **Selective test execution:** If full suite is too slow, run only tests that provide coverage for changed modules (but this risks incomplete coverage)

---

## 6. CPU vs Selection Precision Trade-off

### The Core Trade-off

More sophisticated analysis (deeper graph propagation, more layers, finer granularity) can improve precision (reduce selected tests) but increases CPU consumption.

**Quantitative analysis:**

| Optimization | CPU Cost | Precision Gain | Score Impact |
|---|---|---|---|
| Add NameRTS layer | +50ms/commit | -5–15 tests/commit | -500–1500ms/commit |
| Add call graph layer | +20ms/commit | -1–5 tests/commit | -100–500ms/commit |
| Deeper NameRTS propagation | +30ms/commit | -2–8 tests/commit | -200–800ms/commit |
| Function-level vs file-level | +10ms/commit | -20–50 tests/commit | -2000–5000ms/commit |
| Dynamic worker selection | +2ms/commit | N/A (scheduling) | -2000–4000ms/commit |

**Conclusion:** The score impact of precision improvements (reducing selected tests) far exceeds the CPU cost of the analysis. Even a 1-test reduction at 100ms duration saves 100ms — 2–50x the CPU cost of the analysis that enabled it.

**Strategic implication:** It is always worth spending more CPU on selection if it reduces the selected test count, up to the execution time limit.

---

## 7. Recommendations

### P0 — Critical
1. **All heavy analysis at build time.** Runtime only loads precomputed maps and performs lookups.
2. **Lazy map loading with caching.** Load maps once, reuse for all 30 commits.

### P1 — High Value
3. **Use Python built-in sets and dicts.** C-optimized, minimal overhead.
4. **Precompute string mappings at build time.** Eliminate runtime string processing.
5. **Function-level coverage granularity.** Best balance of precision and build/runtime speed.

### P2 — Nice to Have
6. **Limit NameRTS propagation depth.** Only if experiments show slow propagation.
7. **Avoid redundant set operations.** Cache intermediate unions if reused.

### P3 — Not Worth It
8. **Bitsets for test membership.** Python sets are already highly optimized; bitsets add complexity with marginal gain for our scale.
9. **C extensions for graph traversal.** Not permitted (stdlib only); also unnecessary given the speed of Python dict/set operations at our scale.
10. **Incremental map updates.** Not applicable since commits are evaluated independently.

---

## 8. Verification Plan

### Experiment: Selector Runtime Profiling
**Method:** Run selector on 30 sample commits, profile CPU time per operation
**Target:** Total selector runtime < 12 seconds for 30 commits (< 400ms per commit)
**Action if exceeded:** Identify slowest operation, optimize or simplify

### Experiment: Memory Usage Monitoring
**Method:** Monitor peak memory during selector execution on sample commits
**Target:** Peak memory < 100 MB
**Action if exceeded:** Optimize data structures, reduce map sizes
