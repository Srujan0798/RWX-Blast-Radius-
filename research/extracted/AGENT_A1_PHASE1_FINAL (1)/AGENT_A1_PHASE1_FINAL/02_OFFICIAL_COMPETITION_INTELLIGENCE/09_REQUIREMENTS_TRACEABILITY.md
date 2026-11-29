# RWX Blast Radius — Requirements Traceability

**Evidence Type:** [VERIFIED FACT]
**Source:** https://www.joinbuilders.org/buildathon/tracks/blast-radius (SRC-002) and https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1 (SRC-002-SCORING)
**Date:** 2026-11-21

---

## Requirement Traceability Matrix

| Req ID | Requirement | Source | Section | Quote | Status |
|---|---|---|---|---|---|
| RWX-R-001 | Target repo is sqlglot at pinned commit | SRC-002 | What to hand in | "sqlglot at commit eb11aec4be8cb2122afe713a4816662c3f0fb2fa" | VERIFIED |
| RWX-R-002 | Input patches are unified diffs in /data/commits | SRC-002-SCORING | Inputs | "/data/commits/<id>.patch is one unified diff" | VERIFIED |
| RWX-R-003 | tests.json has numbered tests with file and seconds | SRC-002-SCORING | Inputs | "{"number": 12, "id": "...", "file": "...", "seconds": 0.031}" | VERIFIED |
| RWX-R-004 | Numbers run from 0 with no gaps | SRC-002-SCORING | Inputs | "Numbers run from 0 with no gaps" | VERIFIED |
| RWX-R-005 | Skipped tests have no number and cannot fail | SRC-002-SCORING | Inputs | "skipped names tests that our environment skips. They cannot fail and have no number" | VERIFIED |
| RWX-R-006 | Output is one JSON line per commit to stdout | SRC-002 | What to hand in | "Print one JSON line per commit to stdout" | VERIFIED |
| RWX-R-007 | Output object has exactly commit and workers keys | SRC-002-SCORING | Reading your output | "exactly two keys, commit and workers" | VERIFIED |
| RWX-R-008 | commit is a string matching a commit ID | SRC-002-SCORING | Reading your output | "commit is a string" and "commit is the id of a commit" | VERIFIED |
| RWX-R-009 | workers is a list of lists of test numbers | SRC-002-SCORING | Reading your output | "workers is a list" and "Every item of workers is a list" | VERIFIED |
| RWX-R-010 | Empty workers [] means run nothing | SRC-002 | What to hand in | "workers: [] runs nothing" | VERIFIED |
| RWX-R-011 | Empty inner workers are dropped | SRC-002-SCORING | Reading your output | "Empty workers are dropped before anything is counted" | VERIFIED |
| RWX-R-012 | At most 8 nonempty workers per commit | SRC-002-SCORING | Reading your output | "at most 8 workers remain" | VERIFIED |
| RWX-R-013 | No duplicate test numbers within a commit line | SRC-002-SCORING | Reading your output | "No number appears twice in the line" | VERIFIED |
| RWX-R-014 | All test numbers must exist in tests.json | SRC-002-SCORING | Reading your output | "Every number is a test number in tests.json" | VERIFIED |
| RWX-R-015 | Lines may come in any order | SRC-002-SCORING | Reading your output | "Lines may come in any order" | VERIFIED |
| RWX-R-016 | Every commit must have a line | SRC-002-SCORING | Reading your output | "every commit in /data/commits has a line" | VERIFIED |
| RWX-R-017 | Stdout must be valid UTF-8 | SRC-002-SCORING | Reading your output | "Stdout that is not UTF-8 is not_utf8" | VERIFIED |
| RWX-R-018 | Logs go to stderr | SRC-002 | What to hand in | "Send logs to stderr" | VERIFIED |
| RWX-R-019 | Max 2 MB stdout | SRC-002 | What to hand in | "more than 2 MB on stdout rejects the run" | VERIFIED |
| RWX-R-020 | Test duration is round(seconds * 1000) ms | SRC-002-SCORING | Cost of one commit | "A test's duration is round(seconds * 1000) milliseconds" | VERIFIED |
| RWX-R-021 | Worker load is sum of test durations | SRC-002-SCORING | Cost of one commit | "A worker's load is the sum of its tests' durations" | VERIFIED |
| RWX-R-022 | Commit cost with workers = max load + 2s per worker | SRC-002-SCORING | Cost of one commit | "the cost is the largest load, plus the worker cost for every worker" | VERIFIED |
| RWX-R-023 | Worker cost is 2 seconds | SRC-002-SCORING | Cost of one commit | "The worker cost is 2 seconds" | VERIFIED |
| RWX-R-024 | Empty selection costs 0 | SRC-002-SCORING | Cost of one commit | "With no workers the cost is 0" | VERIFIED |
| RWX-R-025 | Miss penalty is 300 seconds per commit | SRC-002-SCORING | Misses | "Each miss adds 300 seconds" | VERIFIED |
| RWX-R-026 | Miss = at least one failing test not in any worker | SRC-002-SCORING | Misses | "A commit is a miss when at least one of its failing tests is in none of its workers" | VERIFIED |
| RWX-R-027 | CPU time is all processes user+system in microseconds | SRC-002-SCORING | A run's total | "CPU time is what every process in your container used, user and system together, from start to exit, in microseconds" | VERIFIED |
| RWX-R-028 | Total = simulated + CPU time | SRC-002-SCORING | A run's total | "total = simulated + CPU time" | VERIFIED |
| RWX-R-029 | All 3 runs must be valid | SRC-002-SCORING | A submission's score | "All 3 must be valid" | VERIFIED |
| RWX-R-030 | Score is middle of 3 totals rounded to 0.1s | SRC-002-SCORING | A submission's score | "The score is the middle of the 3 totals, rounded to a tenth of a second with halves rounded up" | VERIFIED |
| RWX-R-031 | Baseline is 1614.1 seconds | SRC-002 | Scoring | "Baseline to beat: 1614.1 s" | VERIFIED |
| RWX-R-032 | Repo limit 20 MB | SRC-002 | Limits | "Your repository may hold at most 20 MB" | VERIFIED |
| RWX-R-033 | No submodules or LFS fetched | SRC-002 | Limits | "Git submodules and Git LFS files are not fetched" | VERIFIED |
| RWX-R-034 | Build: 4 CPU, 8 GB, 10 min, network ON | SRC-002 | Limits | "Builds have network access, 4 cores, 8 GB of memory, and 10 minutes" | VERIFIED |
| RWX-R-035 | Runtime: 2 CPU, 4 GB, no network, 3 min | SRC-002 | Limits | "Runs have no network access, 2 cores, 4 GB of memory, and 3 minutes" | VERIFIED |
| RWX-R-036 | Final runtime: 4.5 minutes | SRC-002 | Limits | "4.5 minutes in the final" | VERIFIED |
| RWX-R-037 | User nobody, HOME=/tmp, read-only disk | SRC-002 | Limits | "Your program runs as user nobody with HOME=/tmp, a read-only disk" | VERIFIED |
| RWX-R-038 | Empty 64 MB /tmp | SRC-002 | Limits | "an empty 64 MB /tmp" | VERIFIED |
| RWX-R-039 | Max 256 processes | SRC-002 | Limits | "at most 256 processes" | VERIFIED |
| RWX-R-040 | No patch-to-test lookup tables | SRC-002 | Rules | "No answers worked out ahead of time and looked up by patch" | VERIFIED |
| RWX-R-041 | Coverage/import/fixture maps allowed | SRC-002 | Rules | "Maps built from the pinned commit (coverage, imports, fixtures) are allowed" | VERIFIED |
| RWX-R-042 | Build downloads only from public registries | SRC-002 | Rules | "Your build may download only from public package registries (PyPI, npm, Docker Hub), GitHub releases at a fixed tag, and sqlglot at commit eb11aec" | VERIFIED |
| RWX-R-043 | No team-controlled addresses | SRC-002 | Rules | "Nothing from an address your team controls" | VERIFIED |
| RWX-R-044 | Submit 1/hour | SRC-002 | Rules | "Your team may submit once an hour to start" | VERIFIED |
| RWX-R-045 | Public repo until results published | SRC-002 | Rules | "Keep your repository public... until results are published" | VERIFIED |
| RWX-R-046 | Final has ~1.5x commits | SRC-002 | The final | "about 1.5x as many commits" | VERIFIED |
| RWX-R-047 | Top 5 rescored 5x on idle machine | SRC-002 | The final | "top 5 entries are then scored again... 5 runs each... one at a time on one idle machine" | VERIFIED |
| RWX-R-048 | Final tie: within 1s counts as equal | SRC-002 | Scoring | "a score at most 1 second behind the best counts as equal to it" | VERIFIED |
| RWX-R-049 | Comment-only changes not promised harmless | SRC-002 | What fails means | "A change that only adds a comment is not promised to be harmless" | VERIFIED |
| RWX-R-050 | Subtest fails count as test fails | SRC-002 | What fails means | "A test with subtests is one test, and one failing subtest fails it" | VERIFIED |
