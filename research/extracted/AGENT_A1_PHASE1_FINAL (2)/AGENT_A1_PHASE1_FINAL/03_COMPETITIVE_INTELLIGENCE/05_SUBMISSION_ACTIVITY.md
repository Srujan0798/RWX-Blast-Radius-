# P03 — Submission and Scoring Activity Snapshot

**Source:** Official status page, https://www.joinbuilders.org/buildathon/status  
**Displayed update:** 04:26:37 AM ET on 2026-11-21 (converted to 14:56:37 IST; snapshot retrieved at approximately 15:02 IST).  
**Volatile snapshot; not a historical time series.**

## RWX track metrics

| Metric | Snapshot value |
|---|---:|
| Submission limit | 1 per hour per team (initial limit) |
| Queue | 0 / 1,000 |
| Workers in use | 2 / 8 |
| p50 | 52 s |
| p95 | 4 min 29 s |
| Wait | 426 ms |
| Scored, preceding hour | 72 |
| Rejected, preceding hour | 3 |
| Failed, preceding hour | 0 |
| Queue depth | 0 |
| Scored / 5 minutes | 4 |
| Displayed run time | 88.4 s |

The page also states the organizer may increase the one-per-hour limit if the queue stays short. Do not assume a rate-limit increase unless the dashboard or rules actually show it.

## Global platform metrics (not RWX-only)

- Workers online: 62.
- Waiting: 0.
- Watching: 304.
- Fleet in use: 17/62 (27%).
- Participants: 2,861.
- Teams: 1,653.
- Runs in preceding hour: 422.
- Scored across all tracks: 3,763.
- Queue depth: 0.

## Interpretation and limitations

- RWX appears operational with no visible queue and only 2 of 8 track workers busy at the captured instant.
- At this snapshot the practical per-team iteration constraint is the hourly submission rule, not an observed queue backlog. This could change quickly.
- The p50/p95 and displayed run-time fields are dashboard measurements. The status source does not define the exact measurement window/aggregation beyond the labels; do not interpret p95 as a per-team scoring guarantee.
- 72 scored + 3 rejected/failed activity counters are runs/submission outcomes, not 75 unique teams.
- The public page does not expose per-team submission histories, score trajectories or exact timestamps for each visible leaderboard result.
- The 88.4 s display is not the same thing as the challenge's hard 3-minute practice batch runtime limit. Treat these as separate measures unless the dashboard documents their equivalence.

## Timeline constraint

Official track page cutoff: Sunday, November 22, 2026, 11:00 AM EST = 16:00 UTC = 21:30 IST. At the P03 snapshot time of approximately 15:02 IST on Saturday, November 21, this was about 30 hours 28 minutes away. Recheck the official page before final submission; do not rely on a stale countdown.
