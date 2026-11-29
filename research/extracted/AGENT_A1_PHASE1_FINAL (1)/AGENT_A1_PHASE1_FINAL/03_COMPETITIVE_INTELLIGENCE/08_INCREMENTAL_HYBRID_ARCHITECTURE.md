# Architecture G — Incremental Hybrid Intelligence

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** ARCHITECTURE HYPOTHESIS

---

## 1. Overview

The incremental hybrid intelligence architecture combines all layers from Architecture D (Hybrid Coverage + Static Graph) with incremental change propagation, cached baseline metadata, and adaptive layer activation. The goal is to reduce runtime computation by only analyzing changed files and activating layers based on change characteristics.

**Verdict from Architecture Portfolio:** Over-engineered for the RWX problem. Precomputed maps loaded at runtime are already fast enough that incremental analysis adds complexity without proportional benefit. Not recommended as the primary approach, but documented for completeness.

---

## 2. Design Principle: Lazy Layer Activation

Instead of loading and querying all map layers for every commit, activate layers based on the characteristics of the change:

| Change Characteristic | Layers Activated | Rationale |
|---|---|---|
| 1 file, < 20 lines, non-core | Coverage only | Simple changes likely covered by baseline execution |
| Multiple files, non-core | Coverage + Import | Module-level dependencies may be missed by coverage alone |
| Files with dynamic features | Coverage + Import + NameRTS | Dynamic features require symbol-level analysis |
| Core module changes | All layers + full fallback | High-risk changes need maximum safety |
| Fixture/conftest changes | Coverage + Fixture + full fallback | Infrastructure changes affect all tests |

---

## 3. Algorithm Design

### A. Change Characterization
**Input:** Parsed patch
**Output:** Change profile (files, lines, modules, dynamic feature indicators)
**Algorithm:**
1. Extract changed files, lines, and content
2. Classify files by module type (core, peripheral, test, fixture)
3. Scan changed code for dynamic feature indicators (eval, getattr, decorators, etc.)
4. Compute change metrics (num_files, num_lines, core_module_count)
5. Return change profile

**Complexity:** O(patch_size)

### B. Layer Activation Decision
**Input:** Change profile
**Output:** Set of layers to activate
**Algorithm:**
1. Initialize active_layers = {Coverage}
2. If num_files > 1 or num_lines > 20: add Import
3. If dynamic_features_detected: add NameRTS
4. If num_files > 3 or core_module_count > 0: add Call Graph
5. If conftest or fixture changed: add Fixture Map
6. Return active_layers

**Complexity:** O(1) — rule-based

### C. Incremental Impact Propagation
**Input:** Changed files, active layers, precomputed maps
**Output:** Selected tests
**Algorithm:**
1. For each active layer:
   a. Load only the relevant portion of the map (changed files/modules)
   b. Run layer-specific selection on changed subset
2. Union results from all active layers
3. Apply uncertainty-aware fallback based on change profile

**Complexity:** Depends on active layers; potentially less than full layer loading

### D. Cached Intermediate Results
**Input:** Previous commit's selected tests, current patch
**Output:** Incrementally updated selected tests
**Algorithm:**
1. If current patch is a delta from previous: compute incremental update
2. Otherwise: compute from scratch
3. Cache results for next commit

**Note:** This is only useful if commits are processed sequentially with shared state. RWX evaluates commits independently, so caching across commits provides no benefit.

---

## 4. Why This Architecture Is Not Recommended

### Reason 1: Precomputed Maps Are Already Fast
Loading a 1 MB JSON file and performing dictionary lookups takes < 10ms. The overhead of deciding which layers to activate and loading partial maps may exceed the savings.

### Reason 2: RWX Commits Are Independent
The competition evaluates each commit independently with a fresh Docker runtime. There is no sequential commit processing where incremental updates would help. Each commit starts from the same baseline state.

### Reason 3: Adaptive Activation Risks Missing Dependencies
If a "simple" change is misclassified and NameRTS is not activated, a dependency might be missed. The safety risk outweighs the marginal performance gain.

### Reason 4: Build-Time Precomputation Is Simpler
Building all maps at Docker build time and loading them at runtime is straightforward and reliable. Incremental analysis requires complex caching and invalidation logic.

### Reason 5: CPU Overhead Is Already Low
The full hybrid architecture (D + E + F) has estimated runtime of 10–80ms per commit. This is negligible compared to the 3-minute limit. Further optimization of selection time provides no scoring benefit.

---

## 5. When Incremental Hybrid Might Be Useful

This architecture would be valuable if:
- Commits were evaluated sequentially with shared state
- Map sizes were very large (> 100 MB)
- Runtime CPU was severely constrained (< 1 second total)
- Changes were typically small and localized
- Layer loading had significant I/O overhead

None of these conditions apply to RWX Blast Radius.

---

## 6. Scoring Impact Analysis

**Expected performance:** Identical to Architecture D+E+F for safety and precision. Marginally lower CPU overhead (negligible benefit). Significantly higher implementation complexity and risk.

**Verdict:** Not recommended. The simpler precomputed-map approach (Architecture D) is superior for RWX.
