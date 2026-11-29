# 09 — PRACTICE SCORE VS FINAL EVALUATION: RISKS AND MECHANICS

P03 FILE 09 | AGENT A1 | 2026-11-21 | Sources: S002/S005/S021 (official), S016/S019 (platform) | Classes: VERIFIED rules; INFERRED/HYPOTHESIS strategy readings

## The official two-stage structure (VERIFIED)

| Aspect | Practice (now) | Final (after 2026-11-22T16:00Z) |
| --- | --- | --- |
| Board | Public practice leaderboard, one row per team, best current score | Final board per tie-rule ordering; **first place wins $5,000** |
| Commits | 30 sample commits (public, with answers in the starter) | **Unseen commits, ~1.5x as many**; "kinds of change not in practice" possible |
| Runs | 3 runs per submission, middle counts | **5 runs**, entries run **one at a time on an idle machine**, middle result replaces the initial result |
| Selection | Board shows best score automatically | **Your final entry is the submission you pick, or your best-scoring one if you don't pick** (homepage rules, S021) |
| Verification | Automatic | "Organizers verify the top results before announcing them" (S021); track page: top entries are compared, you may be asked to explain yours (S002 L45) |
| Ties | Equal scores rank earlier-submission first | Same, PLUS: scores at most 1 s behind the best count as EQUAL to it; those rank by submission time earliest-first; remaining entries group the same way from the next best |

## Answers to the protocol's eight questions

1. **How representative are practice scores of the final?** Structurally strong (same metric, same repo, same scorer version `blast-radius-1`), statistically noisy (3 vs 5 runs; middle-of), and distributionally shifted (~1.5x commits; unseen change kinds; idle machine removes worker contention noise — practice p95 305 s includes build contention).
2. **How much does generalization matter?** Decisively. The score delta between top teams (4.6 s between 1st and 2nd) is smaller than plausible drift from a single unseen commit class. A solution tuned to the 30 sample commits' change-kind mix (16 code / 8 fixture / 3 multi / 3 comment) can be systematically wrong on unseen kinds.
3. **Why could a very strong practice score deteriorate?** (a) Overfit rules keyed to sample specifics (exact file names, exact fixtures); (b) recall holes on change kinds absent from the sample — one miss = +300 s, i.e., ~2.3x a 131 s score; (c) CPU regressions on larger batches (~1.5x commits ⇒ ~1.5x decision CPU); (d) runtime budget: final has 4.5 min vs 3 min for a bigger batch; (e) middle-of-5 on an idle machine reduces variance, exposing real (not lucky) performance.
4. **Impact of nondeterministic CPU usage?** Charged per microsecond, 3-run median damps it; but GC pauses, import caches, and map-load variance still move totals by seconds. Public teams already scale measured CPU to recorded seconds; the same hygiene applies to the decision path.
5. **Why avoid overfitting the 30 sample commits?** They are the PUBLIC training set — every team optimizes on them, so practice-board position is a weak signal of final skill; and the organizers explicitly add unseen kinds. Shrapnel's held-out-mutant validation (S022) shows the frontier teams test generalization, not just sample score.
6. **How to validate robustness before selecting the final submission?** (INFERRED protocol for P09): local scorer on sample + (i) synthetic unseen-kind patches (AST-level mutations beyond the sample distribution: docstring moves, dialect additions, fixture renames, import reshuffles, decorator changes, class-attribute moves); (ii) CPU headroom measurement on a 45-commit synthetic batch; (iii) worst-of-N not middle-of-N as the selection criterion for the final pick; (iv) an audit-ready derivation chain for every baked constant (R-012).
7. **Tie-rule implications:** a score ≤1 s behind the best is EQUAL in the final. Practically: the 1-s band converts score-chasing into timing strategy — an equal-quality entry submitted EARLIER ranks ahead. `at` timestamps on the board are submission-scoring timestamps; earlier timestamps win ties. Do not confuse a 0.5 s score advantage (within band ⇒ tie ⇒ earlier wins) with a real advantage.
8. **Selected-commit requirement:** the final entry is the one you PICK, defaulting to best-scoring. So a team's practice best is not automatically its final entry — a deliberately chosen more conservative submission (higher expected generalization) can be selected instead. This makes the final a decision problem, not just an optimization problem.

## Risk register for the final (consolidated)

| Risk | Mechanism | Severity | Mitigation (P09+ owners) |
| --- | --- | --- | --- |
| Unseen-kind miss | +300 s per offending commit | Fatal (one miss ≈ rank collapse) | synthetic-kind validation; conservative fallbacks; probes (R-008) |
| Overfit rules | Sample-specific keys break | High | rule generality audit; no hardcoded sample identifiers |
| CPU blow-up on 1.5x batch | decision CPU × 45 commits | Medium | CPU budget ≤ ~2 s/run; streaming maps |
| Runtime timeout | 4.5 min for bigger batch | Medium | decision path < 2 min measured on synthetic batch |
| Middle-of-5 exposure | luck removed | Medium | optimize worst-case, not median |
| Tie-band loss | equal+1 s ranked by time | Medium | submit defensible score EARLY; keep an improvement pipeline for later, keep the early timestamp entry selectable |
| Audit/DQ | top entries compared; same-repo rule (later DQ'd); banned-table boundary | High for winners | derivation-chain documentation; P10 red-team (R-012); never reuse another repo's artifacts |
| Score-replacement misunderstanding | board shows best, not last | Low | always know which submission your `at` timestamp belongs to |

## Bottom line

Practice rank ≠ final rank. The final rewards: (1) recall robustness on unseen change kinds, (2) CPU and runtime thrift at 1.5x scale, (3) worst-case stability over 5 idle-machine runs, (4) early submission within the tie band, and (5) an audit-clean derivation story. A team at 131.5 s practice with sample-overfit rules can lose to a team at 140 s with proven generalization — the final's +300 s asymmetry makes recall the whole game.
