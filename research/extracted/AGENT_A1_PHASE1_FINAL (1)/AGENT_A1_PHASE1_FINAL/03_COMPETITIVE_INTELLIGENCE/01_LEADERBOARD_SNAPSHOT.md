# RWX Blast Radius — Leaderboard Snapshot

**Evidence Type:** [VERIFIED]
**Source:** https://www.joinbuilders.org/buildathon/leaderboard (fetched 2026-11-21 ~04:15 UTC)
**Status:** Live leaderboard, partial visibility (50 entries of 218 teams)

---

## 1. Competition Metadata

| Parameter | Value |
|---|---|
| Track | RWX — Blast Radius |
| Prize | $5,000 |
| Total teams | 218 |
| Visible entries | 50 (baseline + 49 scored teams) |
| Baseline score | 1,614.1 seconds |
| Scorer version | blast-radius-1 |
| Metric | Simulated CI seconds (lower is better) |
| Time remaining | ~30 hours 45 minutes |

## 2. Top 20 Scores (Sorted by Score)

| Rank | Team | Score (s) | Gap from Best | Gap from Previous | Improvement over Baseline |
|---|---|---|---|---|---|
| 1 | 01 1212 | 136.1 | — | — | 91.6% |
| 2 | 02 fortnite pirate token | 138.1 | +2.0 | +2.0 | 91.4% |
| 3 | 03 ND | 146.3 | +10.2 | +8.2 | 90.9% |
| 4 | 04 67 | 151.4 | +15.3 | +5.1 | 90.6% |
| 5 | 05 Flare | 151.5 | +15.4 | +0.1 | 90.6% |
| 6 | 06 azing | 151.8 | +15.7 | +0.3 | 90.6% |
| 7 | 07 Slightly Desaturated Orange | 152.2 | +16.1 | +0.4 | 90.6% |
| 8 | 08 SophiaOmri | 153.7 | +17.6 | +1.5 | 90.5% |
| 9 | 09 today is yesterday's tomorrow | 154.9 | +18.8 | +1.2 | 90.4% |
| 10 | 10 Steve WK | 159.2 | +23.1 | +4.3 | 90.1% |
| 11 | 11 VibDiv | 160.4 | +24.3 | +1.2 | 90.1% |
| 12 | 12 Unlimited PTO | 160.7 | +24.6 | +0.3 | 90.0% |
| 13 | 13 Trust the Process | 162.4 | +26.3 | +1.7 | 89.9% |
| 14 | 14 Undertaker | 164.5 | +28.4 | +2.1 | 89.8% |
| 15 | 15 Larp | 165.5 | +29.4 | +1.0 | 89.7% |
| 16 | 16 LSU_i_Bosna_Najbolja | 167.9 | +31.8 | +2.4 | 89.6% |
| 17 | 17 who dey | 168.6 | +32.5 | +0.7 | 89.6% |
| 18 | 18 Advanced | 172.2 | +36.1 | +3.6 | 89.3% |
| 19 | 19 JstD | 172.5 | +36.4 | +0.3 | 89.3% |
| 20 | 20 hillclimbers | 174.4 | +38.3 | +1.9 | 89.2% |

## 3. Score Distribution (All 49 Scored Teams)

| Statistic | Value (seconds) |
|---|---|
| Best | 136.1 |
| Worst (visible) | 186.6 |
| Mean | 200.2 |
| Median | 175.8 |
| Std Dev | 202.4 |
| Q1 | 162.4 |
| Q3 | 181.4 |
| IQR | 19.0 |
| P10 | 151.8 |
| P90 | 185.1 |

## 4. Tier Analysis

### Elite Tier (< 155s): 9 teams
These are the genuine first-place contenders. Any team in this tier could win with a strong final run and favorable tie-breaking.

### Competitive Tier (155s–175s): 17 teams
Teams within ~40 seconds of the best score. With further optimization, some could break into the elite tier.

### Also-Ran Tier (> 175s): 23 teams
Unlikely to challenge for first place barring a major breakthrough or top-tier failures.

## 5. Important Observations

### Observation 1: The Best Score Improved
Previously (earlier P02 fetch): best was 138.1s (fortnite pirate token).
Current: best is 136.1s (team "1212").
**Implication:** The leaderboard is actively improving. Teams are still finding optimizations.

### Observation 2: Team "67" Is Competitive Across Tracks
Team "67" is ranked #4 in Blast Radius (151.4s) and is also a top contender in Shopping Sessions (0.48s). This demonstrates that elite teams can compete effectively across multiple tracks.

### Observation 3: Top 5 Is Tight but Not Saturated
Top 5 gap = 15.4s. This is meaningful but not extreme. In contrast, Shopping Sessions has a 0.16s top-5 gap (saturated field). Blast Radius still has differentiation room.

### Observation 4: Score Compression Below 155s
9 teams below 155s, then a 4.3s gap to #10 (159.2s). There is a natural clustering at the top.

### Observation 5: 49 of 50 Visible Teams Beat Baseline
Only the baseline itself (1,614.1s) is above the starter score. Every scored team has found some optimization over "run all tests."

## 6. Data Limitations

- Only 50 of 218 teams are visible on the leaderboard page
- The visible sample may be biased toward higher-performing teams (leaderboards often show top entries first)
- Team identifiers are partially anonymized (some show names, some show handles)
- No submission timestamps are visible
- No score history or iteration count is visible
- The baseline is displayed separately and is not a competing team
