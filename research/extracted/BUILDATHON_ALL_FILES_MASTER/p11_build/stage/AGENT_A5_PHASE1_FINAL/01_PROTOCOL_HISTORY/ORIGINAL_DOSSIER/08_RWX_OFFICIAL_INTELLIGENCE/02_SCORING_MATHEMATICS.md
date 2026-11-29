# 02 — SCORING MATHEMATICS (INDEPENDENTLY REPRODUCED)

P02 v2.0 FILE 02 | AGENT A1 | 2026-11-21
Reproduction script archived here: scoring_math_reproduction.py — 13/13 checks PASS
(run 2026-11-21; output recorded in EXECUTION_HISTORY).

## The complete mathematical formula

Definitions:
- T = set of numbered tests from tests.json; number n in {0..N-1}, no gaps, listed order.
- d(n) = round(seconds(n) * 1000) milliseconds (integer arithmetic everywhere; no
  rounding error can separate two teams [S005 L23]).
- For a commit c: W(c) = output worker assignment = list of lists of test NUMBERS.
- W'(c) = non-empty workers of W(c) (empty workers dropped BEFORE any counting [S005 L21]).
- load(w) = sum over t in w of d(t).
- F(c) = set of tests that FAIL on commit c (unknown to us at run time; defined below).
- selected(c) = union of test numbers in W'(c).
- miss(c) = 1 if F(c) is not a subset of selected(c) else 0. (Per-commit, not per-test.)

Equations:
1. commit_cost(c) = 0                                        if W'(c) is empty
                   = max_{w in W'(c)} load(w) + 2000 ms * |W'(c)|   otherwise
2. miss_penalty(c) = 300,000 ms * miss(c)
3. simulated = sum_c commit_cost(c) + miss_penalty(c)        [S005 L31]
4. total     = simulated + CPU_us                            [S005 L32-L33]
   CPU_us = user+system CPU of EVERY process in the container, start to exit,
   in microseconds; the BUILD is not charged.
5. submission_score = floor((middle_of_3(totals_us) + 50000) / 100000) / 10   [S005 L35]
   (all 3 runs must be VALID; halves rounded up; unit = seconds, 0.1 precision)
6. Ranking: lower is better; equal scores rank the EARLIER submission first [S005 L36];
   in the FINAL, totals within 1 s of the best count as tied and rank earliest-first.

## Boundary conditions (each verified by the reproduction script — ALL PASS)

| Boundary | Documented behavior | Script check |
| --- | --- | --- |
| No workers ("workers": []) | commit cost 0; and it is the right answer for no-op changes | PASS |
| Empty worker inside list | dropped pre-count: [[1,2],[]] counts as ONE worker | PASS |
| 9+ non-empty workers | too_many_workers rejection (rule 8, after empty drop) | documented rule |
| Worker overhead | 2,000 ms per non-empty worker regardless of load (a 0-load... i.e., even small selections pay it) | PASS |
| Busiest-worker term | only max load counts; other workers' loads are free beyond the 2 s fee | PASS |
| Miss granularity | ONE 300 s per offending commit even if 10 failing tests were omitted | PASS |
| Failing test selected | no miss regardless of test duration | PASS |
| Duration rounding | round(seconds*1000) to whole ms | PASS |
| Score rounding | halves UP at 0.1 s: floor((us+50000)/100000)/10 | PASS (123456789 us -> 123.5) |
| Middle-of-3 | median of the three totals; all three must be valid | PASS |
| CPU charging | added once per run total, after simulated; build excluded | PASS |
| Output validity gates | not_json / wrong_shape / unknown_commit / repeated_commit / wrong_shape(numeric) / unknown_test / repeated_test / too_many_workers / missing_commit / not_utf8 | documented rules |

## Valid and invalid examples

VALID: {"commit": "k7q2", "workers": [[12, 845, 901], [3, 77]]} — official example [S002 L18].
VALID: {"commit": "a1", "workers": []} — runs nothing; cost 0.
INVALID (rule violated): {"commit": "k7q2", "workers": [[12],[12]]} — repeated_test.
INVALID: {"commit": "k7q2", "workers": [[12],[3],[4],[5],[6],[7],[8],[9],[10]]} — 9 non-empty workers -> too_many_workers.
INVALID: {"commit": "k7q2"} — wrong_shape (exactly two keys required).
INVALID: 3.5 or "3" or true as a test number — wrong_shape (3.0 IS accepted as 3).
INVALID: any stdout content besides JSON lines; stdout > 2 MB; non-UTF-8 stdout; a line beginning with a BOM; NaN/Infinity literals.

## Consequences of execution choices (arithmetic, computed)

1. Miss economics: +300 s is ~2x the ENTIRE visible frontier total (149.7 s). A strategy
   saving 30 s of test time but adding one miss nets +270 s. Miss avoidance dominates.
2. No-op commits: "workers": [] costs 0; the sample set has 12/30 such commits. vs the
   starter (which runs everything on them at ~40.3 s each), correct no-op detection on
   12 commits saves ~484 simulated s — bigger than the whole frontier gap to 149.7 s.
3. Worker count: cost = max_load + 2s x w. For a selection with total load L split
   evenly, cost = L/w + 2w. Optimal w = sqrt(L/2000) ms-scale: e.g., L = 8 s -> w* = 2
   (cost 8/2+4 = 8 s vs 1 worker: 10 s vs 8 workers: 17 s). Eight workers are NOT always
   optimal; w must follow L. For L = 32 s: w* = 4 (12 s) vs w = 8 (16 s).
4. Over-splitting tiny selections is score-negative: 0.5 s of tests on 1 worker = 2.5 s;
   the same on 3 workers = 6.2 s.
5. CPU thrift: charged per microsecond of ALL processes (user+system). A selector that
   spawns 8 worker processes of its own or runs heavyweight analysis pays directly.
   Build-time precomputation is FREE — the structural place to spend compute.
6. Variance discipline: middle-of-3 with all-3-must-be-valid means one flaky run that
   TIMES OUT or crashes invalidates the submission; deterministic, well-under-3-minute
   behavior is required (final batch: 4.5 min).

## Potential score-sensitive engineering decisions (flagged for P07/P08; not designs)

- Where to draw the selection/protection line per commit (risk model vs map reachability).
- Runtime CPU budget as a SCORE line-item (e.g., spending 5 CPU-seconds to save 20 test-
  seconds is net -15 s; spending 5 to save 3 is net +2 s worse).
- Worker count as a computed function of predicted load, not a constant.
- Whether to run live verification (e.g., import checks) given its CPU cost vs miss risk.
- Middle-of-3 variance: keep run-to-run behavior deterministic (no wall-clock-dependent
  logic), because the median does not protect against an invalid run.

## Reproduction statement (acceptance gate item 3)

The formula above was re-derived from SCORING.md text and implemented from scratch
(scripts/verify_scoring_math_A1.py, copied here as scoring_math_reproduction.py). All 13
boundary checks PASS. The script also re-derives the shipped starter's baseline from the
archived official tests.json + answers.json: 1210.5 s simulated vs board 1614.1 s —
difference 403.6 s logged as C-01 (server CPU + middle-of-3 + possible kit drift).
