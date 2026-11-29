# INTEL-005 — Track C proof of work: the metric is mostly not ours

**Class:** EXPERIMENTALLY VALIDATED
**Seats:** AGENT_06 (Game Intelligence) — authored and measured · AGENT_01 — reviewed
**Sources:** SRC-014, SRC-015

## The kit runs locally, without Docker

`check/check.py` spawns whatever command follows `--`, so
`python3 check/check.py -- python3 -u python/example_bot.py` works. **Both
starter bots PASS conformance** (300 observations, 0 late, 0 bad lines):

| bot | p50 | p90 | p99 | max | late (>50 ms) |
|---|---|---|---|---|---|
| Python starter | 0.7 ms | 1.0 ms | 6.2 ms | 29.7 ms | 0 |
| TypeScript/Node starter | 0.7 ms | 4.9 ms | **41.4 ms** | **45.2 ms** | 0 |

The Node starter is one bad frame from the deadline — and the rules warn that
*"answer times vary by a few ms between runs and machines, so a bot that
answers near the limit can score differently on a rerun."*

## Navigation: what is and is not affordable at 50 ms

| Method | Measured | Verdict |
|---|---|---|
| A\* on the 1 m grid (774 k cells, 8-connected) | **85 ms – 9 411 ms**, median 488 ms | **disqualifying** (2–190× over budget) |
| A\* on a 32 m waypoint graph (619 / 4 779 nodes) | median **0.20 ms**, p90 3.8 ms, max 26.6 ms | viable |

The arena is 1.85 MB (`world.json` 300 KB + `terrain.i16` 1.55 MB), so the
world model can be **baked at image-build time**.

## The finding that decides the track

There is **no simulator and no house-bot code in the kit** — `check.py` says
it outright: *"It is not a simulation. The observations do not react to your
actions."* So the final's conditions cannot be reproduced without building
them. **We built them**: `mech_work/lab/sim.py`, a ~500-line 16-mech FFA
simulator with the real 120°/200 m vision model, LOS, the arm gun, the six
zone phases, and — crucially — opponents that **fight each other**, which is
the final's actual condition. Throughput **10.1 matches/min**.

The same bot, the same code, only the opponents' targeting rule changed:

| mode | your score | your kills | score − kills | reading |
|---|---|---|---|---|
| **FFA (the final's condition)** | 9.77 | 0.33 | **9.44** | **97 % of the final score is third-party kills** |
| squad (the practice condition) | 8.20 | 0.40 | 7.80 | practice is also mostly house bots dying to the zone |

And the board: the whole spread is **1.29 points** across 168 teams, against
a 48-match standard error of ≈0.58 points. **Most of the published ranking is
noise**, and the practice score is a *shifted* proxy for the metric that
actually decides the prize.

## Incorporation into the selection

Track C's criterion-1 score (5.0) and criterion-3 score (4.0) now rest on a
measurement rather than an argument. Track C is **not selected** — not because
the engineering is hard, but because **the deciding quantity is mostly outside
our control**, and our ability to tell whether we improved is bounded by a
proxy that is not the metric.

The switch condition is stated precisely: *reconsider only if the local FFA
self-play harness shows our bot beating the coordinated house squad by ≥2
placement points.*
