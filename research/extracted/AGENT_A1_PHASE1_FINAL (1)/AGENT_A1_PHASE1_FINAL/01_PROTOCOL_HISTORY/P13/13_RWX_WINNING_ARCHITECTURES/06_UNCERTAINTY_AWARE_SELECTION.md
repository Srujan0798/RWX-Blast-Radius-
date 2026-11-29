# Architecture E — Uncertainty-Aware Conservative Selection

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** ARCHITECTURE HYPOTHESIS

---

## 1. Overview

The uncertainty-aware conservative selection architecture overlays any test selection mechanism with a tiered confidence system. Changes are classified by evidence strength, and conservative fallback rules add additional tests when evidence is weak. This architecture is the safety guarantee that enables aggressive precision in other layers.

**Core principle:** The 300-second miss penalty makes over-selection always preferable to under-selection. When evidence is weak, select more tests. When evidence is strong, select fewer.

---

## 2. Tiered Confidence System

### Tier 1 — Strong Direct Impact Evidence
**Characteristics:**
- Changed code was executed by the test in the baseline coverage
- Direct, unambiguous relationship between change and test

**Action:** Include test in primary selection. High confidence.

**Examples:**
- Function `parse()` changed → test that executed `parse()` in baseline
- Line 42 of `parser.py` changed → test that executed line 42 in baseline

**False negative risk:** LOW — Coverage directly records execution
**False positive risk:** LOW — Only tests that actually executed the code

---

### Tier 2 — Indirect Dependency Evidence
**Characteristics:**
- Changed module is imported by the test module
- Changed symbol is referenced by code the test executes
- No direct coverage evidence but structural relationship exists

**Action:** Include test in supplementary selection. Medium confidence.

**Examples:**
- `sqlglot/expressions.py` changed → test imports `sqlglot.expressions`
- Function `Expression.validate()` changed → test calls `validate()` (via call graph)
- Name "parse" changed → test uses name "parse" (via NameRTS graph)

**False negative risk:** MEDIUM — Test may not actually use the changed functionality
**False positive risk:** MEDIUM — Many tests may import a module without using changed functionality

---

### Tier 3 — Uncertain Relationships
**Characteristics:**
- Change involves dynamic Python features that static analysis cannot fully capture
- Change is in a module with broad usage patterns
- Limited evidence about which tests are affected

**Action:** Add ALL tests in changed modules. Conservative fallback.

**Indicators:**
- `eval()`, `exec()`, `compile()` in changed code
- `getattr()`, `setattr()`, `hasattr()` in changed code
- `__import__()` or dynamic import patterns
- Decorator definitions or changes
- Metaclass definitions or changes
- Monkey-patching patterns
- Global state modifications
- `*args`, `**kwargs` forwarding to unknown functions

**False negative risk:** VERY LOW — All module tests included
**False positive risk:** HIGH — Many unnecessary tests selected

---

### Tier 4 — Critical Infrastructure Changes
**Characteristics:**
- Change affects core infrastructure that all tests depend on
- The cost of missing ANY affected test exceeds the cost of running ALL tests

**Action:** Add ALL tests in the entire suite. Maximum conservative fallback.

**Triggers:**
- `sqlglot/parser.py` changed (central to all parsing)
- `sqlglot/expressions.py` changed (central to all AST nodes)
- `conftest.py` changed (affects all tests in directory)
- Fixture definitions changed (affects all tests using those fixtures)
- `sqlglot/optimizer/` core files changed
- Base dialect module changed (affects all dialect tests)
- Test framework or utility modules changed

**False negative risk:** ZERO — All tests included
**False positive risk:** MAXIMUM — Entire suite selected

---

## 3. Confidence Classification Algorithm

### Input
- Changed files, lines, functions from patch
- Code content of changed regions
- Module structure and centrality

### Output
- Risk level per commit: LOW / MEDIUM / HIGH / CRITICAL
- Fallback action: NONE / MODULE_TESTS / ALL_TESTS

### Algorithm
```python
def classify_commit_risk(changed_files, changed_lines, patch_content):
    risk_score = 0
    risk_factors = []

    # Factor 1: Number of files changed
    num_files = len(changed_files)
    if num_files >= 5:
        risk_score += 3
        risk_factors.append("many_files")
    elif num_files >= 2:
        risk_score += 1
        risk_factors.append("multiple_files")

    # Factor 2: Total lines changed
    total_lines = sum(len(lines) for lines in changed_lines.values())
    if total_lines >= 100:
        risk_score += 3
        risk_factors.append("many_lines")
    elif total_lines >= 20:
        risk_score += 1
        risk_factors.append("moderate_lines")

    # Factor 3: Core module involvement
    core_modules = {
        "sqlglot/parser.py", "sqlglot/expressions.py",
        "sqlglot/optimizer/", "sqlglot/dialects/base.py"
    }
    for f in changed_files:
        if any(f.startswith(cm) or f == cm for cm in core_modules):
            risk_score += 4
            risk_factors.append("core_module")
            break

    # Factor 4: Dynamic features in changed code
    dynamic_patterns = [r'eval', r'exec', r'getattr',
                        r'setattr', r'__import__', r'@\w+']
    for pattern in dynamic_patterns:
        if re.search(pattern, patch_content):
            risk_score += 2
            risk_factors.append("dynamic_features")
            break

    # Factor 5: Infrastructure files
    infra_patterns = [r'conftest\.py$', r'fixtures?', r'test_.*\.py$']
    for f in changed_files:
        if any(re.search(p, f) for p in infra_patterns):
            risk_score += 3
            risk_factors.append("infrastructure")
            break

    # Classification
    if risk_score >= 7:
        return "CRITICAL", "ALL_TESTS", risk_factors
    elif risk_score >= 4:
        return "HIGH", "MODULE_TESTS", risk_factors
    elif risk_score >= 2:
        return "MEDIUM", "NONE", risk_factors
    else:
        return "LOW", "NONE", risk_factors
```

---

## 4. Fallback Application Rules

| Risk Level | Selection Base | Fallback Action | Final Selection |
|---|---|---|---|
| LOW | Coverage + Import + NameRTS + Call | None | Union of all layers |
| MEDIUM | Coverage + Import + NameRTS + Call | Add tests in changed modules not already selected | Union + module tests |
| HIGH | Coverage + Import + NameRTS + Call | Add ALL tests in changed modules | Union + all module tests |
| CRITICAL | Coverage + Import + NameRTS + Call | Add ALL tests in entire suite | ALL tests |

---

## 5. Threshold Calibration (Phase 2 Experiment E5)

The risk thresholds above are initial estimates. They must be calibrated on the 30 sample commits to find the most aggressive settings that still achieve zero misses.

### Calibration Process
1. Start with conservative thresholds (lower risk_score thresholds = more conservative)
2. For each sample commit, compute risk level and fallback action
3. Compare selected tests to actual failing tests
4. If any miss occurs, make thresholds more conservative
5. If no misses and significant over-selection, make thresholds more aggressive
6. Iterate until zero misses with minimum over-selection

### Calibration Targets
- Zero misses on all 30 sample commits
- Minimum total over-selection penalty (< 50 simulated seconds vs no-fallback baseline)

---

## 6. Mathematical Justification

### Cost of Over-Selection vs Under-Selection

For a single commit with n selected tests (vs optimal n* tests):

**Over-selection cost:** At most (n - n*) × avg_test_duration_ms  
For n - n* = 50 extra tests at 100ms each: 5,000ms = 5s

**Under-selection cost (miss):** 300,000ms = 300s

**Break-even:** A miss is 60x more costly than over-selecting 50 extra tests.

### Expected Value of Conservative Fallback

For a commit with probability p of having an undetected dependency:

**Expected cost of no fallback:** p × 300,000ms  
**Expected cost of fallback (adding m extra tests):** m × avg_duration_ms

Fallback is justified when: p × 300,000 > m × avg_duration  
For m = 50, avg_duration = 100ms: p > 50 × 100 / 300,000 = 0.017 (1.7%)

**Conclusion:** If there is even a 2% chance of an undetected dependency, conservative fallback is mathematically justified.

---

## 7. Correctness Assumptions

1. Risk factors accurately identify commits with higher miss probability
2. Threshold calibration on sample set generalizes to unseen commits
3. Conservative fallback does not introduce new failure modes
4. Risk classification is fast enough to not materially affect CPU score

---

## 8. Failure Modes

| Failure | Cause | Impact | Mitigation |
|---|---|---|---|
| Thresholds too aggressive | Calibrated on unrepresentative sample | Misses on unseen commits | Err conservative; use cross-validation |
| Unknown risk factor | New type of change not in risk model | Misses | Tier 4 fallback for any unusual change |
| Risk classification error | Bug in classification logic | Incorrect fallback level | Simple, auditable logic; unit tests |
| Over-selection inflation | Too many commits classified HIGH/CRITICAL | Score > 150s | Calibrate thresholds to minimize over-selection |

---

## 9. Scoring Impact Analysis

**Strengths:**
- Provides mathematical safety guarantee against the 300-second penalty
- Enables aggressive precision in other layers (coverage, NameRTS) because fallback catches edge cases
- Tiered system minimizes over-selection while preserving safety
- Threshold calibration optimizes the safety-precision tradeoff

**Weaknesses:**
- Threshold calibration may overfit to sample commits
- Risk factors may not capture all high-risk change types
- Conservative fallback can significantly inflate score if triggered too often

**Verdict:** Essential overlay on any selection architecture. The mathematical justification (1.7% break-even probability) makes this the most important component for scoring.

---

## 10. Mermaid Decision Flow

```mermaid
flowchart TD
    A[Commit Patch] --> B[Parse Changed Files & Lines]
    B --> C[Compute Risk Score]
    C --> D{Risk Level?}
    D -->|LOW| E[Union of All Selection Layers]
    D -->|MEDIUM| F[Union + Module Tests]
    D -->|HIGH| G[Union + All Module Tests]
    D -->|CRITICAL| H[ALL Tests]
    E --> I[Selected Tests]
    F --> I
    G --> I
    H --> I
    I --> J[Worker Scheduler]
```
