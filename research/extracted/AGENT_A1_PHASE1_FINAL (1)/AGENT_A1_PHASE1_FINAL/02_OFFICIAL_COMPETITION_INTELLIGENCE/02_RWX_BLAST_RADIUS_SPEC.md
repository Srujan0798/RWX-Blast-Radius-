# RWX Blast Radius — Complete Technical Specification

**Evidence Type:** [VERIFIED FACT]
**Primary Source:** https://www.joinbuilders.org/buildathon/tracks/blast-radius (SRC-002, fetched 2026-11-21)
**Secondary Source:** SCORING.md (inside blast-radius-sample.tar.gz, referenced on track page)

---

## A. Problem Definition

**Core Task:** Given a batch of code changes (patches) to sqlglot, select which tests to run for each change and distribute them across up to 8 workers.

**Key Insight:** Most changes break at least one test. Some break nothing at all. The correct answer for a harmless change is to run nothing.

**What constitutes a failing test:**
- pytest reports a failure
- pytest reports an error
- pytest reports a timeout
- the test file cannot be imported
- A test with subtests: one failing subtest fails the entire test

**Important:** "A change that only adds a comment is not promised to be harmless." [VERIFIED FACT]

**Commit Independence:** Each patch stands alone. Commits are independent; no state carries between them.

---

## B. Input and Output Specification

### Directory Structure (inside container)
```
/data/commits/*.patch    # One unified diff per commit
/data/tests.json        # Test catalog with numbers, paths, runtimes
```

### Patch File Format
- Unified diff format
- One file per commit in `/data/commits/`
- Filename pattern: `{commit_id}.patch`

### tests.json Schema
```json
{
  "tests": [
    {"number": 1, "file": "tests/test_parser.py", "runtime": 0.045},
    ...
  ]
}
```
- `number`: unique test identifier (integer)
- `file`: path to test file relative to repo root
- `runtime`: recorded execution time in seconds

### Output Format
Print exactly one JSON line per commit to stdout:
```json
{"commit": "k7q2", "workers": [[12, 845, 901], [3, 77]]}
```

Rules:
- Each inner list is one worker's test numbers
- `"workers": []` means run nothing for that commit
- At most 8 workers per commit
- No duplicate test numbers within a commit
- Only test numbers from tests.json
- Send logs to stderr only
- Any other output on stdout, or more than 2 MB on stdout, rejects the run

### Invalid Output Conditions
- More than 8 workers for a commit
- Duplicate test numbers in a commit
- Test numbers not in tests.json
- Non-JSON output on stdout
- More than 2 MB total stdout output
- Crash, timeout, memory limit overrun
- Failed build

---

## C. Scoring Mechanics

### Exact Scoring Equation

For each commit:
```
commit_cost = busiest_worker_test_seconds + (2 * num_workers) + (300 * missed)
```

For the batch:
```
total_score = sum(commit_cost) + CPU_seconds
```

Where:
- **busiest_worker_test_seconds**: Sum of recorded runtimes for tests assigned to the worker with the highest total runtime
- **num_workers**: Number of workers used for that commit (0–8)
- **missed**: 1 if any failing test was omitted, 0 otherwise
- **CPU_seconds**: Total CPU time consumed by the selector program across the batch

### Key Properties
1. Running nothing costs 0 for a commit (if no tests fail)
2. Each missed commit adds 300 seconds — this is devastating
3. Worker overhead is 2 seconds per worker — minimal
4. CPU time is additive — running sqlglot tests during decision is allowed but charged

### Scoring Repetitions
- Program runs 3 times
- Middle total counts
- Rounded to 0.1s

### Baseline
1614.1 seconds (run all tests across 3 workers)

### Tie-Breaking
- Equal scores: earlier submission ranks first
- Final special rule: scores at most 1 second behind the best count as equal; those entries rank by submission time, earliest first
- Remaining entries grouped the same way from the next best

### Scorer Version
blast-radius-1

### What You Receive After Scoring
- Total simulated seconds
- CPU seconds
- How many commits missed
- **Never** which specific tests failed or which commits missed

---

## D. Runtime and Packaging

### Docker Requirements
- Public GitHub repository
- Dockerfile at repository root
- Any language, any libraries, any AI allowed
- Repository at most 20 MB
- Git submodules and Git LFS files are NOT fetched

### Build Environment
- Network access: YES
- CPU: 4 cores
- RAM: 8 GB
- Time limit: 10 minutes
- Can install sqlglot and run its tests during build to make coverage/import maps
- Every submission built from nothing

### Runtime Environment
- Network access: NO
- CPU: 2 cores
- RAM: 4 GB
- Batch time: 3 minutes (4.5 minutes in final)
- User: nobody
- HOME: /tmp
- Read-only disk
- Empty 64 MB /tmp
- At most 256 processes

### Dependency Restrictions
Build may download ONLY from:
- Public package registries (PyPI, npm, Docker Hub)
- GitHub releases at a fixed tag
- sqlglot at commit eb11aec4be8cb2122afe713a4816662c3f0fb2fa

"Nothing from an address your team controls, because the final rebuilds every image after the cutoff." [VERIFIED FACT]

---

## E. Restrictions and Fairness

### PROHIBITED (Critical)
"No answers worked out ahead of time and looked up by patch: no table from a patch, or from a kind of edit, to the tests it breaks." [VERIFIED FACT]

This means:
- NO patch-to-failing-test lookup tables
- NO memorized answers keyed by patch hash or content
- NO hardcoded mappings from edit type to test set

### PERMITTED
"Maps built from the pinned commit (coverage, imports, fixtures) are allowed." [VERIFIED FACT]

This means:
- Coverage maps (line-to-test mappings) are allowed
- Import maps (module dependency graphs) are allowed
- Fixture maps are allowed
- Build-time test execution to generate these maps is allowed

### Boundary Clarification
**Allowed:** Static analysis of the codebase to build general-purpose maps that work for ANY patch.
**Prohibited:** Pre-computing answers for specific patches or patch patterns.

### Repository Requirements
- Must be public
- Every submitted commit must remain in the repository until results are published
- Top entries are read and may be asked to explain their approach
- Same repository/commit/archive as another team = disqualification (later one)

---

## F. Final Evaluation

### Final Dataset Characteristics
- Unseen commits
- Including kinds of change NOT in practice
- About 1.5x as many commits as the sample set

### Final Execution Duration
- 4.5 minutes (vs 3 minutes in practice)

### Additional Reruns for Leading Entries
- At least top 5 entries rescored
- 5 runs each instead of 3
- One at a time on one idle machine
- Middle total replaces first score

### Final Scoring Differences from Practice
1. More commits (~1.5x)
2. Longer runtime cap (4.5 min vs 3 min)
3. Top entries get more runs (5 vs 3) on dedicated hardware
4. Unseen commit types may break assumptions from sample set

### Commit Correction Policy
"If we find a mislabeled commit before results are published, we correct it for every team." [VERIFIED FACT]

---

## G. Requirement Traceability Table

| Requirement ID | Description | Source | Verification |
|---|---|---|---|
| BR-001 | One JSON line per commit to stdout | SRC-002 | Direct quote |
| BR-002 | At most 8 workers per commit | SRC-002 | Direct quote |
| BR-003 | No duplicate tests in a commit | SRC-002 | Direct quote |
| BR-004 | Only test numbers from tests.json | SRC-002 | Direct quote |
| BR-005 | Logs to stderr only | SRC-002 | Direct quote |
| BR-006 | Max 2 MB stdout | SRC-002 | Direct quote |
| BR-007 | Scoring: busiest + 2*workers + 300*miss + CPU | SRC-002 | Direct quote |
| BR-008 | Middle of 3 runs counts | SRC-002 | Direct quote |
| BR-009 | Baseline: 1614.1s | SRC-002 | Direct quote |
| BR-010 | Repo limit: 20 MB | SRC-002 | Direct quote |
| BR-011 | No submodules/LFS fetched | SRC-002 | Direct quote |
| BR-012 | Build: 4 CPU, 8 GB, 10 min, network ON | SRC-002 | Direct quote |
| BR-013 | Runtime: 2 CPU, 4 GB, no network, 3 min | SRC-002 | Direct quote |
| BR-014 | No patch-to-test lookup tables | SRC-002 | Direct quote |
| BR-015 | Coverage/import/fixture maps allowed | SRC-002 | Direct quote |
| BR-016 | Final: ~1.5x commits, 4.5 min | SRC-002 | Direct quote |
| BR-017 | Top 5 rescored 5x on idle machine | SRC-002 | Direct quote |
| BR-018 | Target commit: eb11aec... | SRC-002 | Direct quote |
| BR-019 | Submit 1/hour | SRC-002 | Direct quote |
| BR-020 | Tie: earlier submission wins | SRC-002 | Direct quote |

---

## H. Competitive Landscape (Live Snapshot)

**Source:** https://www.joinbuilders.org/buildathon/leaderboard (SRC-005, fetched 2026-11-21)
**Teams:** 195
**Status:** Live

| Rank | Team | Score | Gap from Best |
|---|---|---|---|
| 1 | fortnite pirate token | 138.1 s | — |
| 2 | ND | 146.3 s | +8.2 s |
| 3 | 67 | 151.4 s | +13.3 s |
| 4 | Slightly Desaturated Orange | 152.2 s | +14.1 s |
| 5 | SophiaOmri | 153.7 s | +15.6 s |
| Baseline | — | 1614.1 s | — |

**Key Observations:**
- 10.7x improvement from baseline to best
- Top 5 compressed within 15.6 seconds
- Team "67" (also leading Shopping Sessions) is competitive here too
- Score distribution suggests effective approaches exist but are not saturated
