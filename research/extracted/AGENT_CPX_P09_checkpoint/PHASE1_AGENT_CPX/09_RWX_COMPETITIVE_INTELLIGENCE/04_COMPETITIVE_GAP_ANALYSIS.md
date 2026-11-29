# 04 — Competitive gap analysis

Data: register `02_COMPLETE_SCORE_REGISTER.csv` (board at 10:16:24 UTC, n = 228). Per-commit figures divide by **40 practice commits**. That count is an ESTIMATE from P02: the official baseline 1614.1 s ÷ 40.349 s per commit (starter run-all on 3 workers, computed from the sample `tests.json`) = 40.003. It is not stated officially.

## 1. Gaps at the top (VERIFIED scores, ESTIMATED per-commit)

| Pair | Gap (s) | Per commit (s, ÷40) | Equivalent to |
| --- | --- | --- | --- |
| #1 67 vs #2 1212 | 4.6 | 0.115 | 2.3 extra workers over the whole batch, or 1.5 % of one miss |
| #1 vs #3 | 6.6 | 0.165 | 3.3 workers |
| #1 vs #4 ND | 13.4 | 0.335 | 6.7 workers |
| #1 vs #10 Steve WK | 26.5 | 0.66 | about one avoidable `test_execute_tpcds` (≈21.5 s) plus 2–3 workers |
| #1 vs #20 (169.2) | 37.7 | 0.94 | — |
| #1 vs #50 (185.6) | 54.1 | 1.35 | — |
| #1 vs median (224.4) | 92.9 | 2.32 | — |

Reading: the whole top 10 is separated by less than one miss (300 s ≫ 26.5 s). The board is a contest of selection precision **at zero misses**. It is not a contest of avoiding misses, because the teams with misses are already far below the top (INFERRED; misses are not shown).

## 2. Gap to the theoretical floor (ESTIMATE)

- The sample oracle (exactly the failing tests, best packing, 2 s per used worker, no CPU) is **94.351 s / 30 commits = 3.145 s per commit** (P02 `tools/oracle_check.py`, reproducible).
- If practice commits resemble the sample, the practice oracle is ≈ 40 × 3.145 ≈ **126 s plus CPU** (ESTIMATE, P02).
- The leader at 131.5 s would then be ≈ 5 s above the oracle. That would imply zero practice misses and almost no wasted selection (INFERRED, conditional on the estimate).
- Alternative (HYPOTHESIS): the practice mix is easier or harder than the sample. Then the oracle is different and the leader's margin is unknown. **I cannot distinguish these cases from public data.**

Public competitor READMEs support the "practice is harder than sample" side. Teams that report both numbers show board scores 1.7×–17× above their own sample scores (see 06 §4). That is PUBLICLY DOCUMENTED self-reporting, not verified.

## 3. Where a new entrant would land (scenario table)

| Scenario | Practice target | Evidence class | Basis |
| --- | --- | --- | --- |
| Baseline-beating | < 1614.1 s | VERIFIED achievable | 220 of 228 teams did it |
| Competitive (top 50) | ≤ 185.6 s | VERIFIED achievable | 50 teams did it; median ≈ 4.6 s/commit |
| Top 10 | ≤ 158.0 s | VERIFIED achievable | 10 teams did it |
| Leader-matching (practice) | ≤ 131.5 s | VERIFIED achieved by one team; reproducibility for us is a HYPOTHESIS | if the oracle estimate holds, this needs near-zero waste |
| First-place-challenging (final) | 0 misses on ≈60 unseen commits and overhead per commit ≤ the leader's, submitted early enough to win a ≤1 s tie | HYPOTHESIS | final set and other teams' final picks are unknown |
| Exceptional | within ≈ 1 s per 60 commits of the final oracle with 0 misses | HYPOTHESIS, likely infeasible | below the oracle is impossible by definition; near-oracle on unseen change kinds is unproven by anyone |

None of these is a promise. "Achievable" means "someone on the board achieved it", not "we will".

## 4. Gap structure that matters for strategy

1. **Practice gaps are small in seconds and large in rank.** 4.6 s separates #1 and #2. 54 s separates #1 and #50.
2. **Final gaps will be dominated by misses.** Final ≈ 1.5 × practice commits ("about 1.5×", S-004) and "kinds of change not in practice" (S-002). One final miss (+300 s) moves a team from first to outside the top 50 at practice-like spreads. This is ARITHMETIC on VERIFIED rules.
3. **The tie band compresses the top.** In the final, scores within 1 s of the best are equal and rank by earliest submission. At a final total around 190–200 s (ESTIMATE: leader's 3.29 s/commit × 60), 1 s ≈ 0.5 % (see 08 §5).

## 5. Are improvements slowing? (limited evidence)

- Undated cached state: 77 teams, best 172.0 s (ND). A public README at 91 teams: best 168.9 s. Now 230 teams, best 131.5 s (VERIFIED now; the earlier points are LOW confidence, undated).
- The current leader's best is from 09:26:55, ≥ 53 minutes without a new record at 10:20 (VERIFIED). Top-50 records per hour: 7 (07 h), 10 (08 h), 9 (09 h) (VERIFIED, top 50 only).
- **Conclusion: UNKNOWN.** The data cannot separate "slowing" from "teams waiting to submit near the deadline" (chat, 06 §5). A repeated snapshot series in later protocols could measure it.

## 6. Clusters and outliers

- No exceptional low outlier: the top 3 are spread over 6.6 s. 67 leads #2 by 4.6 s, which is 3.4 %.
- The dense core is 170–225 s (95 teams). That is the "coverage map + fallback + packing" level (INFERRED from 07).
- High outliers above baseline: 6 teams, up to 4594.3 s (DeepBlue). Several misses or broken runs (INFERRED).
- What further gains need (INFERRED from 08): at the top, mostly selection precision on the heavy tests and hub-file edits (≈ 0.1–0.7 s per commit), little from packing, almost nothing from CPU (most public entries report < 1 s).
