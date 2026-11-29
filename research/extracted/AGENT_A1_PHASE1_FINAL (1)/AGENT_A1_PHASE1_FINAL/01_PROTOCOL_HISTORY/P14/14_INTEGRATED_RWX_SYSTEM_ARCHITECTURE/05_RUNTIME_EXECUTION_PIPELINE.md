# Runtime Execution Pipeline

**Protocol:** P08
**Date:** 2026-11-21

---

## 1. Purpose

The runtime execution pipeline processes each commit independently during evaluation. It loads precomputed maps, parses patches, selects tests, schedules workers, and outputs valid JSON. The entire pipeline must complete for 30 commits within 3 minutes (practice) or 4.5 minutes (final).

---

## 2. Per-Commit Execution Flow

### Step 1: Load Inputs (cached across commits)
- tests.json: loaded once at startup
- maps/*.json: loaded once at startup, cached in memory
- patch file: read per commit

### Step 2: Validate Input
- Check patch file exists and is readable
- M1: InputValidator.validate()

### Step 3: Parse Patch
- M2: PatchParser.parse(patch_bytes)
- Extract changed files, lines, functions

### Step 4: Classify Change Risk
- M3: ChangeIntelligence.analyze()
- Check core modules, dynamic features, file count

### Step 5: Query Dependency Graphs
- M4/M5: ImpactAnalyzer.analyze()
- Layer 1: Coverage map lookup
- Layer 2: Import graph lookup
- Layer 3: NameRTS propagation
- Layer 4: Call graph lookup

### Step 6: Fuse Layer Results
- M6: TestSelector.select()
- Monotonic union of all layer results

### Step 7: Apply Fallback
- M7: FallbackEngine.apply_fallback()
- Add tests based on risk level

### Step 8: Schedule Workers
- M8: WorkerScheduler.schedule()
- Greedy LPT with dynamic worker count

### Step 9: Validate Output
- M10: OutputValidator.validate()
- Check all 8 competition rules

### Step 10: Serialize Output
- M9: OutputSerializer.serialize()
- Write JSON line to results.jsonl

---

## 3. Timing Budget (Per Commit)

| Step | Estimated Time | Cumulative |
|---|---|---|
| Load patch | < 1 ms | < 1 ms |
| Validate input | < 1 ms | < 2 ms |
| Parse patch | 1-5 ms | 3-7 ms |
| Classify risk | < 1 ms | 3-8 ms |
| Query graphs | 10-100 ms | 13-108 ms |
| Fuse results | 1-10 ms | 14-118 ms |
| Apply fallback | 1-10 ms | 15-128 ms |
| Schedule workers | 1-5 ms | 16-133 ms |
| Validate output | 1-5 ms | 17-138 ms |
| Serialize | < 1 ms | 17-139 ms |

**Total per commit: ~17-139 ms**
**Total for 30 commits: ~0.5-4.2 seconds**
**Well within the 3-minute (180-second) limit.**

---

## 4. Cross-Commit Caching

All maps are loaded once at startup and cached in memory:

```python
_MAPS_CACHE = {}

def load_map_cached(map_path):
    if map_path not in _MAPS_CACHE:
        with open(map_path) as f:
            _MAPS_CACHE[map_path] = json.load(f)
    return _MAPS_CACHE[map_path]
```

**Memory usage:** ~10-35 MB for all maps. Well within 4 GB limit.

---

## 5. Error Handling Strategy

| Error Type | Response | Safety Impact |
|---|---|---|
| Parse error (malformed diff) | Return empty selection + fallback | Safe |
| Missing map file | Skip layer, continue with others | Medium risk |
| Graph query error | Return partial results | Medium risk |
| Validation failure | Auto-fix or fallback to ALL tests | Safe |
| Unexpected exception | Catch-all: select ALL tests | Safe |

### Global Exception Handler

```python
def process_commit_safe(patch_path, tests_meta, maps, commit_idx):
    try:
        return process_commit(patch_path, tests_meta, maps)
    except Exception:
        # SAFEST FALLBACK: select ALL tests, 1 worker
        all_tests = sorted(tests_meta.keys())
        return {"test_ids": all_tests, "workers": [all_tests]}
```

---

## 6. Determinism Guarantees

- Sort all sets before iteration
- Sort os.walk() results
- Fixed tie-breaking in all algorithms (test number ascending)
- No randomness or time-dependent logic
- Integer arithmetic for costs

---

## 7. Resource Usage

| Resource | Budget | Expected | Headroom |
|---|---|---|---|
| CPU | 2 cores | 1 core used | 1 core free |
| Memory | 4 GB | 10-35 MB | ~3.9 GB |
| /tmp | 64 MB | 0 MB | 64 MB |
| Disk (repo) | 20 MB | ~1-2 MB | ~18 MB |
| Network | 0 | 0 | N/A |
