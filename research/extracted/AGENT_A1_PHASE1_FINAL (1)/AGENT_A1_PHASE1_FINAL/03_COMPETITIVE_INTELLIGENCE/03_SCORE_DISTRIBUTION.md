# RWX Blast Radius — Score Distribution Analysis

**Evidence Type:** [VERIFIED] — derived from official leaderboard snapshot
**Source:** https://www.joinbuilders.org/buildathon/leaderboard (fetched 2026-11-21 ~04:15 UTC)
**Coverage:** 50 visible entries of 218 total teams (22.9% sample)
**Date:** 2026-11-21

---

## 1. Data Coverage Disclosure

The leaderboard displays 50 entries: the baseline (1,614.1s) plus 49 scored teams. With 218 total teams, **168 teams are not visible** on the public leaderboard page. The visible sample is likely biased toward higher-performing teams (leaderboards typically show top entries first).

All statistics below are computed from the visible sample only and should be interpreted with this limitation.

---

## 2. Descriptive Statistics (49 Scored Teams)

| Statistic | Value (seconds) |
|---|---|
| Count | 49 |
| Best | 136.1 |
| Worst (visible) | 186.6 |
| Range | 50.5 |
| Mean | 169.0 |
| Median | 175.5 |
| Std Dev | 12.8 |
| Variance | 163.8 |
| Q1 | 162.4 |
| Q3 | 181.4 |
| IQR | 19.0 |
| P10 | 151.8 |
| P25 (Q1) | 162.4 |
| P75 (Q3) | 181.4 |
| P90 | 185.1 |

**Note:** The mean of 169.0s excludes the baseline outlier. Including the baseline, the mean is 200.2s.

---

## 3. Distribution Shape

### Histogram Bins (approximate)

| Score Range (s) | Count | Percentage |
|---|---|---|
| 135–140 | 2 | 4.1% |
| 140–145 | 1 | 2.0% |
| 145–150 | 1 | 2.0% |
| 150–155 | 5 | 10.2% |
| 155–160 | 3 | 6.1% |
| 160–165 | 3 | 6.1% |
| 165–170 | 2 | 4.1% |
| 170–175 | 7 | 14.3% |
| 175–180 | 9 | 18.4% |
| 180–185 | 11 | 22.4% |
| 185–190 | 5 | 10.2% |

### Key Observations
1. The distribution is **left-skewed** (most teams cluster at higher scores, few at the top)
2. The **densest cluster** is 175–185s (20 teams, 40.8%)
3. The **elite cluster** (< 155s) has only 9 teams (18.4%)
4. No visible team scores below 136.1s

---

## 4. Percentile Analysis

| Percentile | Score (s) | Interpretation |
|---|---|---|
| 100th (best) | 136.1 | Current first place |
| 90th | 151.8 | Top 10% threshold |
| 75th (Q3) | 175.5 | Top quartile threshold |
| 50th (median) | 175.5 | Half of visible teams score above this |
| 25th (Q1) | 162.4 | Bottom quartile threshold |
| 10th | 151.8 | Bottom 10% of visible teams |
| 0th (worst visible) | 186.6 | Lowest visible score |

---

## 5. Improvement Over Baseline

| Metric | Value |
|---|---|
| Baseline | 1,614.1s |
| Best score | 136.1s |
| Absolute improvement | 1,478.0s |
| Percentage improvement | 91.6% |
| Median improvement | 89.1% |
| Mean improvement (excl. baseline) | 89.5% |

All visible scored teams have improved over the baseline by at least 88.4% (tigerbyte at 186.6s).

---

## 6. Competitive Density Analysis

### Within 5% of Best (<= 142.9s)
- **2 teams** (1212 at 136.1s, fortnite pirate token at 138.1s)
- These two are in a league of their own

### Within 10% of Best (<= 149.7s)
- **3 teams** (adds ND at 146.3s)
- The third-place team is 10.2s behind the leader

### Within 20% of Best (<= 163.3s)
- **13 teams**
- This is the "contender zone" — teams that could potentially challenge with a strong final run

### Within 50% of Best (<= 204.2s)
- **All 49 visible teams**
- Even the worst visible team is within 50% of the best

---

## 7. Score Clustering

### Cluster 1: Elite (< 155s) — 9 teams
136.1, 138.1, 146.3, 151.4, 151.5, 151.8, 152.2, 153.7, 154.9
- Average: 149.7s
- These are the genuine first-place contenders

### Cluster 2: Competitive (155s–170s) — 11 teams
159.2, 160.4, 160.7, 162.4, 164.5, 165.5, 167.9, 168.6, 172.2, 172.5, (one more)
- Average: ~164.5s
- Could break into elite tier with optimization

### Cluster 3: Mid-Field (170s–180s) — 16 teams
- Average: ~176.5s
- Significant gap to close to reach competitive tier

### Cluster 4: Lower (180s–187s) — 13 teams
- Average: ~183.5s
- Unlikely to challenge for first place

---

## 8. Gap Analysis

| Gap Type | Value (s) | Interpretation |
|---|---|---|
| Best to 2nd | 2.0 | Very tight at the top |
| Best to 3rd | 10.2 | Meaningful gap |
| Best to 5th | 15.4 | Top 5 is compressed |
| Best to 10th | 23.1 | Elite vs competitive tier |
| 2nd to 5th | 13.4 | Top 5 chasing the leader |
| 5th to 10th | 7.7 | Competitive tier is tight |
| 10th to 20th | 15.2 | Competitive vs mid-field |
| 20th to 30th | 3.2 | Mid-field is very compressed |
| 30th to 40th | 6.7 | Lower tier spread |
| 40th to 50th | 2.0 | Bottom is very tight |

**Key insight:** The distribution has a "long tail" at the bottom (all teams beat baseline by ~88%+) but is highly compressed at the top. The difference between #1 and #50 is only 50.5s, but the difference between #1 and #5 is 15.4s — nearly a third of the total spread.

---

## 9. Statistical Significance of the Top 5 Gap

The top 5 gap of 15.4s represents:
- **11.3%** of the best score
- **0.85%** of the baseline score
- **~3.1 standard deviations** of the visible sample

This gap is large enough to be meaningful but small enough to be closed with good engineering.

---

## 10. Limitations

1. **Sample bias:** Only 50 of 218 teams are visible. The invisible 168 teams may include additional high-performers or may be predominantly low-performers who haven't submitted or have been rejected.
2. **No score history:** We cannot see how many submissions each team made or their score trajectory.
3. **No CPU breakdown:** The leaderboard shows total score, not simulated seconds vs CPU seconds. A team with a higher total might have lower simulated seconds but higher CPU overhead.
4. **No miss count:** We cannot see how many commits each team missed. A team with a good score might have 1-2 misses that could be eliminated.
5. **Time-sensitive:** The leaderboard changes as teams submit. This snapshot is from ~04:15 UTC on Saturday; with ~30 hours remaining, scores will likely continue to improve.
