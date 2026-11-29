# 11 — Red-team report

Target of the attack: the assumption that improving our practice score leads to first place, and our current expected approach. That approach (from P01/P02 decisions D-07..D-13) is a deterministic static selector: a build-time per-test coverage map of the pinned commit, AST no-op detection, a fallback ladder, "fill to max load" packing, no shipped mutation tables or trained models, and an early final pick.

## The questions

**1. Could the leading scores reflect unstable or overfitted solutions?**
Yes, and it cannot be excluded for anyone. Practice is ≈40 commits (ESTIMATE). Zero misses there bounds the true per-commit miss rate only to ≈ 7.5 % (rule of three). Public teams report clean samples followed by hidden misses (06 §4). The leaders' approaches are UNKNOWN. They may be robust or tuned to practice feedback. **Answer: possible, unmeasurable from outside (UNKNOWN).**

**2. Are the visible scores representative?**
Of the board, yes: 228/228 rows were collected (VERIFIED). Of the final, no. Practice scores reflect best-ever practice runs, and the final uses the chosen commit on different, larger, more varied commits. Teams also hold back: the chat mentions submitting just before the deadline (PUBLICLY DOCUMENTED). **The board shows current practice bests, not final strength.**

**3. Are there teams with unpublished or hidden competitive advantages?**
Probably. No repo is linked to any top-5 team (06 §2). Only ≤ ~51 % of teams surface in repo search. Team 67 leads three tracks at once (VERIFIED for the handle), which hints at strong tooling or skill. The "fable" chat question is not evidence. **Treat the top 5 as unknown and at least as strong as the best public design (INFERRED, deliberately conservative).**

**4. Is the sample set sufficiently representative?**
No. 30 commits, 4 change kinds (code/fixture/multi/comment, P02), 12 of 30 break nothing. The final adds "kinds of change not in practice" (VERIFIED). In the two comparable public cases, per-commit cost moved 0.8×–1.3× from sample to practice. Two teams went from clean samples to practice misses (06 §4). **Sample results are a smoke test, not a validation set.**

**5. Could more sophisticated graph analysis actually improve the final score?**
Partly. Pure static call graphs (F) over-approximate in Python and only 7 % of public entries use them. Symbol/attribute read-site analysis (E) is the refinement with documented gains (12.7 → 2.9 s on one commit, self-claim). Slicing (G) is unproven here. **Expect gains in seconds from E. Expect no gain from F/G unless experiments show it (O-4, E-P3-4).** A more complex analysis also adds new failure modes, i.e. misses.

**6. Could the development agent infrastructure consume more time than it saves?**
Yes, and this is the most practical risk. About 29.7 h remain (05 §5). The P01/P02 programme spends protocol time on documentation. Teams at 131–160 s already have working maps and harnesses. Every hour spent on agent orchestration instead of the map builder, the corpus labeller and the validator is an hour of practice feedback lost (1 per hour). **Hard limit recommended: product-critical path first; the infrastructure stays outside the shipped image (V2 rule) and is kept minimal (D-14).**

**7. Could aggressive test selection produce 300-second penalties?**
Yes. That is the dominant failure mode on the public board: 82 of 228 teams are ≥ 300 s, consistent with at least one miss or run-all (INFERRED). One final miss costs more than the whole top-10 practice spread ×10. **Every exclusion needs P(needed) < Δ/300 (08 §2).**

**8. Could conservative selection still achieve a competitive result?**
Yes, at the top-50 level. Conservative entries cluster at 170–225 s with zero misses (deduction: < 300 s ⇒ 0 misses). With free-capacity insurance (O-2), conservative costs less than it seems. At final scale, a zero-miss 260 s entry beats any one-miss entry (≥ ≈ 497 s, 08 §4). **But conservative alone is unlikely to win first place if a top team is both precise and robust (HYPOTHESIS).** First place needs both.

**9. What would make an apparent first-place strategy fail on unseen changes?**
Concretely, for a coverage-map selector:
- new or moved lines that no baseline test executed (coverage has no row for them);
- class-body / module-constant / enum edits read far away (documented misses: `Dialects` enum, `tsql.py` attribute → `test_simplify`);
- renames, deletions, new files, test/conftest/setup edits (path keys break);
- spawn-pool workers whose coverage was not attributed (`test_optimizer`, `test_executor`);
- fixture/data-file edits read by name;
- performance-only edits that hit an unknown labelling timeout (R-09);
- nondeterminism under a slower machine (budgets, ordering).
Each one is cheap on practice (rare) and fatal in the final (300 s).

**10. Does improving the practice score guarantee victory?**
No. The practice board carries no prize and `final` is null. The final reranks on unseen commits with a 1 s tie band that rewards early submission. A practice-score gain bought by narrower selection can *raise* the expected final score.

## Strongest argument against our current expected approach

> **"A static, deterministic, no-mutation-table coverage selector is exactly what the median public entry already ships. It cannot win first place. At best it ties for robustness with dozens of teams and loses on precision to teams that verify dynamically at score time."**

The argument in full:
1. 87 % of public READMEs describe coverage maps and 96 % packing (07). Our design is the consensus design, so its expected rank is the consensus rank (≈ 170–225 s practice, #30–#110).
2. The official rules explicitly allow running sqlglot's tests while deciding (paid in CPU). A team that applies the patch and runs bounded probes can (a) prove heavy tests unnecessary and (b) catch blind-spot failures that no static map sees. The top public design that does this claims ≈ 106 s locally. D-13 ("no clock budgets") rules out the very technique that addresses both precision and unseen-kind robustness.
3. D-08 forbids shipping mutation-derived tables. It is a defensible compliance choice, but it does not limit offline validation. Competitors use mutation harnesses heavily for validation. If we under-invest in the corpus because of D-08, we lose the only proxy for the final.
4. An early final pick (D-12) only helps inside a 1 s band. If our entry is not within 1 s of first, early submission is worth nothing.

What survives the attack (INFERRED):
- The no-miss priority is right (arithmetic, not opinion).
- D-08 should be clarified, not dropped: **offline mutation validation is allowed and required; only shipping mutation-outcome tables is excluded** (D-15).
- D-13 should be refined, not abandoned: allow **bounded, include-on-timeout** dynamic verification as a Phase 2 experiment (O-3, E-P3-3). Adopt it only if the selection stays identical over 5 runs under `--cpus 2` (D-17).
- The packer and free-capacity insurance (O-2) are cheap and dominant. Keep them.

## Residual uncertainty

This red-team report rests on public self-claims by competitors (PUBLICLY DOCUMENTED, unverified). None of them was reproduced. The top-5 designs are UNKNOWN. The final mix is UNKNOWN. The approach critique is an argument for Phase 2 experiments, not a measured result.
