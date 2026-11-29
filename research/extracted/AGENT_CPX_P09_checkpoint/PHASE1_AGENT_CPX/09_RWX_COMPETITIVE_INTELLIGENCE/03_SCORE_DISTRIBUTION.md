# 03 — Score distribution (practice board, 10:16:24 UTC)

Population: **n = 228**, i.e. every team visible on the [track page](https://www.joinbuilders.org/buildathon/tracks/blast-radius) at 10:16:24 UTC (snapshot SN-4). It is the full board population at that moment, not a sample. Statistics are reproducible with `tools/score_stats.py` (output: `snapshots/score_stats_output_20261121T1016Z.txt`). The board grew to 230 by 10:20:27, so every statistic is a point-in-time value.

## 1. Summary statistics (VERIFIED computation on VERIFIED data)

| Statistic | Value (s) |
| --- | --- |
| Best (min) | 131.5 |
| Q1 | 187.1 |
| Median | 224.4 |
| Mean | 435.7 |
| Q3 | 484.2 |
| IQR | 297.1 |
| Standard deviation | 522.9 |
| Max | 4594.3 |
| Baseline (official) | 1614.1 |
| Median of teams at or under baseline | 221.9 |

The mean is about twice the median. The distribution is heavily right-skewed (a long tail of entries with misses or run-all behaviour). Use the median and quantiles, not the mean.

## 2. Position vs baseline

| Group | Teams |
| --- | --- |
| Below baseline (better) | 220 |
| Equal to baseline (1614.1: Team Biscuit, TURINGMACHINE) | 2 |
| Above baseline (worse) | 6 |

The best entry is 91.85 % below baseline.

## 3. Order statistics (rank → score)

| Rank | 3 | 5 | 10 | 20 | 25 | 50 | 100 | 150 | 200 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Score (s) | 138.1 | 151.5 | 158.0 | 169.2 | 174.5 | 185.6 | 210.5 | 311.7 | 773.4 |

Teams at or under 160 s: 11. Under 170 s: 20. Under 200 s: 79.

## 4. Density near the top

| Band from best (131.5) | Teams |
| --- | --- |
| within 1 s | 1 |
| within 2 s | 1 |
| within 5 s | 2 |
| within 10 s | 3 |
| within 1 % (≤132.8) | 1 |
| within 5 % (≤138.1) | 2 |
| within 10 % (≤144.7) | 3 |
| within 20 % (≤157.8) | 9 |
| within 50 % (≤197.2) | 72 |

The top is sparse (3 teams under 140 s) and the field is dense from about 150 s onward. That matches the P02 model: the 2 s worker charge and a handful of very heavy tests (`test_execute_tpcds` ≈ 21.5 s) set a hard floor, and the hard part is the last 10–20 s.

## 5. Histogram

| Band (s) | <140 | 140–150 | 150–160 | 160–170 | 170–180 | 180–190 | 190–200 | 200–225 | 225–250 | 250–300 | 300–400 | 400–600 | 600–1000 | 1000–1614 | =1614.1 | >1614.1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Teams | 3 | 1 | 7 | 9 | 18 | 26 | 15 | 36 | 12 | 19 | 15 | 28 | 18 | 13 | 2 | 6 |

Interpretation (INFERRED): one miss on ≈40 practice commits adds 300 s, i.e. +7.5 s per commit on average. The 300–1000 band (61 teams) is consistent with one to three misses on top of a 150–250 s selector. That is an inference: miss counts are not on the board.

## 6. Ties

Equal-score groups (14 groups) include 1472.8 ×3 (Klevelina, kolenka, 我是奶龍), 184.8 ×3 (AT, Solo dodo, Mustikas), 1614.1 ×2 (the two baseline-equal teams), and eleven pairs. On the practice board, equal scores rank by the earlier submission (official [tie rule](https://www.joinbuilders.org/buildathon/tracks/blast-radius) in the embedded JSON). The **final's 1-second tie band does not apply to practice**.

## 7. Coverage disclosure

- Timestamps (`at`) are available for the top 50 only. Any time-based statistic is about the top 50, not the population.
- The register records the best practice score only. Submissions per team, misses and CPU are not observable (UNKNOWN).
- Teams that only ever had rejected submissions may not be on the board (UNKNOWN), so "228" may undercount active teams.
