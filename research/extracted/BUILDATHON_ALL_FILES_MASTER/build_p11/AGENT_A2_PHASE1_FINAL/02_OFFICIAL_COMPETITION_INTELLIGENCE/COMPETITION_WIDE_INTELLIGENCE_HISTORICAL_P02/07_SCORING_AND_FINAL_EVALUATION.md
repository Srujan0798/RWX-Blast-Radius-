# 07 — SCORING AND FINAL EVALUATION (A1 LANE DEPTH FILE)

P02 FILE 07 | AGENT A1 | 2026-11-21 | All arithmetic below computed by script and printed in EXECUTION_HISTORY (P02 entry). Frontier numbers are 2026-11-21 snapshots (volatile).

## 1. RWX Blast Radius

### Exact equations (VERIFIED, S005)

- test_duration(test) = round(seconds * 1000) milliseconds (whole-ms arithmetic everywhere).
- worker_load(w) = sum of test durations assigned to w.
- commit_cost = 0 if no non-empty workers, else max_w worker_load(w) + 2 s x (#non-empty workers, cap 8 after dropping empties).
- miss = at least one FAILING test of that commit is in no worker; each miss +300 s.
- simulated = sum(commit_cost) + 300 x misses.
- total = simulated + CPU_time (every process, user+system, start to exit, microseconds; build not charged).
- submission score = middle of 3 valid totals, rounded to 0.1 s, halves up: floor((us + 50000)/100000)/10.
- Final: middle of 5 totals on one idle machine (top >=5 entries), replaces practice score; ties: within 1 s of best = tied, earliest submission wins.

### Worked examples (computed)

- Example 1: workers [[t1,t2],[t3]] with loads 5.200 s and 3.100 s -> commit cost = 5.200 + 2x2 = 9.200 s.
- Example 2: same commit but t4 (failing) omitted -> +300 -> 309.200 s. One miss outweighs ~30 typical correctly-selected commits near the frontier.
- Example 3: run-nothing on a no-op commit = 0 s.
- Example 4: 0.5 s of tests in ONE worker = 0.5 + 2 = 2.5 s; the same tests split over 3 workers (0.2/0.2/0.1 loads) = 0.2 + 6 = 6.2 s. Over-splitting tiny selections is score-negative; worker count must follow load.
- Frontier decomposition (INFERENCE, snapshot 149.7 s over 30 practice commits): average ~5.0 s/commit including CPU — implies near-zero miss count and aggressively small selections with minimal worker counts.

### Improvement levers, ranked by expected magnitude (my lane)

1. Miss avoidance discipline (300 s each) — dominate everything else.
2. Correct no-op detection (12/30 sample commits run nothing) — large fixed savings.
3. Selection precision (run only plausibly-failing tests; pinned-commit coverage/import/fixture maps are the permitted substrate).
4. Worker-count optimization (2 s per worker; match worker count to load).
5. CPU thrift at run time (every microsecond of analysis is charged; move work to build).
6. Packing quality (busiest-worker term) — minor once selection is small.

### Final mechanics

Unseen commits INCLUDING change kinds not in practice; ~1.5x batch (4.5 min budget); at least top 5 re-scored 5 runs, one idle machine, middle counts, replaces practice score. Generalization pressure: selector must be principled from pinned-commit maps, not tuned to the 30 sample patches. Tie band: within 1 s of the leader = tied, earliest wins (submit a defensible score EARLY; refine after).

## 2. Shopping Sessions

### Exact procedure (VERIFIED, S003/S012b)

- Practice: build Dockerfile; check on dev set (1M, seed 1) + 36 fixtures; time ONCE on hidden ~20M events; runs under 20 s are timed 3 times, scored on the MEDIAN (>=20 s: the single timed run stands).
- Final: rebuild chosen commit; time 3 times on ~60M NEW events (made after submissions close); each run capped 3 minutes — ANY run over 3 minutes = NO final score; otherwise median.
- Metric: start-to-exit seconds; lower better; equal scores rank earlier first.
- Correctness is a hard gate ("fastest correct pipeline wins"); official self-check invariants tie the two tables together.

### Worked arithmetic (computed)

- Final event scale = 3x practice. A pipeline at 0.89 s on ~20M practice events implies roughly 2.7 s at 60M IF scaling were perfectly linear (INFERENCE — real scaling depends on skew, spill behavior, partition counts; whale people and device-shared mega-persons create hot keys).
- The 3-minute cliff at 60M corresponds to ~1.0 min at 20M: the practical safety ceiling on practice runs is ~60 s (homepage guidance, verbatim) — 10x safety margin against the frontier.
- Frontier snapshot: best visible 0.89 s vs baseline 172.00 s (x193); top cluster 0.89-1.48 s (5 teams), then 1.80, 1.94, 2.09, 2.34, 2.63.

### Improvement levers (ranked; my lane)

1. Correctness on every fixture/boundary (session gaps exactly 30:00.000/.001, click boundary ties, byte-wise tie-breaks, \r handling, F2 offsets, dedup-before-validation, late-event exactly-24 h) — a single violated edge case zeroes the run.
2. Engine/parallelism choice (8 cores; columnar + vectorized; measured, not assumed — P09).
3. Memory/partition tuning (24 GB, 50 GB scratch; hot-key skew from whales/shared devices).
4. Output write cost (Parquet encoding, file count) — inside the timed window.
5. Startup cost (interpreter/engine boot is inside start-to-exit).

### Final mechanics

60M unseen events "made after submissions close" (generator-fresh distributions, new seed); 3-run median on the SAME data (one idle-machine retiming for the fastest entries per homepage); the cliff turns tail-risk into zero — latency variance control (GC, spill storms, skew) is a scoring variable, not an engineering nicety.

## 3. Mech Royale

### Exact procedure (VERIFIED, S004/S007)

- Per match: 16 - place points; same-tick deaths share placement; clock-out survivors ranked by HP.
- Practice score = mean over 48 matches vs one coordinated house-bot squad (shared vision, hunt weakest first, escalating aggression); seeds private and FIXED all event; slot/spawn vary.
- Final: chosen submission locks practice score; top 32 -> qualifying 16 matches vs OTHER QUALIFIERS on new seeds; top 16 -> 64-match series on new seeds; series mean alone decides; earlier submission breaks ties; standings hidden until the end; last 4 matches live at the venue.
- Baseline 1.15; frontier snapshot: best 5.58 of a theoretical 15.0.

### Arithmetic of the frontier (computed)

- Best visible 5.58 mean = average placement ~10.4 of 16 vs house bots — i.e., the field's best still dies mid-pack on average; the house-bot squad is a strong opponent (it coordinates against you).
- Qualifying (final) uses the same metric vs qualifiers: PvP strength, not house-bot exploitation, decides advancement.
- 48 practice matches at 4 submissions/hour: a submission is scored in minutes; iteration budget is generous (my lane note: the binding constraint is ENGINEERING TIME, not submission quota).

### Improvement levers (ranked; my lane)

1. Not dying early (placement mean dominates: each earlier death costs ~1 point of mean per match).
2. Zone discipline (phase damage ramps 20->260 HP/s; zone damage ignores armor and blocks regen).
3. Latency safety (answer <50 ms ALWAYS; >2% late fails check.py — a rejected submission; coasting loses one-shot actions).
4. Combat efficiency under the weapon triangle + rear-armor rule; cube economy (+4% HP/+4% dmg per cube to 10; size penalty 5%/cube).
5. Matchup-aware loadouts (cook-off/short/concuss counters), supply-drop timing (3 x full heal + 3 cubes at 70/140/210 s).

### Final mechanics vs practice (generalization risk, VERIFIED structural)

Practice = anti-squad survival puzzle with FIXED seeds; final = free-for-all vs adaptive humans/bots on NEW seeds. Exploits tuned to house-bot patterns may not transfer; general behaviors (survival, zone, latency discipline, resource economy) do. The funnel (48 practice -> 16 qualifying -> 64-match series) rewards consistency across ~80 fresh-seed matches.

## 4. What determines first place (per track, one line each)

- RWX: near-zero misses + tiny precise selections + minimal workers + thrifty CPU, generalized to unseen change kinds, submitted early enough to own tie-breaks.
- Shopping: exact correctness on generator-fresh dirt at 60M scale with median run time at the frontier (sub-3 s class) and zero cliff risk.
- Mech: surviving deep into 64 fresh-seed PvP matches (series mean), built on a latency-disciplined, zone-disciplined, resource-smart policy.
