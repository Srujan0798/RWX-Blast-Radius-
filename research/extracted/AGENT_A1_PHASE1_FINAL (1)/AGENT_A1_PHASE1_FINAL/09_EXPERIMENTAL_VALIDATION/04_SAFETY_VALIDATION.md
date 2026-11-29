# Safety Validation

**Protocol:** P09
**Date:** 2026-11-21
**Status:** PLANNED

---

## 1. Purpose

Safety validation ensures that the selector never misses a failing test under any circumstances that can be anticipated. The 300-second miss penalty makes safety the overriding priority.

---

## 2. Safety Principles

1. **Monotonic selection:** Adding layers can only increase the selected set
2. **Conservative fallback:** When in doubt, select more tests
3. **No silent failures:** Any error in the pipeline triggers maximum fallback
4. **Deterministic output:** Same input always produces same output
5. **Validation on every output:** Every results line is checked before writing

---

## 3. Experiment E8: Safety of Individual Layers

**Experiment ID:** E8
**Hypothesis:** Each selection layer is safe (never removes tests) and the union preserves safety.
**Priority:** P0
**Status:** PLANNED

### Input
- 30 sample commits
- All dependency maps

### Procedure
For each layer in isolation:
1. Run selector with only that layer
2. Verify: selected set is always a superset of the layer's own results (trivially true for single layer)
3. For union: verify selected_union = union(layer1, layer2, ...) contains all tests from each layer

### Metrics
- Monotonicity check: For all commits, selected_layer_i <= selected_union
- Safety preservation: No test selected by any layer is missing from the union

### Acceptance Threshold
- 100% monotonicity across all commits
- 0 tests lost in union operation

---

## 4. Experiment E9: Dynamic Feature Safety

**Experiment ID:** E9
**Hypothesis:** The selector safely handles Python dynamic features that static analysis cannot fully capture.
**Priority:** P1
**Status:** PLANNED

### Test Categories

#### Category 1: Dynamic Imports
**Scenario:** Patch modifies code using `importlib.import_module()` or `__import__()`
**Expected:** Risk classifier flags as HIGH, adds all module tests
**Validation:** Verify fallback triggers, no miss

#### Category 2: Decorator Changes
**Scenario:** Patch modifies a decorator definition
**Expected:** Fallback detects decorator file change, adds all tests for decorated functions
**Validation:** Verify decorator analysis catches the change

#### Category 3: Monkey Patching
**Scenario:** Patch modifies code that monkey-patches built-ins or library functions
**Expected:** Risk classifier flags as HIGH (dynamic feature detected)
**Validation:** Verify fallback triggers

#### Category 4: eval/exec
**Scenario:** Patch modifies code containing `eval()` or `exec()` with dynamic strings
**Expected:** Risk classifier flags as HIGH
**Validation:** Verify fallback triggers

#### Category 5: getattr/setattr
**Scenario:** Patch modifies dynamic attribute access patterns
**Expected:** Risk classifier flags as MEDIUM or HIGH
**Validation:** Verify appropriate fallback level

### Metrics
- Fallback trigger rate per category
- Miss rate per category (must be 0)

### Acceptance Threshold
- 0 misses across all dynamic feature categories
- Fallback triggers appropriately (not too conservative, not too lenient)

---

## 5. Experiment E10: Synthetic Patch Safety

**Experiment ID:** E10
**Hypothesis:** The selector handles synthetic edge-case patches without crashes and with appropriate fallback.
**Priority:** P1
**Status:** PLANNED

### Synthetic Patch Types

1. **Empty patch:** No changes
2. **Whitespace only:** Formatting changes, no code changes
3. **Comment only:** Docstring or comment changes
4. **Single line change:** One line in one function
5. **New function:** Entirely new function added
6. **Function deleted:** Function removed
7. **Import changed:** Import statement modified
8. **Decorator added:** New decorator applied to existing function
9. **Global variable changed:** Module-level constant modified
10. **Multiple files:** 5+ files changed in one commit

### Procedure
1. Generate each synthetic patch type
2. Run selector on each
3. Verify: no crashes, valid output, appropriate selection
4. For patches that should trigger fallback: verify fallback activates

### Metrics
- Crash rate: 0%
- Valid output rate: 100%
- Appropriate fallback rate: 100%

### Acceptance Threshold
- 0 crashes
- 100% valid output
- Fallback triggers correctly for high-risk synthetic patches

---

## 6. Safety Score

A composite safety metric for tracking overall safety:

```
safety_score = (1 - total_missed / total_failing) * 100
```

Target: `safety_score = 100.0` (zero misses)

Minimum acceptable: `safety_score >= 99.0` (but any miss is catastrophic for score)

**Note:** Even 99% safety (1 miss in 100 failing tests) is unacceptable because one miss costs 300,000,000ms. The target is absolute: 100%.
