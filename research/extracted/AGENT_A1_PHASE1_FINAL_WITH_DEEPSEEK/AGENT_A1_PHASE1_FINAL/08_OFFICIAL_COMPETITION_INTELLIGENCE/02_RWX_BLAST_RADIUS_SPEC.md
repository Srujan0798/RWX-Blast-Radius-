# RWX — Blast Radius: official technical specification

**Official page:** https://www.joinbuilders.org/buildathon/tracks/blast-radius  
**Exact scoring document:** https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1  
**Scorer version:** `blast-radius-1`  
**Snapshot:** 2026-11-21.

## 1. Problem and input

The program receives a batch of independent code changes to `sqlglot`, each a unified diff against pinned commit `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`. Every patch stands alone.

- `/data/commits/<id>.patch`: one unified diff per commit; the filename without `.patch` is the commit ID.
- `/data/tests.json`: object with `tests` array. Each numbered test has `number`, `id` (pytest node ID), `file` (test file path) and `seconds` (recorded runtime, three decimals). Test numbers begin at 0 without gaps, in listed order.
- A second `skipped` key names environment-skipped tests. Skipped tests have no number and cannot fail.
- The sample set ships `answers.json`-style ground truth mapping commit IDs to failing test numbers and a `kind` classification. This is for local sample scoring; no server-practice output is disclosed.

## 2. Required output and validation

Print exactly one UTF-8 JSON line for every commit, with object shape:

```json
{"commit":"k7q2","workers":[[12,845,901],[3,77]]}
```

- Top-level object must contain exactly `commit` and `workers`.
- `commit` must be a known string ID, and each commit may occur once.
- `workers` is a list of lists of whole test numbers. JSON numeric `3.0` is accepted as whole number 3; booleans, strings such as `"3"`, and fractions are invalid.
- Only numbers present in `tests.json` are accepted.
- No test may be duplicated within a worker or across workers for the same commit.
- Empty workers are dropped before counting; no more than 8 non-empty workers may remain.
- Lines may be in any order; tests within workers may be in any order.
- Every input commit must have a line. Missing or repeated commit lines reject the run.
- UTF-8 is required. A BOM at line start is not stripped. Stdout ends in newline optionally; other output on stdout is invalid. Logs go to stderr. Stdout cap: 2 MB.
- `workers: []` means run no tests and has zero test/worker cost.

## 3. Exact scoring

The scoring arithmetic uses whole milliseconds:

1. Each test runtime becomes `round(seconds × 1000)` milliseconds.
2. Each worker load is the sum of the tests assigned to it.
3. For a commit with at least one non-empty worker, commit base cost is the largest worker load plus 2 seconds per active worker. With no active workers, cost is 0.
4. If **any** failing test for a commit is omitted, that commit is a miss and adds 300 seconds once for that commit. The commit's ordinary worker cost still counts.
5. Run simulated cost is the sum of commit costs plus `300 s × misses` (the per-commit cost description and summary formula express the same miss penalty; implement as one penalty per missed commit, not per missed test).
6. Add container CPU time (user + system, all processes) from process start to exit; build time is not charged.
7. Image is run three times; all three must be valid. Score is the middle total, rounded to one decimal second, with halves rounded up.
8. Lower is better. Baseline: 1,614.1 s (run all tests split over three workers).

A test fails if pytest reports failure, error or timeout, or if its file cannot be imported. A subtest-bearing file is one test; one failing subtest makes that test fail. The rules explicitly say a comment-only patch is not guaranteed harmless.

## 4. Runtime and packaging

| Area | Official limit / rule |
|---|---|
| Submission | Public GitHub repository; Dockerfile at repository root; submit repository and commit |
| Repository | ≤20 MB. Git submodules and Git LFS files are not fetched. Clone pinned sqlglot in Dockerfile; commit maps as plain files. |
| Build | Network available; 4 cores; 8 GB RAM; 10 minutes |
| Runtime | No network; 2 cores; 4 GB RAM; 3 minutes for practice batch; 4.5 minutes for final batch (about 1.5× commits) |
| User/filesystem | `nobody`, `HOME=/tmp`, read-only disk, empty 64 MB `/tmp` |
| Processes | At most 256 |
| Stdout | At most 2 MB, exact JSON only |
| Dependencies at build | Public registries (PyPI, npm, Docker Hub), GitHub releases at a fixed tag, and sqlglot at pinned commit `eb11aec`; no downloads from an address controlled by the team |

Build may install sqlglot and run its tests to construct static coverage/import/fixture maps. The official page notes each submission is rebuilt from nothing, so tests during every build can add minutes; a map built once and committed as plain files can make later builds much faster. Container CPU time spent by the submitted program at runtime is scored.

## 5. Fairness and prohibited lookup

Prohibited: answers worked out in advance and looked up by patch. The page explicitly prohibits tables mapping a patch, or a kind of edit, to the tests it breaks.

Permitted: maps built from the pinned base commit, including coverage, imports and fixtures. Running sqlglot tests during the build is expressly allowed to construct such maps. The final uses unseen commits, including kinds of changes not in practice.

The exact compliance boundary is: static characterization of the pinned baseline repository is allowed; precomputed patch-to-failing-tests or edit-kind-to-failing-tests answer lookup is prohibited. Do not cache ground-truth sample answers as a generalized solution.

Additional fairness rules:
- one team per person; use your own team's repository;
- no code sharing between teams;
- top entries are compared and teams may be asked to explain their work;
- same repository, commit or archive as another team disqualifies the later one;
- keep public repository and every submitted commit available until results publish;
- final image rebuild must not depend on team-controlled download endpoints.

## 6. Practice and final evaluation

- Practice: 30 sample commits are used in the downloadable local kit; run `make sample` for local validation. Server practice score feedback gives simulated seconds, CPU seconds and number of missed commits, but not the emitted output or which commits were missed.
- Practice submissions: initially one per hour; organizers may raise it if queue is short.
- Final: selected commit (or best if no choice) is run on unseen commits, including new kinds of change. The final has about 1.5× as many commits and a 4.5-minute runtime limit.
- At least top 5 entries are rescored on the same unseen commits, five runs each instead of three, one at a time on an idle machine; middle total replaces first final score.
- Baseline and scorer version: 1,614.1 s; `blast-radius-1`.
- Tie policy: normal equal scores rank earliest submission first. In final, entries within 1 second of best are grouped as a tie and ranked by submission time; following groups are formed similarly.

## 7. Traceability-critical constraints

| Requirement | Consequence if wrong | Official source |
|---|---|---|
| Every commit has one output line | Reject | `SCORING.md` “Reading your output” |
| Only known test numbers; no duplicates; ≤8 active workers | Reject | `SCORING.md` “Reading your output” |
| A single omitted failing test makes the commit miss | +300 s | `SCORING.md` “Misses” |
| CPU time is included | Slower algorithm penalized | `SCORING.md` “A run’s total” |
| Base-commit maps allowed; patch lookup forbidden | Fairness/disqualification risk | Track page “Rules” |
| No network during runtime | Runtime failure if dependency fetched then | Track page “Limits” |
| Unseen final patches | Generalization failure | Track page “The final” |
| Top-5 rescore changes final result | Early practice rank is not the full final | Track page “The final” |

## 8. Not inspected / limitations

`blast-radius-sample.tar.gz` is linked and described as containing a working selector, 30 sample commits, answers and local scorer. The web retrieval layer rejected the archive as an unsupported gzip content type; a direct container download attempt also failed. Thus the package README, actual sample file structure, local scorer implementation and source code were **not inspected** in P02. The text `SCORING.md` and track-page specification were inspected completely.
