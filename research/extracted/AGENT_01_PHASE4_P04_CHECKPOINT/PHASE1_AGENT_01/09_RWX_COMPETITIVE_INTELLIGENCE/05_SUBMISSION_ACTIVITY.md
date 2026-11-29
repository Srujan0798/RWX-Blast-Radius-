# 05 — SUBMISSION ACTIVITY AND PLATFORM DYNAMICS

**Sources:** `https://www.joinbuilders.org/buildathon/status` (server-rendered, with an embedded 25-second time series of global metrics), snapshotted continuously from **2026-11-21 09:30:24 UTC**; `https://www.joinbuilders.org/buildathon/leaderboard`, snapshotted at 06:49, 10:30 and every 120 s thereafter.
**Aggregate:** **177 telemetry samples** covering **62 minutes**, plus 21 host records and 3 leaderboard snapshots.

> **Scope discipline (P03 §6, §18).** The status telemetry is **competition-wide**, not RWX-specific: it aggregates every track. The leaderboard is **RWX-specific** but covers only the visible 50 of 162 teams. **Operational statistics and competitive statistics are different measurements and are never mixed here.**

## 5.1 Platform capacity

| Measure | Value | Class |
|---|---|---|
| Hosts | **21**, runtime `runc` | VERIFIED |
| Worker slots | **62** (2–4 per host), constant across the window | VERIFIED |
| Slots busy | median **17**, p95 23, max 31 → **27–50 % utilisation** | VERIFIED |
| Host CPU | median 5.6 %, max 38.9 % | VERIFIED |
| Host memory | median 11.7 GB used of 64–128 GB | VERIFIED |
| Host disk free | 129.5–168.2 GB | VERIFIED |
| **Queue depth** | **0 in 168 of 177 samples**; 1 in the other 9 (5.1 %) | VERIFIED |
| Median queue wait | **180 ms** (p05 174, p95 192) | VERIFIED |
| **Infrastructure failures** | `failed_1h` = **0 in every sample** | VERIFIED |

## 5.2 Run and scoring throughput

| Measure | min | p05 | median | p95 | max | last |
|---|---|---|---|---|---|---|
| `runs_1h` | 405 | 413 | **420** | 431 | 434 | 434 |
| `scored_1h` | 388 | 396 | **404** | 416 | 419 | 417 |
| `submits_5m` | 25 | 27 | **35** | 46 | 50 | 42 |
| `scored_5m` | 24 | 26 | **33** | 45 | 50 | 32 |
| `rejected_1h` | 13 | 14 | **16** | 19 | 19 | 17 |
| `rejected_5m` | 0 | 0 | **1** | 3 | 4 | 4 |
| `scoring` (concurrent) | 7 | 9 | 15 | 21 | 30 | 16 |
| `viewers` | 249 | 261 | 284 | 306 | 327 | 327 |
| `scored_total` (all-time) | 3793 | — | 3997 | 4189 | 4217 | 4217 |

## 5.3 Scoring latency — the number that governs our iteration speed

| Measure | min | median | max |
|---|---|---|---|
| **p50 scoring latency** | 82.4 s | **83.6 s** | 85.0 s |
| p95 scoring latency | 334 s | 816 s | 877 s |
| average total | 105.7 s | 126.0 s | 160.6 s |

**Our feedback loop is ~90 seconds.** A submission that is accepted is scored
in about a minute and a half. **That is the single most useful operational
fact in this dossier**: it means a tight submit → read → fix → resubmit loop
is physically possible, and the constraint on how many iterations we can make
is our **hourly submission allowance**, not the platform's latency.

## 5.4 Rejections — 3.8 % of all runs

`rejected_1h` median **16** against `runs_1h` median **420** ⇒ **≈3.8 % of
runs are rejected**, while `failed_1h` is **always 0**. So rejections are
*our* fault (a broken output contract, a build failure, a crash, a timeout),
not the platform's.

**Consequence for us, and it is a hard rule:** a rejected submission
**"never changes your best score"** but it **does consume one of our hourly
slots**. With a 3.8 % base rate of rejection caused by other teams' mistakes,
and our own failure modes being *entirely preventable* (we can run the
organisers' own `score.py` against our own output offline before every
submission), our expected rejection rate should be **0 %**. **Never submit
an unvalidated output.** This is blueprint call P12's gate.

## 5.5 Is the 1-submission-per-hour limit actually binding?

The track page: *"Your team may submit once an hour to start. We raise the
limit if the queue stays short."* Measured: **queue depth 0 in 95 % of
samples, utilisation ~30 %, wait 180 ms, zero infrastructure failures.**

**INFERRED: the platform has roughly 3× spare capacity and an empty queue, so
the hourly limit is a *policy* the organisers have stated they relax, not a
capacity ceiling.** We cannot verify the relaxed value without submitting, so
the safe reading is: **assume 1/hour, and probe it** — a second submission in
an hour either works (and we learn a new, very valuable fact about our
iteration budget) or it is rejected (and, per §5.4, that rejection is
*invisible* to our score but consumes the slot).

## 5.6 Does the platform reveal score history?

**No.** The board exposes one row per team: the team's **best** practice score,
its displayed rank, and the timestamp of that submission. There is no
per-submission history, no list of a team's attempts, and no count of how many
times a team has submitted. The board also carries the starter bot as a
reference row on the track page.

**Consequence:** the board cannot tell us how many iterations a top team made,
or whether their score is a lucky best-of-many or a steady improvement rate.
**We cannot infer a competitor's iteration count.** (See
`06_PUBLIC_COMPETITOR_INTELLIGENCE.md` — this is part of why the leading
teams' approaches remain UNKNOWN.)

## 5.7 Are previous team scores replaced or preserved?

**Preserved as the team's best.** The track page says the leaderboard *"ranks
each team's best practice score alongside the starter bot"*, and the visible
data is consistent: a team's row shows its best score and the timestamp of that
submission. **A worse submission does not lower your row.** This is good news
for experimentation: **we can submit freely without risking our standing** —
only our *slot consumption* is at risk.

## 5.8 How much time is realistically available for further iterations?

| Constraint | Value |
|---|---|
| Wall-clock to the cut-off | ≈ **28 h** from 10:35 UTC on 2026-11-21 |
| Submission allowance | 1/h nominally (§5.5: possibly more) ⇒ **≈28 opportunities**, realistically ~15–20 usable after validation and thinking time |
| Feedback latency per iteration | **≈90 s** — not the bottleneck |
| Our own engineering throughput | the bottleneck: 12 commits, three mechanisms, ~4 days at a normal pace; **~28 h at our pace** |

**The honest conclusion:** the platform is not the constraint; **we are**. The
submission allowance is ~28 opportunities against a work backlog that is
*bounded but not small*. This is why the plan front-loads the three
highest-value mechanisms and submits early rather than iterating on polish.
