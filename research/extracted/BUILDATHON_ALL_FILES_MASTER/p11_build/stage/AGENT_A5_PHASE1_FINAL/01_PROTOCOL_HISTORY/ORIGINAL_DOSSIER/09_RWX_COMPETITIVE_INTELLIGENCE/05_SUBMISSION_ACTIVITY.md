# 05 — SUBMISSION ACTIVITY AND PLATFORM DYNAMICS

P03 FILE 05 | AGENT A1 | 2026-11-21 09:41–09:52Z | Sources: S016/S019 (status), S020 (live), S021 (page), S023 (Friday cached board) | Classes: VERIFIED unless noted

## Entity distinctions (per protocol Section 6)

| Entity | Definition | Observed |
| --- | --- | --- |
| Teams | Registered entries with ≥1 scored RWX submission | **225** (board rows = current best per team) |
| Participants | People | 2,866 fleet-wide (S019) |
| Registered teams fleet-wide | All tracks | 1,658 |
| Submissions | Uploads accepted for scoring | NOT exposed per-team; RWX `scored_1h` + `rejected_1h` are the aggregate proxies |
| Scored runs | Scoring executions (each submission = 3 runs; middle counts) | RWX `scored_total` 658 at 08:45Z; fleet 3,869–3,897 at 09:45–46Z |
| Workers | Scoring containers | **RWX: 8 dedicated** (active_workers, both polls); fleet 62 workers on 21 hosts, 10–29 busy |
| Viewers | Live page watchers | 248–325 concurrent |

## Official submission rules in force (S002/S005/S021)

- RWX `practice_limit`: **1 submission/hour/team** (field on the track object; the homepage rules state the organizer may raise the limit if the queue stays short).
- `max_queue_depth`: 1,000; `queue_depth`: **0** at every observation (07:58Z, 08:42–09:46Z series, 09:46Z). Zero failures (`failed_1h: 0`).
- `opens_at`: 2026-11-20T23:00:00Z (= 6:00 PM ET kickoff). `cutoff_at`: 2026-11-22T16:00:00Z. `locked_at`: null. Track `open: true, paused: false`.
- Scoring latency (RWX): **p50 51.2–51.9 s, p95 252.7–305.3 s, avg total 85.6 s, avg queue wait 0.17–0.40 s**. Recent RWX receipts: 67.2 s, 99.7 s, 339.6 s end-to-end (including Docker build).

## Measured throughput (RWX)

| Window | Scored runs | Rejected |
| --- | --- | --- |
| 08:42–08:45Z ops series | `scored_1h` 79–84; `submits_5m` 5–6; `scored_total` 654→658 | `rejected_1h` 5 |
| 09:45:42Z (S019 poll 1) | `scored_1h` 73 | `rejected_1h` 2 |
| 09:46:38Z (S019 poll 2) | `scored_1h` 73 | `rejected_1h` 2 |

Readings (INFERRED from VERIFIED counters):
1. **Effective RWX submission rate ≈ 60–84 scored runs/h ≈ 20–28 submissions/h** (3 runs each) — i.e., only ~10% of the 225 teams use their full 1/hour allowance in any given hour. The platform is NOT saturated; the binding constraint is team iteration, not workers.
2. **Scoring capacity is idle-heavy**: 8 dedicated RWX workers, 0–2 busy at observation; p95 4–5 min is build-dominated (the rules warn: a build that runs sqlglot's tests takes minutes; a committed map builds in seconds). Teams with precomputed maps get their feedback in ~1–1.5 min; teams building maps on every submission wait ~4–6 min.
3. **Rejections are real but rare** (2–5/h): likely stdout-size/format violations or build failures. They consume no board row; a rejected submission still burns your hourly slot (INFERRED — not officially documented).
4. **No score history is published.** The board shows one row per team (current best). Whether the platform preserves past scores internally is unknown; publicly, only the best and its timestamp exist. Tie-breaking therefore depends on the `at` of the BEST submission, and teams cannot see rivals' submission cadence except through board movement.

## Activity timeline (VERIFIED board timestamps, current best per team, 225 rows)

| Hour (UTC) | Rows scored | Note |
| --- | --- | --- |
| Nov 20 23Z | 4 | first hour after 23:00Z open |
| 00Z | 5 | |
| 01Z | 10 | |
| 02Z | 19 | |
| 03Z | 16 | |
| 04Z | 18 | |
| 05Z | 21 | |
| 06Z | 33 | acceleration begins |
| 07Z | 33 | |
| 08Z | 36 | |
| 09Z (to ~09:41) | 30 | on pace for ~45/h |

Friday cached board adds per-team submission counters (S023, CROSS-VERIFIED vs S002 snapshot): from 1 submission (fortnite pirate token reached 149.7 s on ONE) to 128 (`ConfuciusCode735`), 163 (`Cawan Madu Corp`), 164 (`DeepBlue`). These counters are incompatible with a strict 1/h limit over 10.5 h, so they almost certainly count scoring RUNS (3 per submission) and/or pre-limit attempts; either way they show extreme iteration variance in the tail. The current live API no longer exposes counters.

## Live movement during the P03 session

- 09:45:42Z → 09:52Z: `ND` 146.3 → **144.9** (scored 09:45:04Z). One improvement visible in a 6-minute window; consistent with ~20–28 submissions/h whose better results surface occasionally.
- Best-sequence rewrite rate: 4 distinct leaders in 3.1 h (149.7 → 146.3 → 138.1 → 136.1 → 131.5).

## Time realistically available

Cutoff 2026-11-22T16:00Z. From P03 close (~10:00Z): **~30 h**. At the observed cadence, expect roughly 25–30 more hourly submission slots per team; a disciplined team can land ~15–25 scored attempts. The final evaluation (top-5, 5 runs each, unseen commits) follows after cutoff (file 09).
