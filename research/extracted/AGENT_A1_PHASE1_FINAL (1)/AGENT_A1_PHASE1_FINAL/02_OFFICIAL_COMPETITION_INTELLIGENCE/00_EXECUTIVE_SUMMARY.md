# RWX Blast Radius — Executive Summary (P02 Deep-Dive)

**Protocol:** P02 — RWX Blast Radius Official Intelligence & Technical Reverse Engineering
**Agent:** NAMAZU_RESEARCH_01
**Status:** COMPLETE
**Date:** 2026-11-21
**Track Selection:** FINAL — RWX Blast Radius only

---

## Mission

Reverse-engineer the complete official specification of the RWX Blast Radius challenge to prepare a first-place-winning test selection system. All other tracks are closed from investigation.

## Key Findings

### 1. Exact Scoring Mathematics (from SCORING.md)
- Arithmetic in **whole milliseconds** — no rounding errors can separate teams
- Test duration: `round(seconds * 1000)` ms
- Worker load: sum of test durations in that worker
- Commit cost (nonempty): `max(worker_load) + (2000 ms × num_workers)`
- Commit cost (empty): 0
- Miss penalty: 300,000 ms per commit with any failing test omitted
- Run total: `sum(commit_costs) + (300,000 × misses) + CPU_time_microseconds`
- Submission score: middle of 3 valid runs, rounded to 0.1s (halves rounded up)
- **All 3 runs must be valid** — one invalid run rejects the entire submission

### 2. Exact Output Validation (8 Rules, Checked in Order)
1. Line is standard JSON (no NaN/Infinity)
2. Object with exactly keys `commit` and `workers`; `commit` is string, `workers` is list
3. `commit` is a valid commit ID from `/data/commits`
4. No earlier line has the same `commit`
5. Every item in `workers` is a list of whole numbers (3.0 counts; true, "3", 3.5 do not)
6. Every number is a test number in `tests.json`
7. No number appears twice in the line (within or across workers)
8. After dropping empty workers, at most 8 workers remain
- Plus: every commit must have a line (`missing_commit`)
- Plus: stdout must be valid UTF-8 (`not_utf8`)

### 3. Critical Compliance Insight
**All 3 runs must be valid.** A single invalid line in any of the 3 runs rejects the entire submission. This means output validation is not just a nice-to-have — it is a hard requirement that can zero out a submission entirely.

### 4. Input Data Structure (Exact)
- `/data/tests.json`: `{"tests": [{"number": 0, "id": "...", "file": "...", "seconds": 0.031}, ...]}`
- Numbers run from 0 with no gaps
- `seconds` has three decimal places
- `skipped` key names tests that cannot fail (no number assigned)
- `/data/commits/<id>.patch`: unified diff, one per commit
- Sample answers (only in starter kit): `{"commits": {"id": {"failing": [N, ...], "kind": "code"}}}`

### 5. Allowed vs Prohibited Intelligence (Clear Boundary)
**PERMITTED:** Coverage maps, import maps, fixture maps built from the pinned commit via general static analysis.
**PROHIBITED:** Any patch-to-failing-test lookup table, any mapping from patch hash/content/edit-type to specific test sets.
**PRINCIPLE:** If it works for ANY patch, it is allowed. If it only works for specific known patches, it is prohibited.

### 6. Build/Runtime Constraints (Exact)
- Build: 4 CPU, 8 GB RAM, 10 min, network ON
- Runtime: 2 CPU, 4 GB RAM, 3 min batch (4.5 min final), network OFF
- User: nobody, HOME=/tmp, read-only disk, empty 64 MB /tmp, max 256 processes
- Repo limit: 20 MB, no submodules/LFS
- Final: unseen commits (~1.5x), top 5 rescored 5x each on idle machine

### 7. Competitive Landscape (Live)
- 195 teams
- Best: 138.1s (fortnite pirate token)
- Top 5 gap: 15.6 seconds
- Baseline: 1614.1s
- Submission rate: 1/hour

### 8. Engineering Implications
- **Worker scheduling matters:** 2s per worker means using fewer workers is better IF test distribution allows
- **Misses are catastrophic:** One miss = 300s = likely elimination from top 5
- **CPU time is additive:** Minimize container process overhead
- **3-run validity requirement:** Output must be 100% correct every time
- **Generalization is key:** Final has unseen commit types; overfitting to sample patterns is dangerous
