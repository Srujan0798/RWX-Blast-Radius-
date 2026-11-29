# Fallback and Error Handling

**Protocol:** P08
**Date:** 2026-11-21

---

## 1. Fallback Hierarchy

### Level 1: Normal Selection
Multi-layer fusion produces candidate test set. No fallback triggered for LOW risk.

### Level 2: Module-Level Fallback (MEDIUM/HIGH risk)
Add ALL tests in changed modules. Catches:
- New functions not in coverage
- Dynamic imports missed by static analysis
- Cross-module dependencies

### Level 3: Full-Suite Fallback (CRITICAL risk)
Add ALL tests in the entire suite. Triggered by:
- parser.py changes
- expressions.py changes
- conftest.py changes
- Decorator definition changes
- Any error in the selection pipeline

---

## 2. Error Handling by Module

| Module | Error | Response | Safety |
|---|---|---|---|
| M1 Input Validator | Missing file | Fatal exit | N/A |
| M2 Patch Parser | Malformed diff | Empty ChangeSet + Level 2 fallback | Safe |
| M3 Change Intelligence | Classification error | Default to HIGH risk | Safe |
| M4 Graph Engine | Missing map | Skip layer, continue | Medium |
| M5 Impact Analysis | Graph query error | Partial results + Level 2 fallback | Safe |
| M6 Test Selection | Union error | Level 3 fallback | Safe |
| M7 Fallback | Threshold error | Level 3 fallback | Safe |
| M8 Scheduler | Assignment error | Single worker, all tests | Safe |
| M9 Serializer | JSON error | Level 3 fallback | Safe |
| M10 Validation | Validation fail | Auto-fix or Level 3 fallback | Safe |

---

## 3. Global Exception Handler

```python
def process_commit_safe(patch_path, tests_meta, maps):
    try:
        return process_commit(patch_path, tests_meta, maps)
    except Exception:
        # Safest possible output
        all_tests = sorted(tests_meta.keys())
        return {"test_ids": all_tests, "workers": [all_tests]}
```

Any unhandled exception selects ALL tests. This guarantees zero misses at the cost of a higher score for that commit. One expensive commit is infinitely better than one missed failure.

---

## 4. Validation Failure Recovery

If M10 detects invalid output:
1. Attempt auto-fix: deduplicate, sort, remove invalid test IDs
2. If auto-fix fails: select ALL tests for that commit
3. Log the failure for post-run analysis

Never output invalid JSON. A validation failure on one commit should not crash the entire batch.
