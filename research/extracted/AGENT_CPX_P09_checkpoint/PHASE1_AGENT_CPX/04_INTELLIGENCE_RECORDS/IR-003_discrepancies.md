# IR-003 Discrepancies between the protocol summaries and the official pages — VERIFIED FACT

| Topic | Protocol summary | Official page | Effect |
| --- | --- | --- | --- |
| Blast Radius workers | "up to eight test workers" | the cost includes **+2 s per worker**; idle parallelism is not free | worker count is an optimisation variable |
| Blast Radius CPU | not mentioned | container CPU seconds are **added to the score**; running tests at runtime is allowed and charged | runtime verification is a legal but priced strategy |
| Blast Radius final | "includes unseen commits" | unseen commits "**including kinds of change not in practice**"; top ≥5 re-run 5×; ties within 1 s go to the earliest submission | robustness and submission timing both matter |
| Shopping final | "three-minute final execution limit" | any final run over 3 min means **no final score**; ~3× practice data; top 10 retimed 7× | hard cliff, not a penalty |
| Shopping scoring | — | practice times vary up to ~20% across machines | small practice gaps are noise |
| Mech practice | "practice against coordinated house bots" | 15 house bots act as one squad, share vision and hunt you weakest-first | practice ≠ final opponents |
| Mech final | "final against other qualified bots" | top 32 practice → 16-match qualifier → top 16 → 64-match series; practice score only gates entry | practice board is a filter, not a ranking |
| All | Machina excluded | still listed as a live track | none (team choice) |
