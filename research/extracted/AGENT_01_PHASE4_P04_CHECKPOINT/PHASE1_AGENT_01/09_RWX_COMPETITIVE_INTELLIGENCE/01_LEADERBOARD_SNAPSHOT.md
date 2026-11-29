# 01 — LEADERBOARD SNAPSHOT (timestamped)

**Source:** `https://www.joinbuilders.org/buildathon/leaderboard` — server-rendered, no API, no pagination.
**Snapshots taken:** 2026-11-21 06:49:00 UTC, 10:30:36 UTC, and a continuous series every 120 s from 10:30 UTC (`/workspace/snapshots/`).

## 1.1 What is accessible

| Question | Answer | Class |
|---|---|---|
| Total RWX teams | **162** | VERIFIED — the official track page states the team count |
| Rows exposed for RWX | **50** | VERIFIED — the embedded payload contains exactly 50 RWX records |
| Is the full ranking public? | **No.** No pagination control, no `?page=`, and every plausible API path returns 404. The payload is rendered server-side with 50 rows per board | VERIFIED |
| Do the rows represent ranks? | **Yes — verified by independent sort.** Sorting the 50 rows by score gives **zero** mismatches against the displayed `rank` field | VERIFIED |
| Are they team identifiers? | No — the row carries `team` (a display name), `rank`, `score`, `at` (a timestamp) | VERIFIED |
| Is there a submission sequence? | No. Only a per-team timestamp `at` | VERIFIED |
| Can we see the other 112 teams? | **No** | VERIFIED |

**Discipline note (P03 §3):** every statistic below is over the **visible
sample of 50**. We do not present it as a population statistic, and we do not
claim to know the ranking of teams 51–162.

## 1.2 RWX visible board — 2026-11-21 10:30:36 UTC

| Rank | Team | Score | Δ vs #1 | Rank | Team | Score | Δ vs #1 |
|---|---|---|---|---|---|---|---|
| 1 | **67** | **131.5** | — | 26 | ERror 404 | 174.5 | +32.7 % |
| 2 | 1212 | 136.1 | +3.5 % | 27 | poteto | 174.6 | +32.8 % |
| 3 | fortnite pirate token | 138.1 | +5.0 % | 28 | Seven Duce | 175.0 | +33.1 % |
| 4 | ND | 144.9 | +10.2 % | 29 | Anthony Teti | 175.5 | +33.5 % |
| 5 | Flare | 151.5 | +15.2 % | 30 | Tark305 | 175.5 | +33.5 % |
| 6 | azing | 151.8 | +15.4 % | 31 | Overcooked | 175.6 | +33.6 % |
| 7 | Slightly Desaturated Orange | 152.2 | +15.7 % | 32 | matchaluvrs39 | 175.9 | +33.8 % |
| 8 | SophiaOmri | 153.7 | +16.9 % | 33 | geeuu | 176.9 | +34.5 % |
| 9 | today is yesterday's tomorrow | 154.9 | +17.8 % | 34 | alone | 176.9 | +34.5 % |
| 10 | Steve WK | 158.0 | +20.2 % | 35 | NP | 178.2 | +35.5 % |
| 11 | HoneyBadgers | 159.2 | +21.1 % | 36 | Ain's Team | 178.6 | +35.8 % |
| 12 | VibDiv | 160.4 | +22.0 % | 37 | Twintato | 178.7 | +35.8 % |
| 13 | Unlimited PTO | 160.7 | +22.2 % | 38 | cw18 | 179.5 | +36.5 % |
| 14 | Trust the Process | 162.3 | +23.4 % | 39 | StormGamer | 179.6 | +36.6 % |
| 15 | Undertaker | 164.5 | +25.1 % | 40 | RoboM | 180.8 | +37.5 % |
| 16 | Larp | 165.5 | +25.9 % | 41 | sparkling coffee | 180.9 | +37.6 % |
| 17 | LSU_i_Bosna_Najbolja | 167.9 | +27.7 % | 42 | W.E.C | 181.4 | +37.9 % |
| 18 | who dey | 168.6 | +28.2 % | 43 | 6767 | 182.8 | +39.0 % |
| 19 | Boilerbuild | 168.9 | +28.4 % | 44 | Green Bay Hackers | 184.1 | +40.0 % |
| 20 | claudebots | 169.2 | +28.7 % | 45 | Yuki | 184.3 | +40.2 % |
| 21 | Advanced | 172.2 | +31.0 % | 46 | BingBU | 184.4 | +40.2 % |
| 22 | JstD | 172.5 | +31.2 % | 47 | TTYJDAM | 184.7 | +40.5 % |
| 23 | NeiKos496 | 173.9 | +32.2 % | 48 | AT | 184.8 | +40.5 % |
| 24 | hillclimbers | 174.4 | +32.6 % | 49 | Solo dodo | 184.8 | +40.5 % |
| 25 | sirPeasALot | 174.5 | +32.7 % | 50 | Mustikas | 184.8 | +40.5 % |

## 1.3 The same board, four hours earlier (2026-11-21 06:49 UTC)

| Rank | Team | 06:49 | 10:30 | Δ |
|---|---|---|---|---|
| 1 | fortnite pirate token | **149.7** | 138.1 | −11.6 |
| 2 | 67 | 151.8 | **131.5** | **−20.3** |
| 3 | SophiaOmri | 153.7 | 153.7 | 0.0 |
| 4 | 1212 | 160.2 | 136.1 | **−24.1** |
| 5 | ND | 163.7 | 144.9 | −18.8 |
| 8 | Flare | 166.9 | 151.5 | −15.4 |
| 9 | Slightly Desaturated Orange | 166.9 | 152.2 | −14.7 |
| 12 | VibDiv | 165.3 | 160.4 | −4.9 |

**Rate of improvement at the front: ≈5 s per hour.** The leaders are not
plateauing. Any plan that assumes a static field is wrong within hours.

## 1.4 Other boards at 10:30 UTC (context only — RWX is our track)

| Track | #1 | #2 | #3 | visible median |
|---|---|---|---|---|
| Shopping Sessions | **67** 0.36 s | Tark305 0.55 s | Euphoria 0.58 s | — |
| Mech Royale | **azing** 5.96 | 2.3% 5.85 | kyoto-max 5.83 | — |
| CAD De-ID | **67** 760.0 | ND 632.0 | Monsters 577.0 | — |

**"67" leads three of the four boards.** Whatever they are doing, it is not
track-specific luck. This is the single most important piece of competitive
intelligence in this dossier: **our most likely final-round opponent is a team
that is strong across all tracks**, not a specialist we can out-specialise.

## 1.5 Per-team timestamps

Each row carries an `at` timestamp (the time of the team's best-scoring
submission). They are preserved in `02_COMPLETE_SCORE_REGISTER.csv`. They
matter because the final's tie rule ranks entries **within 1.0 s of the best
by submission time, earliest first** — so the timestamps are not decoration:
they are the tie-break key.
