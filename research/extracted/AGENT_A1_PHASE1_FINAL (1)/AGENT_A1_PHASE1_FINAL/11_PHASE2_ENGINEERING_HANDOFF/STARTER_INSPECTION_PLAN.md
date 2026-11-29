# Starter Inspection Plan

**Protocol:** P11
**Date:** 2026-11-21
**Agent:** A1
**Phase:** Phase 2 Handoff

---

## 1. Purpose

When the official starter archive becomes available in Phase 2, the local engineering environment must systematically inspect every file to understand the exact input format, output requirements, scoring mechanism, and evaluation process. This plan defines the inspection procedure.

---

## 2. Files to Inspect

### 2.1 README Files
**Files:** `README.md`, any `.md` files in root
**What to verify:**
- Competition name and track (confirm: RWX Blast Radius)
- Input format description
- Output format description
- Scoring explanation
- Constraints and limits
- Submission procedure
- Docker requirements

**Checklist:**
- [ ] README confirms Blast Radius track
- [ ] Input format matches our understanding (patches/ directory + tests.json)
- [ ] Output format matches our understanding (results.jsonl)
- [ ] Scoring formula matches: max(worker_load) + 2000*w + 300000000*missed
- [ ] Runtime limits confirmed (3 min practice, 4.5 min final)
- [ ] Build time limit confirmed (10 minutes)
- [ ] Resource limits confirmed (2 CPU, 4 GB RAM, 64 MB /tmp, 20 MB repo)

### 2.2 SCORING.md
**File:** `SCORING.md` (if separate from README)
**What to verify:**
- Exact scoring formula
- Worker penalty per worker
- Miss penalty
- How worker_load is computed
- How num_workers is determined
- How missed is determined
- Example calculation

**Checklist:**
- [ ] Scoring formula is exactly as documented in P06/P07
- [ ] Worker penalty is 2000ms per non-empty worker
- [ ] Miss penalty is 300,000,000ms per commit with any missed failing test
- [ ] Total score is sum over all 30 commits
- [ ] Example calculation is provided and matches our understanding

### 2.3 Docker Configuration
**Files:** `Dockerfile`, `.dockerignore`, `docker-compose.yml` (if any)
**What to verify:**
- Base image
- Build steps
- Runtime user
- Entry point
- Resource constraints

**Checklist:**
- [ ] Dockerfile exists and is readable
- [ ] Base image is specified
- [ ] Build steps are documented
- [ ] Entry point is defined
- [ ] No network-dependent build steps

### 2.4 Starter Code
**Files:** `baseline_selector.py` or similar, `scorer.py`, any example code
**What to verify:**
- How the baseline selector works
- How the scorer validates output
- What the expected output format looks like
- How tests.json is structured

**Checklist:**
- [ ] Baseline selector exists and is runnable
- [ ] Scorer exists and is runnable
- [ ] Output format is exactly as expected
- [ ] tests.json structure is understood
- [ ] Baseline score can be reproduced

### 2.5 Test Metadata (tests.json)
**File:** `tests.json`
**What to verify:**
- Number of tests
- Test IDs
- Test names
- Test durations
- Test file paths
- Test class/function names

**Checklist:**
- [ ] tests.json is valid JSON
- [ ] Number of tests is known
- [ ] Test IDs are sequential integers
- [ ] Durations are in milliseconds
- [ ] Duration distribution is analyzed (min, max, mean, median)
- [ ] Test names follow a pattern (e.g., `test_parser.py::TestParser::test_parse`)

### 2.6 Sample Patches
**Directory:** `patches/` or similar
**What to verify:**
- Number of sample commits
- Patch file format (unified diff)
- File naming convention
- Content of patches (how many files changed, what types of changes)

**Checklist:**
- [ ] Number of sample commits is known (expected: 30)
- [ ] Patch files are valid unified diffs
- [ ] File naming follows a pattern (e.g., `0001.diff`, `0002.diff`)
- [ ] Each patch is parseable
- [ ] Change types are catalogued (function change, import change, new file, etc.)

### 2.7 Sample Answers (if provided)
**Files:** Any ground truth files for sample commits
**What to verify:**
- Format of ground truth
- Which tests fail for each commit
- How answers are structured

**Checklist:**
- [ ] Ground truth exists for sample commits
- [ ] Format is understood
- [ ] Can be used to validate our selector

### 2.8 Dependency Files
**Files:** `requirements.txt`, `pyproject.toml`, `setup.py`, etc.
**What to verify:**
- Build-time dependencies
- Runtime dependencies
- Python version requirement

**Checklist:**
- [ ] requirements.txt exists (may be empty)
- [ ] No unexpected runtime dependencies
- [ ] Python version is specified

---

## 3. Inspection Procedure

### Step 1: File Inventory (5 minutes)
```bash
ls -la                    # List all files in starter archive
find . -type f | sort     # Complete file list
wc -l *.py *.md           # Line counts
```

### Step 2: README and Documentation (10 minutes)
Read README.md and all .md files. Take notes on any discrepancies with our Phase 1 understanding.

### Step 3: tests.json Analysis (10 minutes)
```python
import json
with open('tests.json') as f:
    tests = json.load(f)
print(f"Total tests: {len(tests)}")
print(f"Test IDs: {min(tests.keys())} to {max(tests.keys())}")
durations = [t['duration'] for t in tests.values()]
print(f"Duration range: {min(durations)} - {max(durations)} ms")
print(f"Mean duration: {sum(durations)/len(durations):.1f} ms")
print(f"Median duration: {sorted(durations)[len(durations)//2]} ms")
```

### Step 4: Patch Analysis (15 minutes)
```bash
ls patches/ | wc -l       # Count patches
head -20 patches/0001.diff  # Inspect first patch format
```

Analyze each patch for:
- Number of files changed
- Number of lines changed
- Types of changes (function, import, decorator, etc.)
- Whether patches contain binary diffs, renames, or new files

### Step 5: Baseline Reproduction (15 minutes)
```bash
python baseline_selector.py > baseline_results.jsonl
python scorer.py baseline_results.jsonl tests.json patches/
```

Record:
- Baseline score
- Per-commit breakdown
- Worker assignments
- Selected test counts

### Step 6: Scorer Validation (10 minutes)
Understand how the scorer works:
- How it validates output format
- How it computes worker loads
- How it detects missed tests
- How it computes the total score

---

## 4. Discrepancy Handling

If any inspected file contradicts our Phase 1 understanding:

1. **Document the discrepancy** in the Phase 2 execution log
2. **Assess impact:** Does it affect architecture, implementation, or experiments?
3. **Update relevant dossier files** if the discrepancy is significant
4. **Notify all agents** of the change

Common discrepancies to watch for:
- Scoring formula differences
- Output format changes
- Additional validation rules
- Different patch file naming
- Different tests.json structure
- Additional files not anticipated

---

## 5. Inspection Deliverables

After completing the inspection, the following must be documented:

1. **File inventory:** Complete list of all files in the starter archive
2. **Format verification:** Confirmation that our understanding matches reality
3. **Discrepancy report:** Any differences between Phase 1 assumptions and actual files
4. **tests.json analysis:** Duration distribution, test count, structure
5. **Patch analysis:** Change type distribution across 30 sample commits
6. **Baseline confirmation:** Reproduced score and per-commit breakdown
7. **Scorer understanding:** How the official scorer works

---

## 6. Inspection Acceptance Criteria

- [ ] All files in starter archive are inventoried
- [ ] README and scoring documentation are fully understood
- [ ] tests.json structure and content are analyzed
- [ ] All 30 sample patches are inspected
- [ ] Baseline score is reproduced
- [ ] Scorer behavior is understood
- [ ] Any discrepancies with Phase 1 assumptions are documented
- [ ] No blockers for implementation remain
