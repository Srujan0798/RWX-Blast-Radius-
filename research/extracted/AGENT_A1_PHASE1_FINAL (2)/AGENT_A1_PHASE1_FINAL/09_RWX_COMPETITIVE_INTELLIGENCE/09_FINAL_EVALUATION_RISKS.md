# P03 — Final Evaluation and Generalization Risks

## Verified final mechanics

- At cutoff, the team-selected commit is scored on unseen commits, including change kinds not represented in practice.
- The final batch is approximately 1.5× the practice batch; the page states 4.5 minutes final versus 3 minutes practice.
- At least the top five entries are scored again on the same unseen commits, five runs instead of three, one at a time on an idle machine.
- The middle of the five final totals replaces the first score for those entries.
- Only the final result awards the prize; practice leaderboard positions have no prize.
- In final ranking, scores at most one second behind the best are treated as tied and ordered by submission time; the next group is formed from the next best score in the same manner.
- The team must keep its repository public with every submitted commit until results are published. If the organizer cannot fetch or restore the entry, it scores zero.
- The final rebuilds images after cutoff; downloads are restricted to specified public registries, fixed-tag GitHub releases and pinned sqlglot commit. No address controlled by the team may be used.
- Top entries are read and teams may be asked to explain their solution. Code sharing between teams is prohibited; same repo/commit/archive across teams disqualifies the later submission.

## Risk register

| Risk | Why it matters | Early warning | Mitigation / Phase 2 check |
|---|---|---|---|
| Practice overfit | Final includes unseen changes | Sample-only rules dominate | Use structural, baseline-derived maps; stress-test change categories not seen in sample where permissible. |
| Missed failure | +300 s per commit | Any sample miss; uncertainty in candidate set | Prioritize zero misses; measure false negatives explicitly. |
| CPU overhead | All process CPU time is added | Static analysis / test execution cost climbs | Profile CPU separately; prefer build-time precomputation where allowed. |
| Worker overhead | +2 s per nonempty worker, per commit | More workers fail to reduce max load sufficiently | Compare 1–8 worker assignments using exact scorer. |
| Nondeterministic behavior | Three practice runs; five final reruns for leaders | Score variance or inconsistent outputs | Deterministic algorithm, fixed ordering, repeatable builds. |
| Final machine environment | Final uses an idle machine and rebuild | Host-specific assumptions | Conform strictly to container/OS/runtime rules; reproduce from public source. |
| Submission cadence | Initial 1/hour/team | Too few valid score cycles | Build a valid early checkpoint, submit at controlled hourly intervals; watch for changed rate limit. |
| Tie band / timestamps | Within 1 s of best ranks by submission time | Near-equal score | Aim to beat the best by more than 1 s; retain the earliest valid high-quality submission. |
| Public repository availability | Unfetchable commit scores zero | Missing commit, force-push, private repo | Keep every scored commit accessible; never rewrite away submitted commits. |
| Build-source restrictions | Final rebuild may fail | Unpinned tags or team-hosted assets | Pin permitted sources; avoid self-hosted artifacts and network dependence at runtime. |
| Rule interpretation | Top entries read; patch lookup prohibited | Precomputed per-patch results | Keep baseline maps general; document map provenance and purpose. |

## Unknowns

- Exact distribution and semantic categories of final unseen patches are not disclosed.
- Competitor final submissions and future practice scores can change before cutoff.
- No team's CPU, miss-count or worker-load decomposition is publicly exposed.
- Tie-break order cannot be determined without submission timestamps.
