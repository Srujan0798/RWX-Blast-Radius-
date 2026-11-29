# CPU, Memory, and Runtime Failures

**Protocol:** P10
**Date:** 2026-11-21
**Classification:** RED TEAM — PERFORMANCE RISK ANALYSIS

---

## 1. Purpose

Identify scenarios where the proposed architecture performs worse than expected under the official runtime constraints: 2 CPUs, 4 GB RAM, 3-minute practice / 4.5-minute final execution, 64 MB /tmp, read-only filesystem.

---

## 2. Worst-Case Scenarios

### Scenario 1: NameRTS Propagation Explosion
**Trigger:** A commit changes a function that defines a common name (e.g., "parse", "run", "test"). NameRTS propagation follows this name to hundreds of code elements.
**Impact:** Propagation selects 80%+ of tests. Per-commit selection time increases to 500ms+. Score approaches baseline.
**Probability:** MEDIUM — Common names exist in any codebase.
**Mitigation:** Disable general NameRTS propagation. Use it only for specific cases (decorators, inheritance, dynamic features).
**Risk Level:** HIGH — Could make the architecture no better than baseline.

### Scenario 2: Coverage Map Loading Delay
**Trigger:** The coverage map JSON is larger than expected (e.g., 10+ MB with line-level granularity).
**Impact:** Map loading takes 2-5 seconds. For 30 commits, total runtime increases to 10-15 seconds. Still within limits but reduces headroom.
**Probability:** LOW — Function-level coverage should be < 2 MB.
**Mitigation:** Use function-level coverage. Precompute compact JSON.
**Risk Level:** LOW

### Scenario 3: Patch Parser Slowdown on Large Patches
**Trigger:** A commit modifies 20+ files with 1000+ lines changed.
**Impact:** Patch parsing takes 50-100ms instead of 5ms. Still negligible compared to total budget.
**Probability:** LOW — Most commits are small.
**Mitigation:** Patch parser is O(patch_size) linear scan. No optimization needed.
**Risk Level:** VERY LOW

### Scenario 4: Graph Query Bottleneck
**Trigger:** A commit changes 10+ functions in a module with 100+ importing tests.
**Impact:** Coverage lookup: 10 functions * 100 tests = 1,000 operations. Import lookup: 1 module * 50 importers * 50 tests = 2,500 operations. Total: < 5,000 operations. At Python speed: < 5ms.
**Probability:** VERY LOW — Graph queries are trivial for this scale.
**Mitigation:** None needed.
**Risk Level:** VERY LOW

### Scenario 5: Memory Leak Across Commits
**Trigger:** The selector accumulates state across commits (e.g., caching query results without clearing).
**Impact:** Memory grows from 35 MB to 200+ MB across 30 commits. Still within 4 GB but indicates a bug.
**Probability:** LOW — Selector should be stateless per commit.
**Mitigation:** Ensure no global state accumulates. Reload maps once, process all commits, then exit.
**Risk Level:** LOW

### Scenario 6: Docker Build Timeout
**Trigger:** Even with pre-built maps, the Docker build includes Python installation, map copying, and selector code. If the base image is large or network is slow, build may exceed 10 minutes.
**Impact:** Cannot submit.
**Probability:** LOW — Pre-built maps make build very fast.
**Mitigation:** Use minimal base image (python:3.11-slim). Copy pre-built maps. No build-time test execution.
**Risk Level:** LOW

### Scenario 7: JSON Serialization of Large Output
**Trigger:** A commit selects 400+ tests. JSON serialization of the output line takes significant time.
**Impact:** For 400 test IDs + 8 workers: JSON line is ~5 KB. Serialization: < 1ms. Negligible.
**Probability:** VERY LOW
**Mitigation:** None needed.
**Risk Level:** VERY LOW

### Scenario 8: CPU Contention with Multiprocessing
**Trigger:** The selector uses multiprocessing or threading, causing CPU contention on the 2-core runtime environment.
**Impact:** Slower execution due to context switching. Overhead exceeds benefit.
**Probability:** LOW — Selector is designed to be single-threaded.
**Mitigation:** Do not use multiprocessing in the selector. Single-threaded is optimal for this workload.
**Risk Level:** VERY LOW

---

## 3. Resource Budget Analysis

### Memory Budget
| Component | Expected | Worst Case | Limit | Headroom |
|---|---|---|---|---|
| Coverage map | 2-10 MB | 20 MB | 4,000 MB | 200-2000x |
| Import graph | 1-2 MB | 5 MB | 4,000 MB | 800-4000x |
| NameRTS graph | 5-15 MB | 50 MB | 4,000 MB | 80-800x |
| Call graph | 2-5 MB | 10 MB | 4,000 MB | 400-2000x |
| Fixture map | 0.5-1 MB | 2 MB | 4,000 MB | 2000-8000x |
| Python interpreter | 20-30 MB | 50 MB | 4,000 MB | 80-200x |
| Working memory | 5-10 MB | 20 MB | 4,000 MB | 200-800x |
| **Total** | **35-73 MB** | **157 MB** | **4,000 MB** | **25-114x** |

**Even in the worst case, memory usage is < 5% of the 4 GB limit.**

### CPU Budget
| Operation | Expected | Worst Case | Limit (3 min) | Headroom |
|---|---|---|---|---|
| Map loading | 100-200 ms | 1,000 ms | 180,000 ms | 180-1800x |
| Per-commit processing | 20-150 ms | 500 ms | 6,000 ms/commit | 12-300x |
| 30 commits total | 0.6-4.5 sec | 15 sec | 180 sec | 12-300x |
| JSON write | 10-50 ms | 100 ms | 180,000 ms | 1800-18000x |
| **Total** | **0.7-5 sec** | **16 sec** | **180 sec** | **11-257x** |

**Even in the worst case, runtime is < 10% of the 3-minute limit.**

### Repository Size Budget
| Component | Expected | Worst Case | Limit (20 MB) | Headroom |
|---|---|---|---|---|
| Selector code | 50 KB | 100 KB | 20 MB | 200x |
| Maps | 0.5-1.5 MB | 5 MB | 20 MB | 4-40x |
| Tests | 50 KB | 100 KB | 20 MB | 200x |
| Build scripts | 50 KB | 100 KB | 20 MB | 200x |
| **Total** | **0.7-2 MB** | **5.4 MB** | **20 MB** | **4-28x** |

**Well within the 20 MB limit.**

---

## 4. Performance Failure Verdict

**The red team concludes that performance failures are unlikely under the proposed architecture.**

The selector is intentionally simple and single-threaded. The data structures are compact. The algorithms are O(n) or better. Even worst-case scenarios (NameRTS explosion, large patches) do not threaten the runtime or memory limits.

**The only performance risk worth monitoring:**
1. **NameRTS propagation explosion** — Could inflate the score to near-baseline. Monitor via E6 (layer recall analysis).
2. **Docker build timeout** — Mitigated by pre-built maps. Monitor via E26 (Docker reproducibility).

**Recommendation:** Do not over-optimize performance. Focus on correctness and safety. The performance headroom is enormous.
