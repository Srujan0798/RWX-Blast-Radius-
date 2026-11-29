# Scoring & Final Evaluation Mechanics (`SRC-01`–`SRC-04`)

- **Blast Radius (`blast-radius-1`):** `busiest_worker + 2*workers + 300*misses + cpu_s`. Final rescored on unseen commits; top 5+ get 5 idle runs; `<=1.0 s` ties break by earliest submission.
- **Shopping Sessions (`shopping-sessions-4`):** Wall-clock container runtime (start to exit). Any wrong row = 0. Final runs 3x on ~60M events (3m cap); top 10+ get 7 idle runs.
- **Mech Royale (`builders-3`):** `mean(16 - place)`. Practice: 48 matches vs 15 house bots. Final: top 32 play 16-match qualifier; top 16 play 64-match FFA series (last 4 live).
