# 05 — Submission activity and platform dynamics

Sources: [status page](https://www.joinbuilders.org/buildathon/status) snapshots SN-2 (10:14:24 UTC) and SN-6 (10:20:27 UTC); [track page](https://www.joinbuilders.org/buildathon/tracks/blast-radius) embedded JSON; [homepage](https://www.joinbuilders.org/buildathon) rules. Units are kept distinct: **teams**, **participants**, **submissions** (entries sent), **scored runs** (completed scorings), **workers** (scoring machines).

## 1. Fleet totals, all tracks (VERIFIED)

| Counter | 10:14:24 | 10:20:27 |
| --- | --- | --- |
| Teams (all tracks; INFERRED registrations) | 1,667 | 1,669 |
| Participants | 2,884 | 2,888 |
| Workers online / busy | 62 / 20 | 62 / 20 |
| Runs in the last hour | 419 | 426 |
| Scored runs, total | 4,086 | 4,133 |
| Watching | 295 | 288 |

## 2. Blast Radius counters (VERIFIED)

| Counter | 10:14:24 | 10:20:27 |
| --- | --- | --- |
| Practice limit | 1 submission per hour per team | same |
| Workers (track) | 8 (1 busy) | 8 (2 busy) |
| Queue | 0 (max depth 1000) | 0 |
| p50 / p95 scoring time | 53.6 s / 274 s | 53.3 s / 267.6 s |
| Average wait in queue | 365 ms | 379 ms |
| Scored / rejected / failed, last hour | 74 / 3 / 0 | 76 / 3 / 0 |
| Scored runs, track total | 769 | 776 |
| Teams on board | 228 | 230 |

The 5-minute series (178–179 points, 09:14:46–10:20:22): submits per 5 min 1–12; scored per 5 min 1–13; queued max 1; scoring at once max 5; runs per hour 71–81; p95 246–326 s; average total time 56–165 s.

## 3. Derived dynamics (INFERRED unless marked)

1. **Scored runs per team.** 776 scored runs ÷ 230 teams ≈ 3.4 per team over ~11.3 h since opening (23:00 → 10:20). The distribution is UNKNOWN: some teams have many, others one.
2. **Submission intensity.** With 1 per hour per team, the ceiling is 230 per hour. The observed ≈ 75–78 per hour is ≈ 33 % of the ceiling. In a typical hour about a third of teams submit (INFERRED, assuming one per team).
3. **Scorer capacity.** 8 workers × 3600 s ÷ 53 s (p50) ≈ 540 runs per hour at median duration. At p95 durations it is ≈ 105 per hour. Current utilisation is low (1–2 of 8 busy). ESTIMATE.
4. **Deadline crush risk.** The public chat (leaderboard page, Sat ≈ 4:28–4:37 AM ET) includes people "waiting to submit right before deadline". If most of 230+ teams submit in the last hour with p95-like runs, demand (≈230) exceeds p95 capacity (≈105). The rules also allow only one entry per team in flight, queued entries included. HYPOTHESIS: late submissions may still be queued or scoring at the cutoff. Whether a queued entry at cutoff counts is UNKNOWN (P02 U-list). → D-12 (submit the final candidate early) stands.
5. **Improvement cadence.** Top-50 best-score times by UTC hour: 02:4, 03:4, 04:3, 05:4, 06:5, 07:7, 08:10, 09:9, 10:4 (first 16 min). Activity at the top accelerated through the morning US time (VERIFIED counts; they cover the top 50 only).
6. **Short-term volatility.** No top-50 change in the 6 minutes from 10:14 to 10:20. The leader's best is from 09:26:55. The #2 best is from 08:12. Many top teams hold for hours between improvements (VERIFIED for those timestamps).
7. **Rejected runs** (≈3 per hour, ≈4 %) still consume the hourly slot (homepage rule, VERIFIED). A format error costs a full hour of practice feedback.

## 4. Official rule constraints on activity (VERIFIED, [homepage](https://www.joinbuilders.org/buildathon))

- One entry per team in flight at a time per track, including entries waiting in line.
- Every submission counts toward the hourly limit, even a rejected one.
- The best score stays on the practice board.
- Pick the final submission before the cutoff. Otherwise the best goes through.
- Practice standings update every few seconds.

## 5. Remaining practice budget (ARITHMETIC)

From 10:20 UTC Sat to the 16:00 UTC Sun cutoff is ≈ 29.7 h, i.e. at most 29 more practice submissions per team at 1 per hour. Each one returns (simulated seconds, CPU, misses) and never which commit missed (P02). That budget is the only official feedback channel.
