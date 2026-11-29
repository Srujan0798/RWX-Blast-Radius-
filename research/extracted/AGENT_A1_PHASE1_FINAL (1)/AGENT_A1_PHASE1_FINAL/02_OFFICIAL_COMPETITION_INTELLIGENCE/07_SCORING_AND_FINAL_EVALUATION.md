# Scoring and Final Evaluation

**Evidence Type:** [VERIFIED FACT]
**Sources:** SRC-002, SRC-003, SRC-004, SRC-005
**Date:** 2026-11-21

---

## Blast Radius — Scoring and Final Evaluation

### Scoring Formula
```
per_commit = busiest_worker_test_seconds + (2 * num_workers) + (300 * missed)
total = sum(per_commit) + CPU_seconds
```

### Scoring Runs
- 3 runs per submission
- Middle total counts
- Rounded to 0.1 seconds

### What You Receive After Scoring
- Total simulated seconds
- CPU seconds
- Number of commits missed
- **Never** which specific tests failed or which commits missed

### Final Evaluation
- Unseen commits (including types not in practice)
- About 1.5x as many commits as sample set
- Runtime cap: 4.5 minutes (vs 3 minutes in practice)
- Top 5 entries rescored: 5 runs each, one at a time on one idle machine
- Middle total replaces first score

### Tie-Breaking
- Equal scores: earlier submission ranks first
- Final special rule: scores at most 1 second behind the best count as equal; those entries rank by submission time

---

## Shopping Sessions — Scoring and Final Evaluation

### Scoring Formula
Container runtime in seconds, lower is better.

### Scoring Runs
- One run on hidden practice data (~20M events)
- If runtime < 20 seconds: timed 3 times, median counts
- Otherwise: timed once

### Correctness
- **Binary:** Wrong table scores nothing (0)
- 36 edge-case fixtures for local validation
- Hidden runs show: exit code, memory status, counts of missing/extra/differing rows
- Hidden runs do NOT show: logs, actual data values

### Final Evaluation
- ~60M new events (made after submissions close)
- 3 runs, each capped at 3 minutes
- If any run exceeds 3 minutes → **no final score**
- Otherwise: score = median of 3 runs
- Top 10 fastest entries retimed 7 times alone on one idle machine
- That median replaces first score

### Time Variability Warning
"Practice times can vary by up to about 20% across scoring machines, so small gaps on the practice board are not meaningful." [VERIFIED FACT]

### Tie-Breaking
Earlier submission wins a tie.

---

## Mech Royale — Scoring and Final Evaluation

### Scoring Formula
```
match_points = 16 - place
score = mean(match_points) across all matches played
```

### Placement Rules
- Last mech alive = 1st place (15 points)
- First to die = 16th place (0 points)
- Same-tick deaths share a placement
- Clock runs out: survivors ranked by HP

### Practice Evaluation
- 48 matches against 15 house bots
- House bots: 4 easy, 4 medium, 4 hard, 3 expert
- House bots act as one squad (share vision, never fight each other, hunt player)
- Practice seeds: private and fixed all event
- Bot never sees the seed; slot and spawn vary each match

### Final Qualifying
- Top 32 teams from practice board
- 16 matches each (16-mech free-for-alls)
- Against other qualifiers on NEW seeds

### Final Series
- Top 16 by qualifying mean advance
- 64-match series (16-mech free-for-alls)
- On NEW seeds
- Last 4 matches played live at venue (count same)
- Series mean alone decides finalist rankings

### Tie-Breaking
Earlier submission wins all ties.

### Match Count Flexibility
"Organizers may adjust match counts before the final starts, never after."

### Non-Finalist Ranking
- Non-finalists rank below finalists
- Eliminated qualifiers ranked by qualifying score
- Others in practice-board order (shown as negative scores)
- Standings hidden until last match ends

### Scorer Version
builders-3
