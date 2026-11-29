# Agent 1 report — official specification and scoring authority

Scope: all reads are read-only. Files written are confined to
`/Users/srujansai/Desktop/RWX - Blast Radius/experiments/agents/agent1/`:
`verify_score.py`, `prove_match.py`, `malformed.jsonl`,
`malformed_not_json.jsonl`, `malformed_wrong_shape.jsonl`,
`malformed_miss.jsonl`, and this report. Nothing in `src/`, `maps/`, `Dockerfile`,
`Makefile`, `tests/`, `release/`, `docs/`, `evaluation/` or repo root was changed.

All commands below were run from repo root unless a path is absolute.

## 1. Exact scoring semantics verified

Sources: `docs/OFFICIAL_CHALLENGE_BRIEF.md`, `SCORING.md`, `score.py`, and the live
official track page `https://www.joinbuilders.org/buildathon/tracks/blast-radius`.

| Claim | Evidence | Verdict |
|---|---|---|
| Worker cost is 2000 ms per occupied worker | `score.py:18`, `score.py:160-167`: `largest_load + WORKER_COST_MILLISECONDS * len(occupied_workers)` | Confirmed |
| Empty workers are dropped before counting; no workers = 0 cost | `score.py:156-158`, `score.py:160`; `SCORING.md:32` | Confirmed |
| A worker's load is the sum of its test durations; commit cost uses the largest load | `score.py:161-164` | Confirmed |
| Per-test duration is whole milliseconds | `score.py:66-69`: `floor(seconds * 1000 + 0.5)` | Confirmed (half-up; agrees with `round(seconds*1000)` for the 3-decimal `seconds` in `tests.json`) |
| Miss penalty is 300000 ms per commit having >= 1 unselected failing test | `score.py:19`, `score.py:169-173`, added once at `score.py:178`; `SCORING.md:44-46` | Confirmed (not per missed test) |
| Max 8 workers after dropping empty ones | `score.py:20`, `score.py:156-158` | Confirmed |
| CPU time added across the batch | `score.py:197-198`, `score.py:280-283`; `SCORING.md:48-53` | Confirmed |
| Middle of 3 totals, rounded to 0.1 s, half up | `SCORING.md:55-59`: `floor((microseconds + 50000) / 100000) / 10` | Confirmed as specification. Note: local `score.py` scores one run only; it does not itself take the median. `build/candidate_harness.py:248-307` applies medians across 3 seed runs and 3 CPU probes. |
| Rejection rule order and codes | `score.py:109-183`, table at `SCORING.md:19-30` | Confirmed: `not_json`, `wrong_shape`, `unknown_commit`, `repeated_commit`, `wrong_shape`, `unknown_test`, `repeated_test`, `too_many_workers`, then `missing_commit`; `not_utf8` first. |
| Known commits come from `answers`, not the patch directory | `score.py:133`, `score.py:175`, `score.py:239-253` (report additionally checks patch/answer agreement) | Confirmed |

Live page corroboration (fetched 2026-11-22): "busiest worker ... plus 2 seconds for
every worker ... 300 seconds ... CPU seconds are added ... runs 3 times, and the
middle total counts, rounded to 0.1 s"; baseline 1614.1 s; scorer `blast-radius-1`.

Input consistency check: root `tests.json` and `evaluation/sample/tests.json` are
byte-identical (SHA-256 `21257a93c58f4b0646c5122586d2141b4b340ad85b2f0bb251af3746de3f0dc2`);
`evaluation/sample/commits` holds 30 patches, matching the 30 keys in `answers.json`.

## 2. Independent score verifier

Path: `experiments/agents/agent1/verify_score.py`

It reimplements UTF-8 decoding, line splitting, strict JSON parsing (`NaN` /
`Infinity` rejected, long integer literals handled), all eight validation rules in
order, millisecond durations, worker loads, miss detection, and CPU/total/rounding.
It contains no import, exec or call of `score.py`:

```
$ grep -nE '^\s*(import|from)\s' experiments/agents/agent1/verify_score.py
16:from __future__ import annotations
18:import argparse
19:import json
20:import math
21:import sys
22:from pathlib import Path
23:from typing import Any
```

Usage:

```
python3 experiments/agents/agent1/verify_score.py \
    evaluation/sample/tests.json evaluation/sample/answers.json OUTPUT.jsonl \
    [--cpu-seconds S | --cpu-microseconds US] [--report]
```

Without `--cpu-*`, its single-line JSON result is key-for-key identical to one
element of `score.py --batch`. With `--report` it prints a score.py-style report;
`-` as the output path reads stdout bytes from stdin.

### Required proof cases

```
$ python3 score.py evaluation/sample evaluation/sample/answers.json experiments/OUTPUT.v19.jsonl
Simulated: 151.953 s
Misses:    0 (0.000 s of the simulated time)
CPU:       not measured here. The simulated seconds above are exact. The board adds the CPU seconds your container used and takes the middle of 3 runs.

$ python3 experiments/agents/agent1/verify_score.py evaluation/sample/tests.json evaluation/sample/answers.json experiments/OUTPUT.v19.jsonl --report
Simulated: 151.953 s
Misses:    0 (0.000 s of the simulated time)
CPU:       not included (no --cpu-seconds / --cpu-microseconds)

$ python3 score.py evaluation/sample evaluation/sample/answers.json /tmp/oracle-floor3.jsonl
Simulated: 94.351 s
Misses:    0 (0.000 s of the simulated time)
CPU:       not measured here. The simulated seconds above are exact. The board adds the CPU seconds your container used and takes the middle of 3 runs.

$ python3 experiments/agents/agent1/verify_score.py evaluation/sample/tests.json evaluation/sample/answers.json /tmp/oracle-floor3.jsonl --report
Simulated: 94.351 s
Misses:    0 (0.000 s of the simulated time)
CPU:       not included (no --cpu-seconds / --cpu-microseconds)

$ python3 score.py evaluation/sample evaluation/sample/answers.json experiments/agents/agent1/malformed.jsonl; echo "rc=$?"
Rejected: repeated_commit on line 2
rc=1

$ python3 experiments/agents/agent1/verify_score.py evaluation/sample/tests.json evaluation/sample/answers.json experiments/agents/agent1/malformed.jsonl --report; echo "rc=$?"
Rejected: repeated_commit on line 2
rc=1
```

`experiments/agents/agent1/malformed.jsonl` deliberately repeats commit `2haz` on
line 2. Other fixtures in the same directory cover `not_json` (`NaN`),
`wrong_shape` (string test number) and a valid-shape run with one failing test
omitted (miss penalty).

### Exact JSON equality across 24 fixtures

`experiments/agents/agent1/prove_match.py` drives both scorers as subprocesses and
compares their JSON results key-for-key.

```
$ python3 experiments/agents/agent1/prove_match.py
fixture                                                                     score.py --batch                                         verify_score.py                                          match
experiments/OUTPUT.v19.jsonl                                                {"misses": 0, "ok": true, "simulated_milliseconds": 151953} {"misses": 0, "ok": true, "simulated_milliseconds": 151953} True
/tmp/oracle-floor3.jsonl                                                    {"misses": 0, "ok": true, "simulated_milliseconds": 94351} {"misses": 0, "ok": true, "simulated_milliseconds": 94351} True
experiments/agents/agent1/malformed.jsonl                                   {"code": "repeated_commit", "line": 2, "ok": false}      {"code": "repeated_commit", "line": 2, "ok": false}      True
experiments/agents/agent1/malformed_not_json.jsonl                          {"code": "not_json", "line": 2, "ok": false}             {"code": "not_json", "line": 2, "ok": false}             True
experiments/agents/agent1/malformed_wrong_shape.jsonl                       {"code": "wrong_shape", "line": 2, "ok": false}          {"code": "wrong_shape", "line": 2, "ok": false}          True
experiments/agents/agent1/malformed_miss.jsonl                              {"misses": 1, "ok": true, "simulated_milliseconds": 392268} {"misses": 1, "ok": true, "simulated_milliseconds": 392268} True
experiments/runtime/harness-v19-union-map/output.seed1.jsonl                {"misses": 0, "ok": true, "simulated_milliseconds": 148440} {"misses": 0, "ok": true, "simulated_milliseconds": 148440} True
experiments/runtime/harness-v19-union-map/output.seed31337.jsonl            {"misses": 0, "ok": true, "simulated_milliseconds": 148440} {"misses": 0, "ok": true, "simulated_milliseconds": 148440} True
experiments/runtime/harness-v19-union-map/output.seed90210.jsonl            {"misses": 0, "ok": true, "simulated_milliseconds": 148440} {"misses": 0, "ok": true, "simulated_milliseconds": 148440} True
experiments/runtime/p12/rwx-v19-union-map.jsonl                             {"misses": 0, "ok": true, "simulated_milliseconds": 148440} {"misses": 0, "ok": true, "simulated_milliseconds": 148440} True
experiments/runtime/p12/blast-radius-v20.jsonl                              {"misses": 0, "ok": true, "simulated_milliseconds": 148440} {"misses": 0, "ok": true, "simulated_milliseconds": 148440} True
experiments/runtime/p12/rwx-final-root.jsonl                                {"misses": 0, "ok": true, "simulated_milliseconds": 148440} {"misses": 0, "ok": true, "simulated_milliseconds": 148440} True
edge:empty stdout                                                           {"code": "missing_commit", "line": null, "ok": false}    {"code": "missing_commit", "line": null, "ok": false}    True
edge:BOM                                                                    {"code": "not_json", "line": 1, "ok": false}             {"code": "not_json", "line": 1, "ok": false}             True
edge:not utf8                                                               {"code": "not_utf8", "line": null, "ok": false}          {"code": "not_utf8", "line": null, "ok": false}          True
edge:float 1377.0                                                           {"misses": 0, "ok": true, "simulated_milliseconds": 94351} {"misses": 0, "ok": true, "simulated_milliseconds": 94351} True
edge:bool true                                                              {"code": "wrong_shape", "line": 4, "ok": false}          {"code": "wrong_shape", "line": 4, "ok": false}          True
edge:9 workers                                                              {"code": "too_many_workers", "line": 4, "ok": false}     {"code": "too_many_workers", "line": 4, "ok": false}     True
edge:duplicate test                                                         {"code": "repeated_test", "line": 4, "ok": false}        {"code": "repeated_test", "line": 4, "ok": false}        True
edge:unknown test                                                           {"code": "unknown_test", "line": 4, "ok": false}         {"code": "unknown_test", "line": 4, "ok": false}         True
edge:Infinity                                                               {"code": "not_json", "line": 4, "ok": false}             {"code": "not_json", "line": 4, "ok": false}             True
edge:extra key                                                              {"code": "wrong_shape", "line": 1, "ok": false}          {"code": "wrong_shape", "line": 1, "ok": false}          True
edge:no final newline                                                       {"misses": 0, "ok": true, "simulated_milliseconds": 94351} {"misses": 0, "ok": true, "simulated_milliseconds": 94351} True
edge:missing commit                                                         {"code": "missing_commit", "line": null, "ok": false}    {"code": "missing_commit", "line": null, "ok": false}    True
24 fixtures, 0 mismatches
```

### CPU / total / rounding

```
$ python3 score.py evaluation/sample evaluation/sample/answers.json experiments/runtime/harness-v19-union-map/output.seed1.jsonl --cpu-seconds 2.919
Simulated: 148.440 s
Misses:    0 (0.000 s of the simulated time)
CPU:       2.919000 s
Total:     151.359000 s

$ python3 experiments/agents/agent1/verify_score.py evaluation/sample/tests.json evaluation/sample/answers.json experiments/runtime/harness-v19-union-map/output.seed1.jsonl --cpu-seconds 2.919
{"cpu_microseconds": 2919000, "misses": 0, "ok": true, "score_seconds": 151.4, "simulated_milliseconds": 148440, "total_microseconds": 151359000}
```

So the local 148.440 s figure is **simulated** seconds. With the recorded CPU
2.919 s the single-run total is 151.359 s and the official rounded score would be
151.4 s; the board additionally takes the middle of 3 runs.

## 3. Verified scores

| Item | Verified value | Evidence |
|---|---:|---|
| Best verified candidate (simulated, 0 misses) | **148.440 s** | `score.py` and verifier agree on 6 byte-identical files, SHA-256 `e26c8ead00de136039d7986e2b3ba4e686d7e3e36b013c33b8b4d56b875faa90`: `experiments/runtime/harness-v19-union-map/output.seed{1,31337,90210}.jsonl`, `experiments/runtime/p12/rwx-v19-union-map.jsonl`, `experiments/runtime/p12/blast-radius-v20.jsonl`, `experiments/runtime/p12/rwx-final-root.jsonl` |
| `experiments/OUTPUT.v19.jsonl` (simulated, 0 misses) | **151.953 s** | Both scorers; SHA-256 `93b26382b2b9561129003cc6f2ae442c3b02436d55532eb248c55f549c367545` |
| Oracle floor (simulated, 0 misses) | **94.351 s** | Both scorers on `/tmp/oracle-floor3.jsonl` (an output JSONL containing exactly the failing tests with optimal worker partitions, not scorer report text) |
| Leaderboard reference (docs snapshot) | **100.9 s** | `experiments/FINAL_DELIVERY.md:29`, attributed to RoboM on hidden practice commits |
| Leaderboard live check (2026-11-22) | **100.2 s** | Live track page: RoboM 100.2 s, next 102.5 s; baseline 1614.1 s, scorer `blast-radius-1` |

Oracle optimality was independently proved with a per-commit lower bound
`min over k=1..8 of max(max_test_duration, ceil(total_duration/k)) + 2000*k`:

```
$ python3 - <<'PY'
import json, math
t=json.loads(open('evaluation/sample/tests.json').read())['tests']
d={x['number']: math.floor(x['seconds']*1000+0.5) for x in t}
a=json.loads(open('evaluation/sample/answers.json').read())['commits']
out={}
for l in open('/tmp/oracle-floor3.jsonl'):
    o=json.loads(l); out[o['commit']]=o['workers']
def cost(workers):
    occ=[w for w in workers if w]
    return (max(sum(d[n] for n in w) for w in occ)+2000*len(occ)) if occ else 0
tot_o=tot_lb=0
for c,v in a.items():
    nums=v['failing']
    if not nums: lb=0
    else:
        total=sum(d[n] for n in nums); mx=max(d[n] for n in nums)
        lb=min(max(mx,(total+k-1)//k)+2000*k for k in range(1,9))
    o=cost(out[c]); tot_o+=o; tot_lb+=lb
    if o!=lb: print(f"NOT PROVEN {c}: oracle={o} lower_bound={lb}")
print(f"oracle total={tot_o/1000:.3f} s, lower-bound total={tot_lb/1000:.3f} s, equal={tot_o==tot_lb}")
PY
oracle total=94.351 s, lower-bound total=94.351 s, equal=True
```

Every commit's oracle cost equals the theoretical lower bound, so 94.351 s is the
true optimum for this sample, not merely a good selection.

## 4. Discrepancies found

1. **`experiments/OUTPUT.v19.jsonl` is not the 148.440 s artifact.** It scores
   151.953 s (0 misses), SHA `93b26382…`. The 148.440 s artifact is the later
   `v19_exact` / union-map snapshot preserved in the six byte-identical files
   listed above (SHA `e26c8ead…`). Any report citing `OUTPUT.v19.jsonl` as the
   148.440 s run is conflating two different outputs; `experiments/state/PROJECT_STATE.md:47`
   correctly records 151.953 s for the v19 line.

2. **The "118.351 s hard floor" in `experiments/ORACLE_FLOOR.md:25-27` and
   `experiments/FINAL_DELIVERY.md:31-33` is wrong by 24.000 s.** Its helper uses
   `range(1, min(8, max(1, len(nums)))+1)`, so for the 12 commits with zero failing
   tests it forces one worker and charges 2000 ms each: 12 × 2 s = 24 s. With the
   scorer's empty-worker rule the correct floor is 118.351 − 24.000 = 94.351 s,
   which the scorer confirms. `experiments/FINAL_ENGINEERING_REPORT.md:7-13`
   already records this correction; the older two documents were not updated.

3. **Leaderboard reference has drifted.** Docs snapshot says 100.9 s (RoboM);
   the live page now shows 100.2 s for the same team. Both are hidden-practice
   scores and are not numerically comparable to the local 30-commit 148.440 s
   simulated result.

4. **"148.440 s score" is simulated only.** Local `score.py` adds CPU only with
   `--cpu-seconds`/`--cpu-microseconds` and never takes the middle of 3 runs; the
   board score includes CPU and median-of-3. Example: CPU 2.919 s gives total
   151.359 s → rounded 151.4 s.

5. **Minor wording difference:** `SCORING.md:36` says `round(seconds * 1000)` while
   `score.py:66-69` implements `floor(seconds * 1000 + 0.5)`. For the three-decimal
   `seconds` values in `tests.json` the results coincide; the verifier follows the
   scorer's half-up implementation.

6. `/tmp/oracle-floor3.jsonl` is a candidate output file (one `commit`/`workers`
   object per line), not captured scorer text. It was scored in this report with
   the official scorer to obtain the recorded 94.351 s / 0 misses.
