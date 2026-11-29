# 01 — LEADERBOARD SNAPSHOT (TIMESTAMPED OFFICIAL EVIDENCE)

P03 FILE 01 | AGENT A1 | CAPTURED 2026-11-21T09:41:42Z–09:52Z | ALL EVIDENCE CLASS: VERIFIED (official endpoints) unless noted

## 0. Capture method and timestamps

| Poll | Endpoint | Server `now` | Rows returned |
| --- | --- | --- | --- |
| LB page render | `https://www.joinbuilders.org/buildathon/leaderboard` | ~09:42:12Z (latest event timestamp in stream) | 50 per track (embedded flight data) |
| Poll 1 | `https://www.joinbuilders.org/buildathon/standings/blast-radius` | 09:45:42.665589Z (from `/buildathon/live`) | **225 (rank 1→225, COMPLETE)** |
| Poll 2 | same | 09:46:38.045431Z (`/buildathon/status/data` now) | 225 |
| Poll 3 | same | ~09:52Z | 225 |

Snapshots of record: `01_OFFICIAL_SOURCES/snapshots/P03_*` (page HTML, full standings JSON x3, live endpoint, status data x2, all-tracks JSON).

Endpoint discovery: the Next.js flight payload and the JS bundle (`chunks/3doxmuqg944x2.js`, `3wai1835rcsh0.js`) expose the route table `PAGES = {leaderboard: "/buildathon/leaderboard", live: "/buildathon/live", status: "/buildathon/status", statusData: "/buildathon/status/data", standings: e => "/buildathon/standings/${e}"}`. The dedicated per-track `standings` endpoint returns the complete ranking while the embedded page widget truncates to 50.

## 1–5. Population, ordering, semantics

1. **Total RWX teams: 225** (poll 1–3 `team_count` 224→225 during capture; 165 at Friday's board, 164 at P01 capture ~07:29Z — +61 teams in ~2.4 h).
2. **Entries displayed on the public page: top 50 per track.**
3. **Is the entire leaderboard publicly accessible? YES — via `standings/blast-radius`** (225 rows, rank 1→225, no sign-in). The 50-row truncation is a UI choice: the JS checks `(team_count ?? 0) > standings.length` and, when signed in, looks up only your own team's row. A non-signed-in visitor can fetch the full JSON.
4. **Ordering:** the endpoint rows carry an explicit `rank` field, monotonic with score ascending (direction: lower wins). The embedded page widget and the search-engine cache of the track page show rows NOT score-ordered (cached top-5 shows 160.2 → 151.8 → 149.7 → 146.3 → 153.7); ranking must always be re-derived from `score`, never from display order.
5. **Rows = rank of the team's best current submission.** Each row: `{at, rank, team, score}`. `at` = timestamp of the scored submission that currently ranks (not the team's first submission; no submission history is exposed). `team` = public team name. No participant identities are exposed.

## 6–15. Score points of interest (from 225 complete rows, poll t3)

| # | Metric | Value | Note |
| --- | --- | --- | --- |
| 6 | Lowest recorded practice score (best) | **131.5 s** — team `67` | scored 09:26:55Z, 15 min before first capture |
| 7 | Second-lowest | **136.1 s** — `1212` | gap to best 4.6 s (3.5%) |
| 8 | Third-lowest | **138.1 s** — `fortnite pirate token` | was the 07:29Z leader at 149.7 |
| 9 | Top five | 131.5 / 136.1 / 138.1 / 144.9 / 151.5 | ND improved 146.3→144.9 at 09:45:04Z during capture |
| 10 | Top ten | … 158.0 s at rank 10 (Steve WK) | top-10 boundary |
| 11 | Median (n=225) | **225.4 s** | mean 435.5, stdev 521.2 |
| 12 | Distribution | Q1 187.3 / Q3 482.7, IQR 295.4; max 4,594.3; see file 03 | long right tail |
| 13 | Teams below baseline 1,614.1 | **218** (1 equal: exact 1614.1; 6 above) | 96.9% of population beats baseline |
| 14 | Within 5/10/20% of best | **2 / 3 / 9 teams** | thin frontier |
| 15 | Invalid/rejected submissions | Not on the board; ops stream shows RWX `rejected_1h` = 2–5, 0 `failed_1h`; 18–20 rejections/h fleet-wide | VERIFIED via status data |

## Truncation and visibility caveats

- `final_count` and `final` are null for all tracks: the final board is not published yet; what we see is PRACTICE ONLY.
- The Friday-format alphabetical full board (with per-team submission counters) is preserved in the search-engine cache (S023) and cross-checks with the P01 S002 snapshot (same top cluster, same tail values 4594.3/3464.0/2530.9). It is evidence of format history, not of current state.
- Coverage disclosure: statistics in files 03/04 are computed on the COMPLETE 225-row population captured at a moment in time; the population itself changes minute-to-minute (teams joining and improving).

## Raw evidence index

| Artifact | Path |
| --- | --- |
| Leaderboard page HTML | snapshots/P03_leaderboard_page_2026-11-21T0942Z.html |
| All four tracks embedded standings | snapshots/P03_all_tracks_leaderboard_2026-11-21T0942Z.json |
| FULL RWX standings polls 1–3 | snapshots/P03_standings_blast_radius_FULL_2026-11-21T0945Z.json, P03_standings_rwx_poll2_…T0946Z.json, P03_standings_rwx_poll3_…T0952Z.json |
| Live endpoint | snapshots/P03_live_endpoint_2026-11-21T0945Z.json |
| Status data polls | snapshots/P03_status_data_2026-11-21T0945Z.json, P03_status_data_t2_2026-11-21T0946Z.json |
| Track page HTML | snapshots/P03_track_page_2026-11-21T0942Z.html |
