# RWX Blast Radius — Competitive Intelligence Executive Summary (P03)

**Protocol:** P03 — RWX Competitive Intelligence & Leaderboard Reverse Engineering
**Agent:** NAMAZU_RESEARCH_01
**Status:** COMPLETE
**Date:** 2026-11-21 ~04:15 UTC
**Time Remaining:** ~30 hours 45 minutes until cutoff (Sun 11:00 AM EST)

---

## Key Competitive Findings

### 1. Leaderboard Snapshot (Live, ~04:15 UTC)
- **Total teams:** 218 (up from 195 at last check)
- **Visible entries:** 50 (baseline + 49 scored teams)
- **Best score:** 136.1s (team "01 1212")
- **Second best:** 138.1s (team "02 fortnite pirate token")
- **Top 5 spread:** 15.4 seconds (136.1s to 151.5s)
- **Top 3 spread:** 10.2 seconds
- **Baseline:** 1,614.1s (not ranked)
- **Teams below baseline:** 49 of 50 visible (all except baseline)

### 2. Score Distribution (from 50 visible entries)
- **Mean:** 200.2s
- **Median:** 175.8s
- **Std dev:** 202.4s (inflated by baseline outlier)
- **Q1:** 162.4s
- **Q3:** 181.4s
- **IQR:** 19.0s
- **P10:** 151.8s
- **P90:** 185.1s
- **Improvement over baseline:** 91.6% (best score)

### 3. Competitive Compression at the Top
- Only **2 teams** within 5% of the best score
- Only **3 teams** within 10% of the best score
- Only **13 teams** within 20% of the best score
- The top 10 are separated by 23.1 seconds
- The field is NOT saturated — there is meaningful differentiation room

### 4. Score Clustering Analysis
- **Elite tier (< 155s):** 9 teams — the true first-place contenders
- **Competitive tier (155s–175s):** 17 teams — within striking distance
- **Also-ran tier (> 175s):** 23 teams — unlikely to challenge for first

### 5. Critical Insight: Best Score Changed Hands
The best score was previously 138.1s (fortnite pirate token). It is now **136.1s** (team "1212"). The leaderboard is actively improving. The competition is live and evolving.

### 6. Submission Dynamics
- **Submission rate:** 1 per hour per team
- **Queue depth:** 0 (no waiting)
- **Scoring time:** ~1–2 minutes per run (from status page receipts)
- **Time remaining:** ~30 hours = maximum ~30 submissions per team if they started at kickoff
- **Actual realistic remaining submissions:** 10–20 per team (accounting for sleep, development time)

### 7. Competitive Gap Analysis
| Target | Score | Gap from Best | Requirements |
|---|---|---|---|
| Baseline-beating | < 1,614s | — | Run fewer than all tests |
| Competitive | < 175s | +39s | Good static analysis, few misses |
| Leading | < 155s | +19s | Strong multi-layer analysis, zero misses |
| First-place challenging | < 140s | +4s | Excellent analysis + optimal scheduling |
| First-place winning | <= 136.1s | 0s | Best-in-class selector + zero misses + low CPU |

### 8. Strategic Opportunities (Ranked)
1. **Multi-layer static analysis fusion** (import + coverage + call graph) — highest impact, moderate risk
2. **Worker scheduling optimization** — 2–10s potential improvement, low risk
3. **Risk-stratified conservative selection** — 5–15s potential, medium risk
4. **CPU minimization** — 5–20s potential, low risk
5. **Build-time coverage optimization** — 10–30s potential, medium risk

### 9. Red-Team Warning
The strongest argument against our expected approach: the leading scores (136–138s) may already represent near-optimal test selection with zero misses. The remaining gap to first place may require not just better static analysis but also lower CPU consumption and more aggressive worker optimization. However, the 15.4-second top-5 spread confirms there is still meaningful room for improvement.

### 10. Final Evaluation Risk
The final uses unseen commit types. A selector that overfits to the visible score distribution (e.g., tuning thresholds based on sample commit patterns) may deteriorate on unseen changes. The top entries will be rescored 5x on an idle machine, correcting for lucky runs. Consistent generalizable performance matters more than one lucky practice score.
