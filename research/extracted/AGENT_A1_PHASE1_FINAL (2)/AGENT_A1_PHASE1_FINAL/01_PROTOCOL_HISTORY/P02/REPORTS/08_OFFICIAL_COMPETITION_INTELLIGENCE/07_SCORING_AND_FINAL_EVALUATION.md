# Scoring and final evaluation — exact comparison

## RWX — Blast Radius

- **Score:** lower simulated CI seconds.
- **Per-commit cost:** integer-ms busiest worker load + 2s per active worker. Empty worker lists mean 0.
- **Miss:** if at least one failing test is omitted, add 300s once for that commit.
- **Run total:** all commit costs + 300s × misses + process CPU seconds (user + system, all processes).
- **Submission score:** middle of 3 valid runs, rounded to 0.1s (halves up).
- **Baseline:** 1,614.1s; scorer `blast-radius-1`.
- **Practice feedback:** simulated seconds, CPU seconds, missed commit count; not raw output or identity of misses.
- **Final:** unseen changes, including new change types; ~1.5× commits, 4.5min cap; at least top 5 rerun 5 times on same set, serially on one idle machine, median replaces first final result.
- **Tie:** equal scores earlier submission. In final, within 1s of best is considered tied; submit order determines ordering inside a tie group.

## Shopping Sessions

- **Score:** lower container run time, start to exit.
- **Baseline:** 172.00s (PySpark local-mode starter); scorer `shopping-sessions-4`.
- **Development gate:** public 1M-event data must pass exact comparison; at most 3min. Fails stop submission and provide row differences/logs.
- **Practice:** hidden ~20M events. Max run time is 2× baseline and never >5min. If first run under 20s, it is run 3 times and median used; otherwise one run. Repeats share first run time limit; cut-off repeat counts full limit. Machine-to-machine time may vary ~20%, so small leaderboard gaps are not meaningful.
- **Final:** approximately 60M new events after cutoff; 3 runs, each max 3min. Any single over 3min => no final score. Median is initial final score. At least top 10 fastest entries retimed 7 times alone on one idle machine, median replaces original.
- **Tie:** earlier submission.
- **Target guidance:** under about 60s on practice, providing headroom for 3× final data.

## Mech Royale

- **Score:** higher mean placement points, each match `16 - place`; win = 15, first death = 0; same-tick deaths share place; timeout survivors ranked by HP.
- **Baseline:** 1.15; scorer `builders-3`.
- **Conformance:** schema, response timing, tick echo, newest queued observation, debug caps and clean end. Not a simulation.
- **Practice:** 48 matches against 15 coordinated house bots. Fixed private practice seeds; slot and spawn vary. Scoreboard ranks each team best score. 4 submissions/hour.
- **Final:** selected/best practice submission locks. Top 32 play 16-match qualifying on new seeds. Top 16 enter a shared 64-match 16-mech series on new seeds; last 4 matches are live and count equally. Finalist rank determined by series mean; earlier submission breaks tie.
- **Failure:** build/check failure rejects; after match starts, a crashed/nonresponsive bot stays in as sitting target and is scored.

## Cross-track caution

There is no common unit for these metrics. A 0.5-second Shopping Sessions time, a 150-second RWX cost and a 5-point Mech placement average cannot be compared directly. Competitive comparison must be normalized within each track, then analyzed separately in P03/P07/P09.
