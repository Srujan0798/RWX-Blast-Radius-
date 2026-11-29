# RWX Blast Radius — Submission Activity Analysis

**Evidence Type:** [VERIFIED]
**Sources:** https://www.joinbuilders.org/buildathon/status (SRC-018, fetched 2026-11-21 ~04:15 UTC), https://www.joinbuilders.org/buildathon/tracks/blast-radius (SRC-002)
**Date:** 2026-11-21

---

## 1. Official Submission Rules

| Parameter | Value | Source |
|---|---|---|
| Submission rate | 1 per hour per team | SRC-002 |
| Rate adjustment | Organizers may raise limit if queue stays short | SRC-002 |
| Submission content | Public GitHub repo URL + commit to score | SRC-002 |
| Queue behavior | One entry per team at a time (including waiting) | SRC-001 |
| Rejected submissions | Count toward hourly limit | SRC-001 |

---

## 2. Live Status Page Data (Blast Radius)

From the status page (fetched ~04:15 UTC):

**Note:** The status page shows aggregate track data but does not break down by individual track for all metrics. The Blast Radius-specific data available:

### From Latest Runs (receipts)
Recent Blast Radius runs from the status page:
- BB-8C6EC6AF: Blast Radius — scoring, wait 312 ms, at 02:31:49
- BB-A1976AF1: Blast Radius — scored, wait 413 ms, run 2m 25s, at 02:31:09
- BB-E382682A: Blast Radius — scored, wait 44 ms, run 1m 08s, at 02:30:32
- BB-BF4A51A8: Blast Radius — scored, wait 598 ms, run 1m 02s, at 02:30:00
- BB-5C2BDE56: Blast Radius — building, wait 121 ms, at 02:30:01

### Scoring Time Observations
- Build time: ~2 minutes (from "building" to "scored")
- Scoring run time: ~1–2.5 minutes
- Wait time: < 1 second (queue is essentially empty)

---

## 3. Queue Analysis

### Overall System Status
- Workers online: 62
- Workers busy: 15/62 (24%)
- Queue depth: 0
- Waiting: 0

### Track-Level Activity (from status page)

| Track | Workers | Queue | Scored (last hour) | Rejected | Failed |
|---|---|---|---|---|---|
| Mech Royale | 4/24 | 0/1000 | 226 | 3 | 0 |
| Shopping Sessions | 4/14 | 0/1000 | 98 | 16 | 0 |
| CAD De-ID | 5/16 | 0/1000 | 19 | 0 | 0 |
| Blast Radius | 2/8 | 0/1000 | 85 | 1 | 0 |

### Blast Radius Specific
- Workers allocated: 2 out of 8 slots
- Queue: 0 (no waiting submissions)
- Scored in last hour: 85 runs
- Rejected in last hour: 1
- Failed in last hour: 0

**Interpretation:** The Blast Radius queue is healthy. Submissions are being processed quickly with minimal wait times. The low rejection rate (1/86 = 1.2%) suggests most submissions are technically valid.

---

## 4. Submission Frequency Estimation

### Theoretical Maximum
- Competition duration: ~42 hours (Nov 20 6 PM to Nov 22 11 AM EST)
- At 1 per hour: maximum 42 submissions per team

### Realistic Maximum
Accounting for:
- Sleep (8 hours/night × 2 nights = 16 hours): -16 submissions
- Development time between submissions: ~30 min average = effectively 1 per 1.5 hours
- Initial setup time: ~4 hours

**Realistic estimate:** 15–25 submissions per active team over the competition.

### Current Activity Level
With 85 scored runs in the last hour across 218 teams:
- Average: 85/218 = 0.39 submissions per team per hour
- At this rate, a team submitting continuously would make ~16 submissions over 42 hours
- This suggests most teams are submitting at or below the maximum rate

---

## 5. Time Remaining Analysis

**Current time:** ~04:15 UTC, Nov 21, 2026 (Saturday)
**Cutoff:** 16:00 UTC, Nov 22, 2026 (Sunday)
**Time remaining:** ~35 hours 45 minutes

### Remaining Submission Opportunities
- At 1 per hour: ~35 more submissions possible
- Realistically (accounting for sleep Sunday night): ~25–30 more submissions
- For a team that started at kickoff: likely 20–25 total submissions by cutoff

### Strategic Implications
1. **Plenty of time remains** — 35+ hours is significant for iterative improvement
2. **Late Sunday submissions** will have tie-breaking disadvantage if scores are close
3. **Early Sunday morning** (UTC) may be optimal: less competition for workers, fresh code after Saturday development

---

## 6. Score History and Replacement

### Official Rules
- "Your best score stays" [SRC-002]
- The leaderboard shows each team's best practice score
- Rejected submissions "never change your best score" [SRC-002]
- "Only the final counts. The practice board carries no prize." [SRC-002]

### Implications
- Teams can submit freely without risk of lowering their best score
- Rejected submissions are "free" attempts (except they count toward the hourly limit)
- The practice board is a record of each team's best attempt, not their latest

---

## 7. Submission Timing Strategy

### Tie-Breaking Advantage
"Equal scores rank the earlier submission first." [SRC-002]
"In the final, a score at most 1 second behind the best counts as equal to it: those entries rank by when each was submitted, earliest first." [SRC-002]

**Implication:** An earlier submission with the same (or within 1s) score wins over a later one.

### Optimal Submission Strategy
1. **Submit early and often** — secure tie-breaking advantage
2. **Submit conservative solutions first** — ensure a valid working score is on the board
3. **Iterate aggressively** — use the full 1/hour rate
4. **Final submission selection** — pick the best-scoring commit (or manually select one) before cutoff

### Risk: Late Development Rush
Teams that wait until the last few hours to submit their best solution risk:
- Build failures (no time to fix)
- Queue delays (if many teams submit simultaneously)
- Missing the cutoff

---

## 8. Rejection Analysis

### Blast Radius Rejection Rate
- Last hour: 1 rejected out of 86 total runs (1.2%)
- This is very low compared to Shopping Sessions (16/114 = 14.0%)

**Possible reasons for Blast Radius rejections:**
1. Invalid output format (most likely)
2. Timeout (3-minute batch limit exceeded)
3. Memory limit exceeded (4 GB)
4. Build failure (10-minute build limit exceeded)

**Implication:** Blast Radius submissions are more likely to be technically valid than Shopping Sessions submissions. The main failure mode is algorithmic (misses) rather than technical (crashes).

---

## 9. Platform Capacity

### Worker Allocation
- Total workers: 62
- Blast Radius workers: 2/8 slots (25% utilization)
- This suggests Blast Radius is not worker-constrained

### Scoring Throughput
- 85 scored runs/hour for Blast Radius
- At ~1.5 minutes per run: 85 × 1.5 = 127.5 worker-minutes/hour
- With 2 workers: 2 × 60 = 120 worker-minutes/hour capacity
- Utilization: 127.5/120 = 106% (slightly over capacity, but queue remains at 0)

**Interpretation:** The platform is handling Blast Radius submissions at near capacity but without queue buildup. This may change as the competition progresses and more teams submit.
