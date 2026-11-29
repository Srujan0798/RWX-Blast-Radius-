# P03 — Score Distribution (50 Accessible Records)

**Scope:** 50 score-bearing records visible in the official RWX detail page excerpt. This is not a full-population summary for all 218 teams.

## Descriptive statistics

| Statistic | Value |
|---|---:|
| Visible records | 50 |
| Best visible score | 136.1 s |
| Worst visible score | 186.6 s |
| Mean | 171.63 s |
| Median | 175.75 s |
| Sample standard deviation | 13.35 s |
| First quartile (linear interpolation) | 162.925 s |
| Third quartile (linear interpolation) | 181.275 s |
| Interquartile range | 18.350 s |
| Range | 50.5 s |

Quartiles use NumPy's linear-interpolation percentile convention. Standard deviation is sample SD (n−1 denominator).

## Frequency bands

| Score interval | Count |
|---|---:|
| 136.0–149.9 s | 3 |
| 150.0–159.9 s | 7 |
| 160.0–169.9 s | 7 |
| 170.0–179.9 s | 18 |
| 180.0–189.9 s | 15 |
| **Total** | **50** |

## Relative-to-best cohorts

Visible best = 136.1 s.

| Band | Threshold | Visible records at or below threshold |
|---|---:|---:|
| Within 5% | 142.905 s | 2 |
| Within 10% | 149.710 s | 3 |
| Within 20% | 163.320 s | 13 |

All 50 visible records are below the 1,614.1 s baseline. This establishes at least 50 below-baseline score records; the remaining team population was not fully enumerated from the extracted page.

## Observations

- There are three visible scores below 150 s.
- There is a 2.0 s gap from first to second; the third is 10.2 s behind the first.
- The 170.0–179.9 s band is the largest (18/50).
- There are 15 visible scores in 180.0–189.9 s.
- Two visible teams tie at 174.5 s; two tie at 175.9 s; three tie at 184.8 s. The page does not expose submission timestamps to resolve exact-score tie ordering.

These are descriptive observations. They do not identify the underlying algorithm or explain why any team achieved its score.
