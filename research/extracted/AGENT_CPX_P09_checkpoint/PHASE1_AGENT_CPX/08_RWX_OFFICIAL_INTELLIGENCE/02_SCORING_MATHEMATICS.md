# 02 — Scoring Mathematics (RWX Blast Radius, scorer version `blast-radius-1`)

Source of truth: SCORING.md (S-003, sha256 `26a9941ca2980d8d…`, unchanged between 09:37 and 10:00 UTC on 2026-11-21) and the track page (S-002, fetched uncached at about 10:02 UTC).
All rules below are **VERIFIED FACT** unless a line says otherwise. Every rule is also coded in `tools/ref_scorer.py`, an independent reimplementation written from the text alone (it does not import the kit's `score.py`). The tests in `tools/test_ref_scorer.py` pass; that result is **EXPERIMENTALLY VALIDATED** against the text, not against the server.

## 1. Variables

| Symbol | Meaning | Unit | Source wording |
| --- | --- | --- | --- |
| \(C\) | set of commits in `/data/commits` for this batch | — | "every commit in /data/commits has a line" |
| \(T\) | test numbers in `tests.json` (0…N−1, no gaps) | — | "Numbers run from 0 with no gaps" |
| \(s_t\) | recorded seconds of test t (3 decimals) | s | "`seconds` has three decimals" |
| \(d_t\) | duration of test t: \(d_t = \mathrm{round}(1000\,s_t)\) | ms (integer) | "A test's duration is round(seconds * 1000) milliseconds" |
| \(W_c\) | non-empty workers for commit c, after empty lists are dropped; \(|W_c| \le 8\) | — | "Empty workers are dropped before anything is counted" |
| \(L_w\) | load of worker w: \(\sum_{t\in w} d_t\) | ms | "A worker's load is the sum of its tests' durations" |
| \(F_c\) | hidden set of failing tests for commit c | — | `failing` in answers (sample only) |
| \(S_c\) | selected tests \(\bigcup_{w\in W_c} w\) | — | — |
| \(m_c\) | miss indicator: 1 if \(F_c \not\subseteq S_c\) | {0,1} | "at least one of its failing tests is in none of its workers" |
| \(K\) | worker cost = 2000 ms | ms | "The worker cost is 2 seconds" |
| \(P\) | miss penalty = 300 000 ms | ms | "Each miss adds 300 seconds" |
| \(U_r\) | CPU time of run r: user+system of every process in the container, start to exit | µs | "CPU time is what every process in your container used…" |

## 2. Formulas

Per commit:
\[
\mathrm{cost}_c = \begin{cases} 0 & W_c = \varnothing \\ \max_{w\in W_c} L_w + K\,|W_c| & \text{otherwise} \end{cases}
\]

Per run (integers throughout; simulated in ms, total in µs):
\[
\mathrm{simulated}_r = \sum_{c\in C} \mathrm{cost}_c + P \sum_{c\in C} m_c,\qquad
\mathrm{total}_r = 1000\cdot\mathrm{simulated}_r + U_r
\]

Per submission (3 runs; all must be valid):
\[
\mathrm{score} = \frac{\left\lfloor \left(\mathrm{median}(\mathrm{total}_1,\mathrm{total}_2,\mathrm{total}_3) + 50\,000\right) / 100\,000 \right\rfloor}{10}\ \text{seconds}
\]

Lower is better. On the practice board, equal scores go to the earlier submission.

**INFERENCE (exact, from the formula):** the selection is identical in all three runs if the program is deterministic, so the simulated part is the same each run. The median then acts on CPU time alone: \(\mathrm{score} \approx \mathrm{simulated} + \mathrm{median}(U)\). A nondeterministic selector (random seeds, time-dependent budgets, thread races) would also give the median a different simulated value per run. Determinism is therefore a scoring property, not just a style choice.

## 3. Boundary conditions (each one is a test case in `tools/test_ref_scorer.py`)

| # | Case | Result | Rule |
| --- | --- | --- | --- |
| B1 | `"workers": []` | cost 0, and a miss if \(F_c\neq\varnothing\) | "With no workers the cost is 0" |
| B2 | `[[1,2],[]]` | one worker | empty workers dropped |
| B3 | a worker that holds only 0-ms tests | still costs 2 s | cost is per worker, not per load |
| B4 | 0-ms tests added to an existing worker | +0 ms | load unchanged (94 of the 1620 sample tests have `seconds = 0.000`) |
| B5 | tests added to a non-busiest worker, keeping it ≤ the max load | +0 ms | only the max load is charged |
| B6 | 9 non-empty workers, or 10 lists of which 2 are empty | 9 → `too_many_workers`; 10 with 2 empty → valid (8) | rule 8 counts after dropping empties |
| B7 | miss | +300 s **and** the commit's own cost | "The commit's own cost still counts" |
| B8 | commit that breaks nothing, any selection | cost only; no miss possible | — |
| B9 | median total of exactly x.x5 s | rounds up | "halves rounded up" |
| B10 | one invalid run out of 3 | the whole submission is rejected; the best score stays | "All 3 must be valid"; track page: "never changes your best score" |
| B11 | tests in `skipped` | not selectable (no number) and never failing | SCORING.md Inputs |

## 4. Valid and invalid examples (accepted or rejected by `ref_scorer.parse_stdout`)

Valid:
```
{"commit":"a","workers":[]}
{"commit":"b","workers":[[1,2],[]]}
```
Also valid: lines in any order, no final newline, `3.0` used as a number, tests in any order inside a worker.

Invalid (code returned):
- UTF-8 BOM before line 1 → `not_json`
- `[[NaN]]` → `not_json`
- an empty line between answers → `not_json` (an empty piece is a line unless it is the single piece after a final `\n`)
- an extra key → `wrong_shape`
- `[[true]]`, `[["3"]]`, `[[3.5]]` → `wrong_shape`
- unknown id → `unknown_commit`
- same commit twice → `repeated_commit`
- test number not in `tests.json` → `unknown_test`
- same number in two workers → `repeated_test`
- 9 non-empty workers → `too_many_workers`
- a commit with no line → `missing_commit`
- bytes that are not UTF-8 → `not_utf8`

**UNRESOLVED (U-03):** whether a JSON duplicate key (`{"commit":"a","commit":"b",…}`) counts as "exactly two keys". Python's `json` keeps the last value. Never emit one.

## 5. Score-sensitive economics (INFERENCE from the formula; figures computed by `tools/sensitivity.py` on the sample `tests.json`, output in `tools/sensitivity_output.txt`)

| Quantity | Value | Meaning |
| --- | --- | --- |
| Miss vs worker | 300 s / 2 s = 150 | adding a worker pays off if it lowers miss probability by more than **0.667 %** |
| Miss vs busiest load | 300 s per miss | raising the max load by Δ s pays off if it lowers miss probability by more than **Δ/300**, i.e. 0.333 % per second |
| Run everything, best of LPT over 1–8 workers | **36.817 s / commit**, 4 workers | floor set by `test_parser.py::TestParser::test_max_nodes` (28.817 s) plus 4 × 2 s |
| Starter (all tests, 3 workers) | 40.349 s / commit | matches the 1614.1 s baseline on 40 practice commits (40 × 40.349 = 1613.96 s plus CPU) |
| Heaviest tests | 28.817 (`test_max_nodes`), 21.454 (`test_execute_tpcds`), 6.686 (`test_generator_memory`), 3.863, 3.537 s | any selection holding one of these pays at least that much |
| Free tests | 94 tests at 0 ms; 1062 at ≤ 5 ms | near-free insurance once a worker exists |
| One unnecessary worker on 60 final commits | 120 s | as large as the gap between rank 1 and rank 10 on the practice board |
| One miss | 300 s | more than double the current best practice total (131.5 s, S-002 at ~10:02 UTC) |

### Score-sensitive decisions this creates
1. **Empty selection (cost 0)** is only safe when you are confident that \(F_c=\varnothing\). One wrong empty answer costs 300 s. In the sample, 12 of 30 commits break nothing (VERIFIED FACT from `answers.json`, carried from IR-010). Whether that share holds in practice or final is UNRESOLVED.
2. **Free insurance:** once at least one worker exists, add every 0-ms test, and fill the non-busiest workers up to the max load with the most likely extra tests. This costs nothing (B4, B5). It is a direct consequence of the formula, so an optimal packer must be a "fill to the max load" packer, not a minimal-set packer.
3. **The number of workers is an optimisation variable,** not "always 8". Each worker costs 2 s, so the best count is the smallest one that brings the max load down by more than 2 s per extra worker. For tiny selections (sum < 2 s) one worker is best. Eight is never automatically optimal (the protocol's "do not assume eight" point, confirmed by the formula).
4. **Heavy tests dominate.** Including `test_max_nodes` adds ≥ 28.8 s to that commit. Selecting it needs strong evidence, and false positives on it are the most expensive error short of a miss.
5. **CPU is charged per batch,** 2 cores, for all processes. Python start plus `import sqlglot` costs real CPU. The analysis must stay cheap (sub-second total if no tests are run). Running actual tests at decision time is allowed but charged twice in effect: once as CPU, and it does not reduce the simulated cost.
6. **Ties:** final scores within 1 s of the best count as tied, and earlier submission wins (§08). Submitting a strong commit early is worth up to 1 s of score.

## 6. What the score reveals (VERIFIED FACT, S-002)
For each run you are told simulated seconds, CPU seconds and the miss count — never which commits missed. Therefore the miss count on practice can be observed exactly per submission (simulated − Σcost is not observable because Σcost is not shown separately, but misses are). **INFERENCE:** each practice submission yields at most (simulated, CPU, misses) as feedback; that is the only practice signal.
