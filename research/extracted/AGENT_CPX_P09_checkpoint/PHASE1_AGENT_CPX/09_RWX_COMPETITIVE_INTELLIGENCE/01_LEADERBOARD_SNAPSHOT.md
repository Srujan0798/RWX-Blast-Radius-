# 01 — Leaderboard snapshot (P03, timestamped board evidence)

Agent CPX · P03 v1.0 · all times UTC on Sat 21 Nov 2026 unless noted. Evidence classes are defined in P03: VERIFIED, CROSS-VERIFIED, PUBLICLY DOCUMENTED, INFERRED, HYPOTHESIS, UNKNOWN.

## 1. Snapshots taken (raw files in `snapshots/`)

| ID | Retrieved (UTC) | Method | Page | What it holds | File |
| --- | --- | --- | --- | --- | --- |
| SN-1 | 10:14:24 | curl (server HTML) | [leaderboard](https://www.joinbuilders.org/buildathon/leaderboard) | top 5 per track + public chat | `leaderboard_20261121T101424Z.html` |
| SN-2 | 10:14:24 | curl | [status](https://www.joinbuilders.org/buildathon/status) | fleet totals, per-track counters, 5-min series, anonymised recent runs | `status_20261121T101424Z.html`, `status_series_blast-radius_20261121T101424Z.csv` |
| SN-3 | 10:14:24 | curl | [track page](https://www.joinbuilders.org/buildathon/tracks/blast-radius) | server HTML: top 50 rows + baseline row; embedded track JSON | `tracks_blast-radius_20261121T101424Z.html`, `tracks_json_20261121T101424Z.json` |
| SN-4 | 10:16:24.542 | sandbox browser, DOM after hydration | track page | **all 229 rows** (228 teams + baseline) | `board_rendered_20261121T101624Z.json` |
| SN-5 | 10:20:27 | curl | track page | second embedded JSON (change rate) | `tracks_blast-radius_20261121T102027Z.html`, `tracks_json_20261121T102027Z.json` |
| SN-6 | 10:20:27 | curl | status | second status series | `status_20261121T102027Z.html`, `status_series_blast-radius_20261121T102027Z.csv` |

Parsing is reproducible: `tools/extract_board.py` (embedded JSON), `tools/parse_rows.py` (server rows), `tools/parse_status.py` (status), `tools/score_stats.py` (register + statistics). Nothing was fetched by guessing private endpoints. Every value comes from pages served to any anonymous visitor.

## 2. How the board is built (VERIFIED from SN-3/SN-4)

1. The server HTML contains only the **top 50** standings plus the baseline row. The browser renders all 228 teams client-side. A first DOM query before hydration returned 51 rows. The re-query after hydration returned 229. Coverage of the register is therefore **228/228 teams on the board at 10:16:24** (100 % of the visible board population).
2. **Page order is not ranking.** The rendered rows are not sorted by score (an alphabetical-like order). Each row carries a displayed rank, a `title` attribute with the team name, the score, `data-leader` / `data-baseline` / `data-you` flags, and a CSS `--place` = rank − 1.
3. Displayed ranks 1..228 are unique and monotone in score. My independent numeric sort differs from the displayed rank in **13 places**, all inside equal-score groups. The official rule ranks the earlier submission first at equal score. Submission times are public only for the top 50, so for ties below rank 50 the official order is accepted as displayed (VERIFIED as displayed; the tie basis is UNKNOWN to me).
4. The embedded JSON for `blast-radius` (SN-3, 10:14:24) holds: `opens_at` 2026-11-20T23:00Z; `cutoff_at` 2026-11-22T16:00Z; `standings` = 50 objects `{at, rank, team, score}`; `team_count` 228; `queue_depth` 0; `active_workers` 8; `practice_limit` 1; `max_queue_depth` 1000; `max_bytes` 20 000 000; `scorer_version` `blast-radius-1`; `submission_kind` repo; `final` null; `final_count` null; `locked_at` null; `baseline_score` 1614.1; `direction` lower.
5. `at` is the time of the team's best submission (INFERRED: the label is not documented; it changes only when the score improves, e.g. ND 146.3 → 144.9 with `at` 09:45:04).
6. The leaderboard page (SN-1) shows Blast Radius top 5 as 67 131.5 · 1212 136.1 · fortnite pirate token 138.1 · ND 144.9 · Flare 151.5 and "228 teams". This matches SN-3/SN-4 (CROSS-VERIFIED across two official pages).

## 3. Top 10 at 10:16:24 (VERIFIED)

| Rank | Team (public handle) | Practice score (s) | Best-score time `at` | Gap to #1 |
| --- | --- | --- | --- | --- |
| 1 | 67 | 131.5 | 09:26:55 | — |
| 2 | 1212 | 136.1 | 08:12:28 | 4.6 s |
| 3 | fortnite pirate token | 138.1 | 07:28:57 | 6.6 s |
| 4 | ND | 144.9 | 09:45:04 | 13.4 s |
| 5 | Flare | 151.5 | 08:36:15 | 20.0 s |
| 6 | azing | 151.8 | 08:18:24 | 20.3 s |
| 7 | Slightly Desaturated Orange | 152.2 | 07:23:01 | 20.7 s |
| 8 | SophiaOmri | 153.7 | 02:43:58 | 22.2 s |
| 9 | today is yesterday's tomorrow | 154.9 | 08:25:47 | 23.4 s |
| 10 | Steve WK | 158.0 | 09:35:26 | 26.5 s |

Handles are chosen by teams. The homepage says handles keep names private. A handle is not an identity (see 06).

## 4. Change between SN-3 (10:14:24) and SN-5 (10:20:27) (VERIFIED)

- `team_count` 228 → **230** (+2 teams in ~6 min).
- Top-50 scores and `at` values: **no change** in ~6 minutes.
- The fleet total in the status header went 1,667 → 1,669 teams and 4,086 → 4,133 scored runs (all tracks).

Earlier movement seen in this session (VERIFIED by my own repeated reads, lower time precision): ND 146.3 (~09:37) → 144.9 (09:45:04). Team "What the hack" 336.6 (~10:02, P02 read) → 307.5 (10:16).

Older state (LOW confidence, undated): a search-engine cache of the leaderboard page showed "77 teams" with ND 172.0, fortnite 179.8, Larp 181.8, Vaathi 186.2, Tark305 188.5. It is evidence that the top moved from about 172 s to 131.5 s while the field tripled. It cannot be dated, so no rate is derived from it (UNKNOWN timing).

## 5. What this snapshot is not

- It is a **practice** board on hidden practice commits (≈40, ESTIMATE from P02). It is not the final ranking (`final` is null).
- It shows the best practice score per team. It does not show miss counts, CPU seconds, how many submissions each team made, or which commit is chosen for the final.
- 228 teams is the board count at 10:16:24. Whether teams with only rejected submissions, or registered teams that never submitted, appear on it is UNKNOWN (INFERRED: they do not, since every row has a score). The status header's 1,667 teams is the all-track registration total, not a Blast Radius count.
