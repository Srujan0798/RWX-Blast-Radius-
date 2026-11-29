# Input/Output Test Plan

**Protocol:** P09
**Date:** 2026-11-21
**Status:** PLANNED

---

## 1. Purpose

Validate that the selector correctly handles all input edge cases and produces strictly valid output according to the official rules. A single output validation failure invalidates the entire submission.

---

## 2. Experiment E2: Input Validation

**Experiment ID:** E2
**Hypothesis:** The selector handles all input edge cases without crashing.
**Priority:** P0

### Test Cases

#### Case 2.1: Missing tests.json
**Input:** No tests.json file
**Expected:** Fatal error with clear message, non-zero exit code
**Validation:** Process exits before producing output

#### Case 2.2: Missing patches directory
**Input:** Empty or missing patches/ directory
**Expected:** Empty results.jsonl or fatal error
**Validation:** No crash, graceful handling

#### Case 2.3: Empty patch file
**Input:** Patch file with zero bytes
**Expected:** Empty test selection (no tests needed for empty change)
**Validation:** Output is valid JSON with empty arrays

#### Case 2.4: Malformed unified diff
**Input:** Patch file that is not a valid unified diff
**Expected:** Parse error caught, fallback to safe selection
**Validation:** No crash, output is valid

#### Case 2.5: Binary file patch
**Input:** Patch containing binary file diff
**Expected:** Binary files ignored, process text files normally
**Validation:** No crash, valid output

#### Case 2.6: Multiple files in one patch
**Input:** Patch modifying 5+ files
**Expected:** All files parsed, all changes considered
**Validation:** Selected tests reflect all changed files

#### Case 2.7: File rename in patch
**Input:** Patch with rename detection (git diff with rename)
**Expected:** Both old and new file paths tracked
**Validation:** Changes in renamed files are considered

#### Case 2.8: File deletion in patch
**Input:** Patch deleting a file
**Expected:** Deleted file noted, no tests selected for it specifically
**Validation:** No crash, valid output

#### Case 2.9: New file addition
**Input:** Patch adding a completely new file
**Expected:** New file parsed for symbols, import relationships considered
**Validation:** Tests for importers of new module are selected

### Metrics
- Crash rate: 0% for all cases
- Valid output rate: 100%
- Error message clarity: all errors are actionable

### Acceptance Threshold
- 0 crashes across all test cases
- 100% valid output rate

---

## 3. Experiment E3: Output Validation

**Experiment ID:** E3
**Hypothesis:** The selector produces output that passes all 8 official validation rules.
**Priority:** P0 — BLOCKING

### Validation Rules (from official documentation)

1. **Rule 1:** Each line is valid JSON
2. **Rule 2:** Each JSON object has exactly "test_ids" and "workers" fields
3. **Rule 3:** "test_ids" is a list of integers
4. **Rule 4:** All test_ids exist in tests.json
5. **Rule 5:** No duplicate test_ids within a commit
6. **Rule 6:** "workers" is a list of lists of integers
7. **Rule 7:** Each worker's tests are a subset of test_ids
8. **Rule 8:** Union of all workers equals test_ids, no overlap between workers
9. **Rule 9:** At most 8 workers

### Test Cases

#### Case 3.1: Empty selection
**Expected:** `{"test_ids": [], "workers": []}`
**Validation:** Passes all rules

#### Case 3.2: Single test, one worker
**Expected:** `{"test_ids": [5], "workers": [[5]]}`
**Validation:** Passes all rules

#### Case 3.3: Multiple tests, one worker
**Expected:** `{"test_ids": [1, 2, 3], "workers": [[1, 2, 3]]}`
**Validation:** Passes all rules

#### Case 3.4: Multiple tests, multiple workers
**Expected:** `{"test_ids": [1, 2, 3, 4], "workers": [[1, 2], [3, 4]]}`
**Validation:** Passes all rules

#### Case 3.5: Duplicate test IDs (injected bug)
**Expected:** Validator catches duplicate, auto-fix or fallback
**Validation:** No invalid output written

#### Case 3.6: Test ID not in tests.json (injected bug)
**Expected:** Validator catches invalid ID, auto-fix or fallback
**Validation:** No invalid output written

#### Case 3.7: Worker overlap (injected bug)
**Expected:** Validator catches overlap, auto-fix or fallback
**Validation:** No invalid output written

#### Case 3.8: More than 8 workers (injected bug)
**Expected:** Validator catches excess workers, auto-fix or fallback
**Validation:** No invalid output written

#### Case 3.9: Missing field (injected bug)
**Expected:** Validator catches missing field, auto-fix or fallback
**Validation:** No invalid output written

### Metrics
- Validation pass rate: 100%
- Auto-fix success rate: 100% for recoverable errors
- Fallback rate: < 1% for normal operation

### Acceptance Threshold
- 100% validation pass rate on all test cases
- 0% invalid output written to results.jsonl

---

## 4. Experiment E4: Determinism Validation

**Experiment ID:** E4
**Hypothesis:** The selector produces identical output for identical input across multiple runs.
**Priority:** P0

### Procedure
1. Run selector on the same 30 sample commits 3 times
2. Compare results.jsonl line by line
3. Verify byte-for-byte equality

### Metrics
- Run-to-run consistency: 100%

### Acceptance Threshold
- 100% identical output across 3 runs

### Failure Condition
- Any difference between runs indicates non-determinism source
