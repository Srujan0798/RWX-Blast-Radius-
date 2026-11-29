# CPU, Memory, and Runtime Profiling

**Protocol:** P09
**Date:** 2026-11-21
**Status:** PLANNED

---

## 1. Purpose

Profile the selector's resource usage to ensure it stays within official constraints: 2 CPUs, 4 GB RAM, 3-minute practice / 4.5-minute final runtime, 64 MB /tmp, 20 MB repository.

---

## 2. Experiment E18: Runtime Profiling

**Experiment ID:** E18
**Hypothesis:** The selector completes 30 commits in under 12 seconds with under 35 MB memory usage.
**Priority:** P1
**Status:** PLANNED

### Input
- 30 sample commit patches
- Precomputed dependency maps
- tests.json

### Procedure
1. Run selector with cProfile enabled
2. Record wall-clock time, CPU time, peak memory
3. Profile per-module time breakdown
4. Profile per-commit time breakdown

### Metrics

| Metric | Tool | Target |
|---|---|---|
| Total wall-clock time | time module | < 12 sec |
| Total CPU time | time.process_time() | < 12 sec |
| Peak memory | tracemalloc | < 50 MB |
| Map loading time | time module | < 200 ms |
| Per-commit average | time module | < 400 ms |
| Patch parse time | cProfile | < 5 ms/commit |
| Graph query time | cProfile | < 50 ms/commit |
| Scheduling time | cProfile | < 1 ms/commit |
| Serialization time | cProfile | < 1 ms/commit |

### Acceptance Threshold
- Total runtime < 12 seconds for 30 commits
- Peak memory < 50 MB
- No single commit takes > 1 second

### Failure Condition
- Runtime > 60 seconds: investigate bottlenecks (likely graph loading or propagation)
- Memory > 100 MB: investigate map sizes or caching leaks

---

## 3. Experiment E19: Memory Profiling

**Experiment ID:** E19
**Hypothesis:** All precomputed maps fit in under 35 MB and there are no memory leaks across commits.
**Priority:** P1
**Status:** PLANNED

### Procedure
1. Load all maps, record memory usage
2. Process 30 commits sequentially, record peak memory after each
3. Check for monotonically increasing memory (leak indicator)

### Metrics
- Map loading memory: size of all loaded JSON
- Peak working memory: highest usage during execution
- Memory growth: difference between first and last commit

### Acceptance Threshold
- Map loading memory < 35 MB
- Peak working memory < 50 MB
- Memory growth < 5 MB across 30 commits

---

## 4. Experiment E20: Build-Time Profiling

**Experiment ID:** E20
**Hypothesis:** All build scripts complete within the time budget when run locally.
**Priority:** P1
**Status:** PLANNED

### Procedure
1. Time each build script individually
2. Time full build pipeline end-to-end
3. Record output file sizes

### Metrics
| Script | Target Time | Max Acceptable |
|---|---|---|
| build_coverage_map.py | 1-2 min | 5 min |
| build_import_graph.py | 1-2 min | 3 min |
| build_name_rts_graph.py | 2-3 min | 5 min |
| build_call_graph.py | 1-2 min | 3 min |
| build_fixture_map.py | 30 sec | 2 min |
| calibrate_risk_thresholds.py | 30 sec | 2 min |
| validate_maps.py | 10 sec | 1 min |
| **Total** | **6-11 min** | **20 min** |

### Acceptance Threshold
- Total build time < 20 minutes (local pre-build, not Docker)
- All map files < 20 MB combined

---

## 5. Resource Budget Summary

| Resource | Official Limit | Budget | Expected | Headroom |
|---|---|---|---|---|
| Runtime (30 commits) | 180 sec (3 min) | 12 sec | 5-10 sec | 18-36x |
| Memory | 4,000 MB | 50 MB | 10-35 MB | 114-400x |
| /tmp | 64 MB | 0 MB | 0 MB | unlimited |
| Repo size | 20 MB | 2 MB | 1-2 MB | 10-20x |
| Build time (Docker) | 600 sec (10 min) | 120 sec | 60-120 sec | 5-10x |
| CPU (runtime) | 2 cores | 1 core | 1 core | 1 core free |

---

## 6. Profiling Tools

All profiling uses Python standard library only:

```python
import time
import tracemalloc

# Wall-clock timing
start = time.perf_counter()
# ... run selector ...
elapsed = time.perf_counter() - start

# CPU timing
cpu_start = time.process_time()
# ... run selector ...
cpu_elapsed = time.process_time() - cpu_start

# Memory profiling
tracemalloc.start()
# ... run selector ...
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
```

No external profiling libraries needed. Standard library is sufficient for this scale.
