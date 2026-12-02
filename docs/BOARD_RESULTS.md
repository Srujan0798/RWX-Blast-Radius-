# RWX Blast Radius — final board (published 22 Nov 2026)

Snapshot of the official results for the RWX - Blast Radius track, taken from the track's
public standings endpoint (`/buildathon/standings/blast-radius`) on 29 Nov 2026.

- Metric: **simulated CI seconds, lower is better**
- Scorer version: `blast-radius-1`
- Baseline to beat: **1614.1 s** (starter: run every test, split across 3 workers)
- Cutoff: 2026-11-22 16:00 UTC · Board sealed 16:13 UTC · Final published 2026-11-22 18:08 UTC
- Teams: **442** · Teams that beat the baseline: **316** · Median final score: **788.8 s**

## This team's entry

| | Rank | Score |
|---|---:|---:|
| Final board | **409 / 442** | **2657.7 s** |
| Practice board (last submission 2026-11-22 15:23 UTC) | 434 / 442 | 1473.2 s |

The submitted entry was sent at 15:23 UTC, 37 minutes before the cutoff. The final verified
selector in this repository — 99.094 s with zero missed commits — was completed at 15:51 UTC,
eight minutes before the cutoff, and therefore was never the submitted commit. The board
scores an earlier state of the engine; the archived commit has no official rank.

## Top 10 — final board

| Rank | Team | Score (s) | Practice rank | Practice score (s) |
|---:|---|---:|---:|---:|
| 1 | Aqua | 298.3 | 12 | 103.2 |
| 2 | fortnite pirate token | 318.2 | 50 | 133.0 |
| 3 | plotTwist | 322.7 | 53 | 134.4 |
| 4 | LondonNo1 | 330.1 | 29 | 122.4 |
| 5 | 67 | 330.9 | 7 | 102.5 |
| 6 | @GMUNVIS | 331.0 | 5 | 102.4 |
| 7 | crypto-kidz | 331.3 | 79 | 146.8 |
| 8 | Bingo | 335.4 | 19 | 105.6 |
| 9 | Soloing | 335.0 | 34 | 124.7 |
| 10 | Team-Xero | 337.6 | 52 | 133.3 |

Practice rank and practice score are from the same endpoint's `standings` array; the final
board is scored on unseen commits (about 1.5× as many), so final scores are not comparable to
practice scores. Practice rank 1 was `RoboM` at 99.6 s.

## How to read this against the archived engine

Three different number sets, three different commit sets:

| Number | Commit set | Value |
|---|---|---:|
| Archived engine, official sample | the 30 published sample commits | 99.094 s, 0 misses |
| Oracle floor, same sample | same 30 commits, exact failing-test selection | 94.351 s |
| Best practice board score | hidden practice commits | 99.6 s |
| Best final board score | unseen final commits | 298.3 s |

The sample is the smallest and easiest set; the hidden and final sets are larger and contain
change kinds the sample never shows. The archived engine's 99.094 s is a sample-set figure and
is not directly comparable to the board's 298.3 s or 99.6 s.

## Reproducing this snapshot

```sh
curl -s https://www.joinbuilders.org/buildathon/standings/blast-radius | python3 -m json.tool
```

`final` holds the sealed-and-published final board; `standings` holds the practice board.
