# Selection Correctness Plan

**Protocol:** P09
**Date:** 2026-11-21
**Status:** PLANNED

---

## 1. Purpose

Validate that the selected test set for each commit includes all failing tests. This is the most critical correctness validation because a single missed failing test costs 300,000,000ms — more than 5,000x the typical no-miss score.

---

## 2. Experiment E5: Selection Correctness on Sample Commits

**Experiment ID:** E5
**Hypothesis:** The D+E+F architecture selects all failing tests for all 30 sample commits (zero misses).
**Priority:** P0 — BLOCKING
**Status:** PLANNED (requires official sample answers)

### Input
- 30 sample commit patches from official starter archive
- tests.json with test inventory
- Precomputed dependency maps (from build-time pipeline)
- Official sample answers (ground truth failing tests per commit)

### Procedure
1. Run the selector on each of the 30 sample commits
2. For each commit, compare selected test IDs to ground truth failing tests
3. Record: selected tests, failing tests, missed tests, extra tests
4. Compute per-commit and aggregate metrics

### Metrics

#### Per-Commit Metrics
- `selected_count`: number of tests selected
- `failing_count`: number of tests that actually fail
- `missed_count`: failing tests NOT selected (CRITICAL — must be 0)
- `extra_count`: selected tests that do not fail (false positives)
- `recall`: failing_selected / failing_count
- `precision_proxy`: failing_count / selected_count (approximation)
- `reduction_ratio`: (total_tests - selected_count) / total_tests

#### Aggregate Metrics
- `total_missed`: sum of missed_count across all commits (MUST BE 0)
- `total_selected`: sum of selected_count
- `average_recall`: mean recall across commits
- `average_precision_proxy`: mean precision proxy
- `average_reduction`: mean reduction ratio

### Acceptance Threshold
- `total_missed == 0` for all 30 sample commits: PASS
- `total_missed > 0`: FAIL — architecture requires modification

### Failure Condition
- Any missed failing test indicates a bug or gap in the selection logic
- Must identify: which layer(s) missed the test, why, and how to fix

### Compliance Check
- PERMITTED — Uses official sample data for validation
- Does NOT use sample answers to build lookup tables

---

## 3. Experiment E6: Per-Layer Recall Analysis

**Experiment ID:** E6
**Hypothesis:** Each selection layer contributes unique failing tests that other layers miss.
**Priority:** P1
**Status:** PLANNED

### Input
- Same as E5

### Procedure
For each commit and each layer:
1. Run selector with ONLY that layer active
2. Record which failing tests are caught
3. Compute marginal contribution: tests caught by this layer but no other

### Metrics

| Layer | Total Caught | Marginal | % of All Failing |
|---|---|---|---|
| Coverage only | X | X - overlap | X% |
| Import only | Y | Y - overlap | Y% |
| NameRTS only | Z | Z - overlap | Z% |
| Call Graph only | W | W - overlap | W% |
| Union (all layers) | U | U | 100% (target) |

### Acceptance Threshold
- Union recall >= 90% (before fallback)
- Each layer has marginal contribution > 0 (otherwise, consider dropping)

### Decision Criteria
- If coverage recall < 80%: investigate coverage gaps (new code, unexecuted paths)
- If NameRTS marginal < 2%: consider dropping or simplifying
- If call graph marginal < 2%: consider dropping (per AD08)
- If union recall < 85%: broaden fallback rules or add layers

---

## 4. Experiment E7: Fallback Effectiveness

**Experiment ID:** E7
**Hypothesis:** The uncertainty-aware fallback prevents all misses without catastrophic over-selection.
**Priority:** P0
**Status:** PLANNED

### Input
- Same as E5

### Procedure
1. Run selector with fallback DISABLED (layers only)
2. Record misses and score
3. Run selector with fallback ENABLED
4. Compare: misses prevented, score increase

### Metrics
- `misses_without_fallback`: number of missed failing tests with layers only
- `misses_with_fallback`: number with fallback (target: 0)
- `score_increase`: additional cost from fallback-added tests
- `misses_prevented_per_second`: tradeoff metric

### Acceptance Threshold
- `misses_with_fallback == 0`
- `score_increase < 50,000ms` total across 30 commits (conservative threshold)

### Decision Criteria
- If fallback prevents > 5 misses: fallback is essential, keep it
- If fallback adds > 100 tests per commit on average: too conservative, relax thresholds
- If fallback prevents 0 misses: may be unnecessary, but keep for safety

---

## 5. Miss Analysis Protocol

When a miss is detected, the following analysis must be performed:

### Step 1: Identify the Missed Test
- Test ID, module, function
- Duration, what it tests

### Step 2: Identify the Changed Code
- Which file, function, line was changed
- What type of change (function body, signature, import, decorator, etc.)

### Step 3: Determine Why Each Layer Missed It
- Coverage: Was the changed function in the coverage map? Was it executed by the missed test in baseline?
- Import: Does the test module import the changed module? Directly or indirectly?
- NameRTS: Does the test use a name defined by the changed element? Was the name propagated?
- Call Graph: Does the test call the changed function? Was the edge detected?

### Step 4: Classify the Gap
- **Coverage gap:** Changed function not in baseline coverage (new code, unexecuted)
- **Import gap:** Indirect dependency not captured by import graph
- **NameRTS gap:** Name propagation missed (common name filtered, context mismatch)
- **Call graph gap:** Dynamic dispatch, decorator, or callback missed
- **Fallback gap:** Risk classification failed to flag the change as risky

### Step 5: Propose Fix
- Add rule to risk classifier
- Improve graph construction
- Adjust thresholds
- Add special-case handling

### Step 6: Validate Fix
- Re-run E5 on the affected commit
- Verify the previously missed test is now selected
- Ensure no new misses are introduced

---

## 6. Correctness Acceptance Criteria

| Criterion | Threshold | Blocking? |
|---|---|---|
| Zero misses on 30 samples | 0 missed tests | YES |
| Union recall >= 90% | >= 90% before fallback | YES |
| Fallback prevents all residual misses | 0 misses with fallback | YES |
| Score with fallback < 600s | < 600,000ms total | NO (but target is 400-450s) |
