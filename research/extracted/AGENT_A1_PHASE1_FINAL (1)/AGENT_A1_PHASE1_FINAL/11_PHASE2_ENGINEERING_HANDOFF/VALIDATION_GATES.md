# Validation Gates

**Protocol:** P11
**Date:** 2026-11-21
**Agent:** A1
**Phase:** Phase 2 Handoff

---

## 1. Purpose

Define the formal go/no-go gates that control Phase 2 progression. Each gate has specific acceptance criteria that must be met before proceeding to the next phase. No submission proceeds past a gate without explicit evidence.

---

## 2. Gate 0: Environment Ready

**When:** Before any code is written
**Owner:** Submitter
**Priority:** P0 — BLOCKING

### Criteria
- [ ] Python 3.11+ installed and verified
- [ ] Docker Desktop running
- [ ] Git configured
- [ ] pytest, pytest-cov, pytest-xdist installed
- [ ] At least 10 GB free disk space
- [ ] Competition starter archive downloaded and extracted
- [ ] Official README read and understood

### Evidence Required
```bash
python --version
docker --version
git --version
pip list | grep pytest
df -h .
```

### Go/No-Go
- **GO:** All criteria met. Proceed to Gate 1.
- **NO-GO:** Fix environment issues before proceeding.

---

## 3. Gate 1: Starter Inspection Complete

**When:** After extracting starter archive
**Owner:** Validator
**Priority:** P0 — BLOCKING

### Criteria
- [ ] All files inventoried
- [ ] README and scoring documentation read
- [ ] tests.json structure analyzed (count, durations, format)
- [ ] All 30 sample patches inspected
- [ ] Baseline selector and scorer located
- [ ] No discrepancies with Phase 1 understanding OR discrepancies documented

### Evidence Required
- File inventory list
- tests.json analysis (duration distribution, count)
- Patch analysis (change types, sizes)
- Discrepancy report (if any)

### Go/No-Go
- **GO:** Starter fully understood. Proceed to Gate 2.
- **NO-GO:** Document discrepancies, update architecture if needed.

---

## 4. Gate 2: Baseline Reproduced

**When:** After running official baseline selector
**Owner:** Validator
**Priority:** P0 — BLOCKING

### Criteria
- [ ] Baseline selector runs without errors
- [ ] Output format is valid JSON Lines
- [ ] Scorer accepts baseline output
- [ ] Score matches 1,614.1s within 1% OR discrepancy is explainable
- [ ] Per-commit breakdown recorded

### Evidence Required
- `experiments/E0_baseline_results.jsonl`
- `experiments/E0_scorer_output.txt`
- Score comparison table

### Go/No-Go
- **GO:** Scoring is understood. Proceed to Gate 3.
- **NO-GO:** STOP. Debug scoring interpretation before any implementation.

---

## 5. Gate 3: Core Modules Implemented

**When:** After M2, M3, M4, M5, M6, M7, M8, M9, M10 are implemented
**Owner:** Implementer
**Priority:** P0 — BLOCKING

### Criteria
- [ ] All 10 modules have source files
- [ ] All modules have unit tests
- [ ] Unit tests pass
- [ ] No syntax errors
- [ ] Module interfaces match specifications

### Evidence Required
```bash
python -m pytest tests/ -v
```

### Go/No-Go
- **GO:** Core modules ready. Proceed to Gate 4.
- **NO-GO:** Fix failing tests and syntax errors.

---

## 6. Gate 4: Integration Working

**When:** After selector.py integrates all modules
**Owner:** Implementer
**Priority:** P0 — BLOCKING

### Criteria
- [ ] selector.py runs on 3 sample commits without crashing
- [ ] Output is valid JSON Lines
- [ ] Output passes validator
- [ ] Completes in < 10 seconds for 3 commits

### Evidence Required
```bash
python selector.py patches/ tests.json maps/ > test_results.jsonl
python validator.py test_results.jsonl tests.json
```

### Go/No-Go
- **GO:** Integration works. Proceed to Gate 5.
- **NO-GO:** Debug integration issues.

---

## 7. Gate 5: Maps Built and Validated

**When:** After running all build scripts
**Owner:** Implementer + Validator
**Priority:** P0 — BLOCKING

### Criteria
- [ ] All 6 map files generated
- [ ] All map files are valid JSON
- [ ] Map validation script passes
- [ ] Maps committed to repository
- [ ] Maps fit within 20 MB repository limit

### Evidence Required
```bash
ls -la maps/
python build_scripts/validate_maps.py
du -sh maps/
```

### Go/No-Go
- **GO:** Maps ready. Proceed to Gate 6.
- **NO-GO:** Fix build script issues.

---

## 8. Gate 6: Full Sample Run

**When:** After running selector on all 30 sample commits
**Owner:** Validator
**Priority:** P0 — BLOCKING

### Criteria
- [ ] Selector runs on all 30 commits without crashing
- [ ] Output has exactly 30 lines
- [ ] All lines pass validator
- [ ] Output is deterministic (3 runs identical)
- [ ] Completes in < 60 seconds

### Evidence Required
```bash
python selector.py patches/ tests.json maps/ > results.jsonl
python validator.py results.jsonl tests.json
# Run 3 times for determinism check
```

### Go/No-Go
- **GO:** Selector is functional. Proceed to Gate 7.
- **NO-GO:** Fix crashes, validation errors, or non-determinism.

---

## 9. Gate 7: Docker Build Successful

**When:** After building Docker image
**Owner:** Submitter
**Priority:** P0 — BLOCKING

### Criteria
- [ ] Docker image builds successfully
- [ ] Build completes in < 10 minutes
- [ ] Container runs without errors
- [ ] Container output matches local output
- [ ] No network access at runtime

### Evidence Required
```bash
docker build -t rwx-selector .
docker run --rm rwx-selector > docker_results.jsonl
diff results.jsonl docker_results.jsonl
```

### Go/No-Go
- **GO:** Docker ready. Proceed to Gate 8.
- **NO-GO:** Fix Dockerfile or build issues.

---

## 10. Gate 8: Selection Correctness Validated

**When:** After running E5 (if sample answers available)
**Owner:** Validator
**Priority:** P0 — BLOCKING

### Criteria
- [ ] Zero missed failing tests on all 30 sample commits (if answers available)
- [ ] OR: No evidence of misses (if answers not available)
- [ ] Fallback layer prevents all residual misses (E14)
- [ ] Score is competitive (< 600s on samples)

### Evidence Required
- E5 results (selection correctness)
- E14 results (fallback ablation)
- Score comparison to baseline

### Go/No-Go
- **GO:** Safety validated. Proceed to Gate 9.
- **NO-GO:** Investigate misses, strengthen fallback, fix selection logic.

---

## 11. Gate 9: First Submission Ready

**When:** Before first official submission
**Owner:** Submitter + Validator
**Priority:** P0 — BLOCKING

### Criteria
- [ ] All P0 gates passed
- [ ] MIT license file included
- [ ] Repository is public (if required)
- [ ] No prohibited techniques used
- [ ] No hardcoded sample answers
- [ ] Determinism verified (E24)
- [ ] Docker reproducibility verified (E26)
- [ ] Code review checklist complete

### Evidence Required
- Gate completion checklist
- E24 determinism results
- E26 Docker results
- License file
- Compliance checklist

### Go/No-Go
- **GO:** SUBMIT to competition.
- **NO-GO:** Fix any blocking issue before submission.

---

## 12. Gate 10: Score Analysis and Optimization

**When:** After first submission results
**Owner:** Implementer + Validator
**Priority:** P1

### Criteria
- [ ] Official score received
- [ ] Score compared to baseline
- [ ] If score > 600s: investigate over-selection
- [ ] If misses detected: investigate and fix
- [ ] Optimization experiments run (E6, E16)

### Evidence Required
- Official score
- Score analysis report
- Experiment results

### Go/No-Go
- **GO:** Proceed with optimization. Prepare next submission.
- **NO-GO:** If misses detected, fix before next submission.

---

## 13. Gate Summary Table

| Gate | Name | Priority | Blocking? | Estimated Time |
|---|---|---|---|---|
| Gate 0 | Environment Ready | P0 | YES | 15 min |
| Gate 1 | Starter Inspection | P0 | YES | 30 min |
| Gate 2 | Baseline Reproduced | P0 | YES | 15 min |
| Gate 3 | Core Modules | P0 | YES | 2 hours |
| Gate 4 | Integration | P0 | YES | 30 min |
| Gate 5 | Maps Built | P0 | YES | 1 hour |
| Gate 6 | Full Sample Run | P0 | YES | 15 min |
| Gate 7 | Docker Build | P0 | YES | 15 min |
| Gate 8 | Selection Correctness | P0 | YES | 30 min |
| Gate 9 | First Submission | P0 | YES | 5 min |
| Gate 10 | Score Analysis | P1 | NO | 1 hour |

---

## 14. Gate Decision Log

| Gate | Date | Decision | Evidence | Owner |
|---|---|---|---|---|
| Gate 0 | TBD | PENDING | | Submitter |
| Gate 1 | TBD | PENDING | | Validator |
| Gate 2 | TBD | PENDING | | Validator |
| Gate 3 | TBD | PENDING | | Implementer |
| Gate 4 | TBD | PENDING | | Implementer |
| Gate 5 | TBD | PENDING | | Implementer |
| Gate 6 | TBD | PENDING | | Validator |
| Gate 7 | TBD | PENDING | | Submitter |
| Gate 8 | TBD | PENDING | | Validator |
| Gate 9 | TBD | PENDING | | Submitter |
| Gate 10 | TBD | PENDING | | Implementer |
