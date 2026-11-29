# Generalization Test Plan

**Protocol:** P09
**Date:** 2026-11-21
**Status:** PLANNED

---

## 1. Purpose

The final evaluation contains unseen changes. This plan designs experiments to test whether the D+E+F architecture generalizes beyond the 30 sample commits without overfitting.

---

## 2. Overfitting Risks

### Risk 1: Threshold Overfitting
Calibrating risk thresholds on the 30 sample commits may produce thresholds that do not generalize to unseen change patterns.

**Mitigation:**
- Cross-validation: calibrate on 20, validate on 10 held-out
- Conservative thresholds: err on the side of over-selection
- Structural validation: test on synthetic patches of different categories

### Risk 2: Layer Bias
If the 30 sample commits are dominated by certain change types (e.g., parser changes), the architecture may be over-optimized for those types.

**Mitigation:**
- Analyze distribution of change types in sample commits
- Test on synthetic patches covering underrepresented categories
- Ensure fallback handles all change types

### Risk 3: Coverage Map Staleness
The coverage map is built from the baseline commit. If evaluation commits introduce new code paths not in the baseline, coverage lookups will miss them.

**Mitigation:**
- Fallback for new files and functions (not in coverage map)
- Import graph and NameRTS handle new code through symbol relationships
- Risk classifier flags new file additions as MEDIUM/HIGH

---

## 3. Experiment E21: Change Type Distribution Analysis

**Experiment ID:** E21
**Hypothesis:** The 30 sample commits cover a representative distribution of change types.
**Priority:** P1
**Status:** PLANNED

### Procedure
1. Parse all 30 sample patches
2. Categorize each commit by change type:
   - Single file, single function
   - Single file, multiple functions
   - Multiple files, same module
   - Multiple files, cross-module
   - Import changes only
   - New file addition
   - File deletion
   - Refactoring (renames, moves)
   - Core module changes (parser, expressions)
   - Test file changes

3. Count frequency of each category

### Metrics
- Distribution of change types
- Coverage of categories by our architecture
- Underrepresented categories

### Decision Criteria
- If any category has < 2 examples: increase synthetic testing for that category
- If core module changes are rare: ensure fallback is sufficiently conservative

---

## 4. Experiment E22: Synthetic Generalization Testing

**Experiment ID:** E22
**Hypothesis:** The selector handles change types not well-represented in the sample set.
**Priority:** P1
**Status:** PLANNED

### Synthetic Change Categories

#### Category 1: Metaclass Changes
**Scenario:** Patch modifies a metaclass definition
**Expected:** Risk classifier flags as HIGH (dynamic Python feature)
**Validation:** Verify fallback triggers, no crash

#### Category 2: Descriptor Changes
**Scenario:** Patch modifies __get__, __set__, or __delete__ methods
**Expected:** Risk classifier flags as MEDIUM/HIGH
**Validation:** Verify appropriate fallback

#### Category 3: Context Manager Changes
**Scenario:** Patch modifies __enter__ or __exit__ methods
**Expected:** Risk classifier flags as MEDIUM
**Validation:** Verify tests in affected modules are selected

#### Category 4: Iterator Changes
**Scenario:** Patch modifies __iter__, __next__, or generator functions
**Expected:** NameRTS propagation catches usage, or fallback triggers
**Validation:** Verify no miss

#### Category 5: Exception Hierarchy Changes
**Scenario:** Patch modifies exception class definitions
**Expected:** Import graph catches, NameRTS propagates
**Validation:** Verify tests importing the exception module are selected

#### Category 6: Abstract Base Class Changes
**Scenario:** Patch modifies ABC or abstractmethod definitions
**Expected:** Risk classifier flags as MEDIUM (inheritance changes)
**Validation:** Verify tests for implementing classes are selected

#### Category 7: Property Changes
**Scenario:** Patch modifies @property definitions
**Expected:** NameRTS catches decorator pattern, or fallback
**Validation:** Verify tests using the property are selected

#### Category 8: Cross-Package Changes
**Scenario:** Patch modifies code in sqlglot/ that affects tests in tests/dialects/
**Expected:** Import graph and NameRTS catch cross-package dependencies
**Validation:** Verify cross-package tests are selected

### Metrics
- Crash rate: 0% across all categories
- Valid output rate: 100%
- Fallback trigger rate per category

---

## 5. Experiment E23: Leave-One-Category-Out Validation

**Experiment ID:** E23
**Hypothesis:** The architecture generalizes when trained on a subset of change types and tested on held-out types.
**Priority:** P2
**Status:** PLANNED

### Procedure
1. Group sample commits by change type category
2. For each category:
   - Train risk thresholds on all commits EXCEPT that category
   - Test on the held-out category
   - Measure miss rate and score

### Metrics
- Miss rate per held-out category
- Score per held-out category
- Threshold stability across categories

### Acceptance Threshold
- No category shows > 0 misses when held out
- Score increase < 20% when any category is held out

---

## 6. Generalization Acceptance Criteria

| Criterion | Threshold | Blocking? |
|---|---|---|
| All synthetic change types handled without crash | 100% | YES |
| No category shows disproportionate miss rate | < 1 miss per category | YES |
| Thresholds stable across change types | < 20% score variance | NO |
| Underrepresented categories have synthetic coverage | >= 2 examples each | NO |
