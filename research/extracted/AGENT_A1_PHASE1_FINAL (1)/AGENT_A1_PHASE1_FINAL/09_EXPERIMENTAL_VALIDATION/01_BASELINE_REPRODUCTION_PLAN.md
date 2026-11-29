# Baseline Reproduction Plan

**Protocol:** P09
**Date:** 2026-11-21
**Status:** PLANNED

---

## 1. Purpose

Establish a trusted local measurement environment that reproduces the official baseline score of 1,614.1 simulated seconds. This validates our understanding of the scoring function, input format, and evaluation process before testing any new architecture.

---

## 2. Experiment E0: Baseline Reproduction

**Experiment ID:** E0
**Architecture:** Official baseline (all tests, 3 workers)
**Hypothesis:** The official baseline selector can be reproduced locally with the same input producing the same score within measurement tolerance.
**Priority:** P0 — BLOCKING

### Input
- Official starter archive (provided in Phase 2)
- tests.json from starter archive
- 30 sample commit patches from starter archive
- Official scorer script from starter archive

### Procedure
1. Extract the official starter archive
2. Verify file structure matches documentation
3. Run the official baseline selector on the 30 sample commits
4. Capture stdout (results.jsonl)
5. Run the official scorer on the output
6. Record: total score, per-commit scores, worker assignments
7. Compare to documented baseline: 1,614.1 seconds

### Expected Output
- results.jsonl with 30 valid JSON lines
- Scorer output showing total score
- Score within 1% of 1,614.1 (accounting for environment differences)

### Metrics
- Total simulated score
- Per-commit cost breakdown (makespan + worker penalty)
- Number of workers per commit
- Selected test count per commit

### Acceptance Threshold
- Score matches documented baseline within 1% OR
- Any discrepancy is explainable by environment differences and documented

### Failure Condition
- Score differs by > 5% with no explainable cause
- Output format rejected by official scorer
- Scorer crashes or produces invalid results

### Compliance Check
- Uses only official starter files and scorer
- No modification of official evaluation code
- PERMITTED

### Reproducibility
```bash
# E0 reproduction command (to be run in Phase 2)
cd starter-archive/
python baseline_selector.py  # official baseline
python scorer.py results.jsonl tests.json patches/
```

---

## 3. Experiment E1: Official Evaluator Compatibility

**Experiment ID:** E1
**Architecture:** All candidate architectures
**Hypothesis:** Our selector output format is fully compatible with the official scorer.
**Priority:** P0 — BLOCKING

### Input
- results.jsonl from our selector
- tests.json from starter archive
- Official scorer script

### Procedure
1. Run our selector on sample commits
2. Run official scorer on the output
3. Verify scorer accepts the format without errors
4. Compare our computed score to scorer output

### Expected Output
- Scorer accepts output with no validation errors
- Our internal score calculation matches scorer output

### Metrics
- Scorer validation pass/fail
- Score discrepancy (ours vs scorer)

### Acceptance Threshold
- Zero scorer validation errors
- Score discrepancy < 0.1%

### Failure Condition
- Scorer rejects our output format
- Score discrepancy > 1% (indicates scoring bug)

### Compliance Check
- PERMITTED — Format validation is essential

---

## 4. Baseline Understanding Checklist

Before proceeding to any other experiments, confirm:

- [ ] Baseline score is reproducible
- [ ] Scoring function is fully understood
- [ ] Input format (patches, tests.json) is confirmed
- [ ] Output format (results.jsonl) is confirmed
- [ ] Worker penalty (2000ms per worker) is confirmed
- [ ] Miss penalty (300,000,000ms) is confirmed
- [ ] CPU and time limits are confirmed
- [ ] Docker build process is confirmed

**None of these are checked until Phase 2 execution.**
