# P03 — Official RWX Leaderboard Snapshot

**Retrieved:** 2026-11-21 15:02 Asia/Kolkata (web snapshot; source status last-updated time displayed as 04:26:37 AM ET)  
**Leaderboard:** https://www.joinbuilders.org/buildathon/leaderboard  
**Track detail:** https://www.joinbuilders.org/buildathon/tracks/blast-radius

## Coverage and interpretation

- Official track page text states **218 teams**.
- The accessible rendered detail excerpt contains **50 score-bearing entries** (displayed identifiers `01`–`50`) plus the baseline row.
- The extracted rows are not arranged in numerical-score order. The separate overview preview also displays a sequence whose scores are not sorted. Therefore, no rank is inferred from source-row order.
- `02_COMPLETE_SCORE_REGISTER.csv` preserves source row order and adds an independently computed score order and shared rank intervals for tied scores.
- The public page's extracted text does not expose a verifiable per-team submission timestamp or full 218-row export. Do not infer tie-order from the display identifiers.

## Best visible scores after independent sorting

1. **1212** (ID 01) — 136.1 s
2. **fortnite pirate token** (ID 02) — 138.1 s
3. **ND** (ID 03) — 146.3 s
4. **67** (ID 04) — 151.4 s
5. **Flare** (ID 05) — 151.5 s
6. **azing** (ID 06) — 151.8 s
7. **Slightly Desaturated Orange** (ID 07) — 152.2 s
8. **SophiaOmri** (ID 08) — 153.7 s
9. **today is yesterday's tomorrow** (ID 09) — 154.9 s
10. **Steve WK** (ID 10) — 159.2 s

## Baseline

The official baseline is **1,614.1 s** (run all tests split across three workers). The best visible score improves on this by **1478.0 s**, or **91.57%**. This is a comparison to the official baseline, not proof that the best current practice score will win the unseen final.

## Snapshot caveats

- Team count is a track population count; score rows and scored runs are separate concepts.
- A team's displayed practice score is not its submission count.
- The site status metrics are global or track operational counters, not unique team totals.
- Practice score data does not reveal how many commits were missed or how much CPU time each other team used.
- The practice board is not the prize result; final scoring uses unseen commits.
