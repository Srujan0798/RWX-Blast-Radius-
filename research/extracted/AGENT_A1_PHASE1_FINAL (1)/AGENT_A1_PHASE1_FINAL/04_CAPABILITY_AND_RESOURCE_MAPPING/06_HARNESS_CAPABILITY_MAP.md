# RWX Blast Radius — Harness Capability Map

**Protocol:** P04
**Date:** 2026-11-21

---

## 1. Harness Purpose

The harness is the local development, testing, and evaluation loop. It enables rapid iteration without submitting to the competition platform. A well-designed harness can provide 10–50x faster feedback than platform submissions.

---

## 2. Harness Components

### Component 1: Build Harness (`build.sh`)

**Purpose:** Build the Docker image with precomputed maps.

**Functionality:**
1. Clone sqlglot at pinned commit (or use cached clone)
2. Install pinned dependencies
3. Run full test suite with coverage recording
4. Build import graph from source
5. Build call graph from AST (if feasible)
6. Build fixture map from conftest analysis (if feasible)
7. Serialize all maps as JSON
8. Build Docker image with maps included
9. Report build time and map sizes

**Inputs:**
- Dockerfile
- requirements-build.txt
- build_maps.py (map generation script)
- selector source code

**Outputs:**
- Docker image tagged `blast-radius-selector:latest`
- Build log with timing and size information

**Success Criteria:**
- Build completes within 10 minutes
- All maps generated successfully
- Image size reasonable
- No errors in build log

---

### Component 2: Local Test Harness (`test.sh`)

**Purpose:** Run the selector on the 30 sample commits with local scorer.

**Functionality:**
1. Run Docker container with sample data mounted at `/data`
2. Capture stdout (selector output)
3. Run local scorer (`score.py`) on output
4. Report score, simulated seconds, CPU time, misses
5. Compare to previous best score

**Inputs:**
- Docker image from build harness
- Sample data from blast-radius-sample.tar.gz
- score.py from starter kit

**Outputs:**
- Selector output (JSON lines)
- Scorer report (score, simulated, CPU, misses)
- Comparison to previous best

**Success Criteria:**
- Selector runs within 3-minute limit
- Output passes validation (no `not_json`, `wrong_shape`, etc.)
- Score is computed and recorded
- No crashes or timeouts

---

### Component 3: Benchmark Harness (`benchmark.py`)

**Purpose:** Compare multiple selector variants and track score evolution.

**Functionality:**
1. Run selector variant A (e.g., import graph only)
2. Run selector variant B (e.g., import + coverage)
3. Run selector variant C (e.g., import + coverage + call graph)
4. Run selector variant D (e.g., variant B + risk stratification)
5. Record scores, simulated seconds, CPU time, misses for each
6. Generate comparison table
7. Track score evolution across iterations
8. Identify the best variant

**Inputs:**
- Multiple selector configurations or commits
- Sample data
- scorer

**Outputs:**
- Benchmark report (CSV or markdown table)
- Score history (line chart or table)
- Variant comparison

**Success Criteria:**
- All variants run successfully
- Results are reproducible (same commit → same score)
- Comparison clearly shows best variant

---

### Component 4: Validation Harness (`validate.py`)

**Purpose:** Validate selector output against all 8 scoring rules before submission.

**Functionality:**
1. Check each line is valid JSON
2. Check each line has exactly `commit` and `workers` keys
3. Check `commit` is a valid commit ID
4. Check no duplicate commits
5. Check all test numbers are valid integers
6. Check all test numbers exist in tests.json
7. Check no duplicate test numbers within a commit
8. Check at most 8 workers per commit after dropping empty
9. Check all commits have a line
10. Check stdout is valid UTF-8
11. Check stdout size <= 2 MB

**Inputs:**
- Selector output (stdout capture)
- tests.json
- Commit patch files (for commit ID validation)

**Outputs:**
- Validation report (PASS/FAIL for each rule)
- Detailed error messages with line numbers

**Success Criteria:**
- All 8 rules pass for every line
- All commits have output lines
- No validation errors

**Critical Note:** This harness replicates the server's validation logic. Passing here means the submission is very likely to be valid on the platform.

---

### Component 5: Profile Harness (`profile.sh`)

**Purpose:** Profile selector CPU and memory usage.

**Functionality:**
1. Run selector with `time -v` or Python `cProfile`
2. Capture CPU time (user + system)
3. Capture peak memory usage
4. Capture execution time breakdown (load maps, parse patches, select tests, schedule workers, generate output)
5. Identify hot paths and bottlenecks

**Inputs:**
- Docker image
- Sample data

**Outputs:**
- CPU profiling report
- Memory usage report
- Timing breakdown by phase

**Success Criteria:**
- CPU time < 10s for sample batch
- Memory usage < 1 GB
- Execution completes within 3 minutes

---

### Component 6: Regression Harness (`regression.sh`)

**Purpose:** Ensure changes improve rather than degrade performance.

**Functionality:**
1. Record current best score and variant
2. Run new selector variant
3. Compare score to current best
4. If score improves: update best, allow submission
5. If score degrades: flag regression, require justification
6. If score is equal: allow submission (tie-breaking advantage)

**Inputs:**
- Current best score and commit
- New selector variant

**Outputs:**
- Regression report (IMPROVE / REGRESS / EQUAL)
- Recommendation (submit / don't submit / investigate)

**Success Criteria:**
- Regressions are caught before submission
- Improvements are clearly identified

---

### Component 7: Submission Harness (`submit.sh`)

**Purpose:** Prepare and trigger submission to competition platform.

**Functionality:**
1. Run full validation harness
2. Run benchmark harness (confirm score)
3. Check compliance checklist
4. Verify repository is public
5. Verify all submitted commits exist in repository
6. Verify repository size < 20 MB
7. Verify Dockerfile exists at root
8. Trigger submission (if platform API available, or manual)
9. Record submission timestamp and commit

**Inputs:**
- GitHub repository URL
- Commit to submit
- Validation report
- Benchmark report

**Outputs:**
- Submission record (timestamp, commit, expected score)
- Compliance confirmation

**Success Criteria:**
- All pre-submission checks pass
- Submission is recorded
- No compliance violations

---

## 3. Harness Execution Flow

### Normal Development Iteration
```
1. Edit selector code
2. Run build.sh (if maps changed) or skip (if only selector changed)
3. Run test.sh → get score
4. If score improves:
   a. Run validate.py
   b. Run profile.sh (if concerned about CPU)
   c. Run regression.sh
   d. Run submit.sh
5. If score degrades:
   a. Run profile.sh to identify issue
   b. Debug and iterate
```

### Pre-Submission Checklist
```
1. Run validate.py → MUST PASS
2. Run benchmark.py → confirm best variant
3. Run regression.sh → confirm improvement
4. Run compliance checklist (manual or scripted)
5. Run submit.sh
```

---

## 4. Harness Automation Level

### Level 1: Manual (Current)
Run each script individually. Suitable for initial development and debugging.

### Level 2: Semi-Automated
A master script (`devloop.sh`) runs build → test → validate → benchmark in sequence, stopping on failure.

### Level 3: Fully Automated
A watcher script monitors file changes and automatically rebuilds/tests when code changes. Includes regression detection and submission recommendations.

**Recommendation:** Start with Level 1, progress to Level 2 once the basic harness is stable. Level 3 is a nice-to-have if time permits.

---

## 5. Harness Success Metrics

| Metric | Target | Measurement |
|---|---|---|
| Build time | < 10 minutes | `time build.sh` |
| Local test time | < 5 minutes | `time test.sh` |
| Validation time | < 10 seconds | `time validate.py` |
| Benchmark time | < 15 minutes (4 variants) | `time benchmark.py` |
| Profile time | < 5 minutes | `time profile.sh` |
| Iteration cycle | < 20 minutes | Build + test + validate |
| Score reproducibility | Identical for same commit | Run test.sh twice |

With a 20-minute iteration cycle and ~35 hours remaining, we can complete ~100 iterations locally. This is the key competitive advantage of a good harness.
