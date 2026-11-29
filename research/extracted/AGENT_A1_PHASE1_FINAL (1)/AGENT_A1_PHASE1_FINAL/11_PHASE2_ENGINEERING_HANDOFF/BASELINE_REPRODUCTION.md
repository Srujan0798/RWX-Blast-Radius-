# Baseline Reproduction

**Protocol:** P11
**Date:** 2026-11-21
**Agent:** A1
**Phase:** Phase 2 Handoff

---

## 1. Purpose

Reproduce the official baseline score of 1,614.1 simulated seconds to validate our understanding of the scoring function, input format, and evaluation process. This is the FIRST experiment to run in Phase 2 and is BLOCKING for all subsequent work.

---

## 2. Experiment E0: Baseline Reproduction

**Experiment ID:** E0
**Priority:** P0 — BLOCKING
**Status:** PLANNED (requires official starter archive)

### Objective
Confirm that the official baseline selector produces the documented score of 1,614.1 seconds when run on the official sample data.

### Hypothesis
The official baseline can be reproduced locally with the same input producing the same score within measurement tolerance.

### Prerequisites
- Official starter archive extracted
- tests.json present and valid
- patches/ directory with 30 sample commits
- Official baseline_selector.py present
- Official scorer.py present

### Procedure

#### Step 1: Verify File Structure
```bash
ls -la
cat README.md | head -50
ls patches/ | wc -l
python -c "import json; d=json.load(open('tests.json')); print(len(d), 'tests')"
```

#### Step 2: Run Baseline Selector
```bash
python baseline_selector.py > baseline_results.jsonl
```

#### Step 3: Inspect Baseline Output
```bash
wc -l baseline_results.jsonl    # Should be 30 lines
head -3 baseline_results.jsonl    # Inspect first 3 lines
```

Each line should be valid JSON with exactly:
```json
{"test_ids": [...], "workers": [[...], [...]]}
```

#### Step 4: Run Official Scorer
```bash
python scorer.py baseline_results.jsonl tests.json patches/
```

#### Step 5: Record Results
Capture:
- Total score
- Per-commit cost breakdown
- Number of workers per commit
- Selected test count per commit
- Any scorer warnings or errors

### Expected Output
- Total score: 1,614.1 seconds (documented baseline)
- 30 valid JSON lines in results.jsonl
- No scorer validation errors
- Score within 1% of documented baseline (accounting for environment differences)

### Acceptance Criteria
- [ ] Baseline score is reproduced within 1% OR discrepancy is explainable
- [ ] Output format passes all validation rules
- [ ] Scorer completes without errors
- [ ] Per-commit breakdown is recorded

### Failure Conditions
- Score differs by > 5% with no explainable cause: STOP and investigate
- Scorer rejects baseline output: Indicates our understanding of the format is wrong
- Scorer crashes: Indicates environment or dependency issue

---

## 3. Baseline Analysis

After reproducing the baseline, analyze:

### 3.1 Per-Commit Breakdown
For each of the 30 commits, record:
- Commit identifier
- Number of tests selected
- Number of workers used
- Worker load (makespan)
- Worker overhead (2000 * num_workers)
- Total commit cost

### 3.2 Baseline Strategy Analysis
The baseline likely uses:
- All tests selected for every commit
- Fixed number of workers (probably 3)
- Simple scheduling

Verify this by inspecting:
- Are all test IDs present in every commit's output?
- How many workers are used per commit?
- Is the worker assignment uniform?

### 3.3 Score Component Breakdown
```
Total score = sum over commits of:
  max(worker_load_ms) + 2000 * num_workers + 300000000 * missed
```

For the baseline:
- missed should be 0 (all tests selected)
- worker_load = sum of all test durations / num_workers (approximately)
- worker_overhead = 2000 * num_workers per commit

Calculate:
- What percentage of the total score is worker overhead?
- What percentage is test execution time?
- What is the average per-commit cost?

---

## 4. Baseline Reproduction Deliverables

1. **E0 Results File:** `experiments/E0_baseline_reproduction.md`
   - Total score
   - Per-commit breakdown table
   - Score component analysis
   - Any discrepancies or observations

2. **Baseline Output:** `experiments/E0_baseline_results.jsonl`
   - Copy of the baseline selector output

3. **Scorer Output:** `experiments/E0_scorer_output.txt`
   - Full scorer output

---

## 5. Next Steps After E0

Once E0 passes:
1. Proceed to E1 (Evaluator Compatibility) — verify our selector format
2. Proceed to E2-E4 (Input/Output/Determinism Validation)
3. Begin implementing the corrected D''+E''+F'' architecture

If E0 fails:
1. Document the failure mode
2. Re-read official documentation carefully
3. Check for environment differences
4. Do NOT proceed with implementation until scoring is fully understood
