# Phase 2 Validation Runbook

**Protocol:** P09
**Date:** 2026-11-21
**Status:** PLANNED

---

## 1. Purpose

The Phase 2 Validation Runbook is the operational guide for executing all experiments during Phase 2. It provides step-by-step instructions, expected outputs, decision points, and rollback procedures. This is the playbook that the agent team follows during implementation and validation.

---

## 2. Pre-Experiment Setup

### Step 1: Environment Verification (5 minutes)
```bash
# Verify Python version
python --version  # Should be 3.11+

# Verify Docker is available
docker --version

# Verify git is available
git --version

# Check available disk space
df -h .
```

### Step 2: Repository Setup (5 minutes)
```bash
# Clone or update the RWX repository
git clone <repo-url> rwx-blast-radius
cd rwx-blast-radius

# Verify directory structure
ls -la src/ tests/ maps/ build_scripts/
```

### Step 3: Dependency Installation (2 minutes)
```bash
# Install build-time dependencies only
pip install pytest pytest-cov pytest-xdist

# Verify no non-stdlib dependencies at runtime
grep -r "^import" src/ | grep -v "json\|ast\|re\|os\|sys\|pathlib\|collections\|typing\|time\|tracemalloc"
# Should return nothing
```

---

## 3. Experiment Execution Procedures

### E0: Baseline Reproduction

**When:** Hour 0 (immediately after environment setup)
**Owner:** A3
**Time:** 15 minutes
**Blocking:** YES

```bash
# 1. Extract official starter archive
tar -xzf starter-archive.tar.gz

# 2. Run official baseline selector
cd starter-archive
python baseline_selector.py > results.jsonl

# 3. Run official scorer
python scorer.py results.jsonl tests.json patches/

# 4. Record output
cat score_output.txt
```

**Expected Result:** Score matches 1,614.1s within 1%
**If Failed:** STOP. Do not proceed until scoring is understood.

---

### E1: Evaluator Compatibility

**When:** After E0 passes
**Owner:** A7
**Time:** 10 minutes
**Blocking:** YES

```bash
# 1. Run our selector on sample commits
python src/selector.py patches/ tests.json maps/ > our_results.jsonl

# 2. Run official scorer
python scorer.py our_results.jsonl tests.json patches/

# 3. Compare our internal score to scorer output
python scripts/compare_scores.py our_results.jsonl tests.json patches/
```

**Expected Result:** Scorer accepts output, score discrepancy < 0.1%
**If Failed:** Fix output format or scoring calculation.

---

### E2-E4: Input, Output, and Determinism Validation

**When:** After selector skeleton is implemented
**Owner:** A7
**Time:** 30 minutes (parallel)
**Blocking:** YES

```bash
# Run all validation tests
python -m pytest tests/test_input_validation.py -v
python -m pytest tests/test_output_validation.py -v
python -m pytest tests/test_determinism.py -v
```

**Expected Result:** All tests pass
**If Failed:** Fix contract violations before proceeding.

---

### E5: Selection Correctness

**When:** After core selection logic is implemented
**Owner:** A6
**Time:** 30 minutes
**Blocking:** YES

```bash
# Run selector on all 30 sample commits
python src/selector.py patches/ tests.json maps/ > results.jsonl

# Compare to ground truth
python scripts/analyze_selection.py results.jsonl tests.json patches/ answers/
```

**Expected Result:** Zero missed failing tests across all 30 commits
**If Failed:** Analyze misses, identify gaps, fix selection logic or fallback.

---

### E7: Fallback Effectiveness

**When:** After E5
**Owner:** A6
**Time:** 20 minutes
**Blocking:** YES

```bash
# Run with fallback disabled
python src/selector.py --no-fallback patches/ tests.json maps/ > no_fallback_results.jsonl

# Compare
python scripts/compare_fallback.py results.jsonl no_fallback_results.jsonl tests.json patches/ answers/
```

**Expected Result:** Fallback prevents all residual misses, score increase < 50s
**If Failed:** Adjust fallback thresholds.

---

### E6: Per-Layer Recall Analysis

**When:** After E5 passes
**Owner:** A4
**Time:** 30 minutes
**Blocking:** NO

```bash
# Run each layer in isolation
python scripts/evaluate_layer.py --layer coverage
python scripts/evaluate_layer.py --layer import
python scripts/evaluate_layer.py --layer name_rts
python scripts/evaluate_layer.py --layer call_graph

# Generate layer contribution report
python scripts/layer_report.py
```

**Expected Result:** Each layer has marginal contribution > 0
**Decision:** Drop layers with zero marginal contribution.

---

### E14: Fallback Ablation (CRITICAL SAFETY TEST)

**When:** After E5 and E7
**Owner:** A6
**Time:** 20 minutes
**Blocking:** YES

```bash
# Run without fallback
python src/selector.py --no-fallback patches/ tests.json maps/ > no_fb.jsonl

# Check for misses
python scripts/check_misses.py no_fb.jsonl tests.json patches/ answers/
```

**Expected Result:** May show misses (proving fallback is necessary)
**If No Misses Without Fallback:** Fallback may be over-conservative. Consider relaxing.
**If Misses Without Fallback:** Fallback is PROVEN ESSENTIAL.

---

### E16: Worker Scheduling Comparison

**When:** After core selection works
**Owner:** A6
**Time:** 15 minutes
**Blocking:** NO

```bash
# Run scheduling benchmark
python scripts/benchmark_scheduling.py results.jsonl tests.json
```

**Expected Result:** Dynamic LPT saves >= 20s vs fixed 1-worker
**Decision:** Keep dynamic scheduling if savings >= 20s.

---

### E18-E20: Performance Profiling

**When:** After implementation is complete
**Owner:** A7
**Time:** 30 minutes
**Blocking:** NO

```bash
# Runtime profiling
python -m cProfile -o profile.stats src/selector.py patches/ tests.json maps/
python scripts/analyze_profile.py profile.stats

# Memory profiling
python scripts/profile_memory.py src/selector.py patches/ tests.json maps/

# Build profiling
python scripts/profile_build.py
```

**Expected Result:** Runtime < 12s, memory < 50MB, build < 20min (local)
**If Failed:** Optimize bottlenecks or simplify architecture.

---

### E24: Determinism Validation

**When:** Before every submission
**Owner:** A7
**Time:** 10 minutes
**Blocking:** YES

```bash
# Run 3 times and compare
python src/selector.py patches/ tests.json maps/ > run1.jsonl
python src/selector.py patches/ tests.json maps/ > run2.jsonl
python src/selector.py patches/ tests.json maps/ > run3.jsonl

diff run1.jsonl run2.jsonl
diff run2.jsonl run3.jsonl
```

**Expected Result:** Zero differences between all 3 runs
**If Failed:** Fix non-determinism source before submission.

---

### E26: Docker Reproducibility

**When:** Before first submission
**Owner:** A3
**Time:** 15 minutes
**Blocking:** YES

```bash
# Clean build
docker build --no-cache -t rwx-selector .

# Run in container
docker run --rm -v $(pwd)/patches:/patches -v $(pwd)/tests.json:/tests.json rwx-selector

# Compare output to local run
diff local_results.jsonl docker_results.jsonl
```

**Expected Result:** Build succeeds in < 10 min, output identical to local
**If Failed:** Fix Docker build issues.

---

## 4. Decision Points During Phase 2

### Decision Point 1: After E0 (Hour 0.5)
**Question:** Does baseline score match official documentation?
- YES -> Proceed to implementation
- NO -> STOP. Debug scoring interpretation.

### Decision Point 2: After E5 (Hour 2-3)
**Question:** Are there zero misses on 30 sample commits?
- YES -> Proceed to optimization
- NO -> Analyze misses, fix gaps, re-run E5

### Decision Point 3: After E14 (Hour 3-4)
**Question:** Does fallback prevent misses?
- YES -> Fallback is essential. Keep it.
- NO -> Fallback may be unnecessary. Consider relaxing thresholds.

### Decision Point 4: After E6 (Hour 4-5)
**Question:** Which layers have marginal value?
- All layers valuable -> Keep D+E+F
- Call graph marginal < 2% -> Drop Layer 4
- NameRTS marginal < 2% -> Consider dropping Layer 3

### Decision Point 5: Before First Submission (Hour 3-4)
**Question:** Do all P0 experiments pass?
- YES -> SUBMIT
- NO -> Fix blocking issues before submission

### Decision Point 6: After First Submission (Hour 4+)
**Question:** What is the official score?
- Score < 500s -> Competitive. Focus on precision optimization.
- Score 500-800s -> Investigate over-selection. Relax thresholds.
- Score > 800s or misses detected -> Investigate misses immediately. Make fallback more conservative.

---

## 5. Rollback Procedures

### Rollback 1: Coverage Build Fails
**Trigger:** E1 shows coverage build exceeds time limit or fails
**Action:**
1. Switch to import + NameRTS-only architecture (Backup 2: C + F)
2. Remove coverage map dependency from selector
3. Strengthen fallback rules to compensate for lost precision
4. Re-run E5 to verify zero misses

### Rollback 2: NameRTS Too Complex
**Trigger:** NameRTS graph build fails or is too slow
**Action:**
1. Switch to simplified architecture (Backup 1: A + E + F)
2. Use coverage + import + fallback only
3. Re-run E5 to verify zero misses

### Rollback 3: Misses Detected on Sample Set
**Trigger:** E5 shows > 0 misses
**Action:**
1. Analyze each miss: which layer missed it, why
2. Add fallback rules for the gap type
3. If coverage gaps: add rule for uncovered functions
4. If import gaps: strengthen module-level fallback
5. If NameRTS gaps: improve propagation or add conservative rules
6. Re-run E5 until zero misses

### Rollback 4: Time Running Out
**Trigger:** < 2 hours remaining, no competitive submission
**Action:**
1. Switch to emergency architecture (Backup 3: All tests + 1 worker)
2. Verify output is valid
3. SUBMIT immediately
4. A submission with a high score is better than no submission

---

## 6. Daily Validation Checklist

During Phase 2, run this checklist at least every 6 hours:

- [ ] E0: Baseline still reproducible
- [ ] E5: Zero misses on sample commits
- [ ] E24: Determinism verified
- [ ] E26: Docker build succeeds
- [ ] All unit tests pass
- [ ] Output validation passes
- [ ] No hardcoded sample answers
- [ ] No prohibited techniques
- [ ] Code review checklist complete
- [ ] Leaderboard score recorded

---

## 7. Experiment Result Recording

After every experiment, record results in the benchmark ledger:

```bash
# Record experiment result
python scripts/record_experiment.py   --id E5   --architecture D+E+F   --result PASS   --score 420.5   --misses 0   --notes "Zero misses confirmed on all 30 sample commits"
```

All results are stored in `15_RWX_EXPERIMENTAL_VALIDATION/benchmark_results.csv`.

---

## 8. Communication During Phase 2

### Success Reporting
When an experiment passes, report:
- Experiment ID
- Result (PASS/FAIL)
- Key metrics
- Decision triggered
- Next steps

### Failure Reporting
When an experiment fails, report:
- Experiment ID
- Failure mode
- Evidence (logs, output)
- Proposed fix
- Estimated time to fix
- Whether it blocks the critical path

### Submission Reporting
Before every submission, report:
- Architecture version
- Experiment status (which gates passed)
- Known issues
- Expected score range
- Risk assessment
