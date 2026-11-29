# 04 — COMPETITIVE GAP ANALYSIS AND PERFORMANCE TARGET SCENARIOS

P03 FILE 04 | AGENT A1 | 2026-11-21 | Sources: S018 (full board), S022 (public repos) | Classes: VERIFIED numbers, INFERRED/HYPOTHESIS scenarios

## The engineering gap, quantified

Baseline (official board row): 1,614.1 s. Best observed (2026-11-21T09:26Z): **131.5 s** — a **91.85% reduction**.

| Reference point | Score (s) | vs baseline | vs best | Who is there |
| --- | --- | --- | --- | --- |
| Baseline | 1,614.1 | 0% | +1128% | starter; 1 team exactly, 6 above |
| Q1 of population | 187.3 | −88.4% | +42.4% | 25th percentile team |
| Top-50 boundary | 186.0 | −88.5% | +41.4% | documented public architecture |
| Top-20 boundary | 173.1 | −89.3% | +31.7% | |
| Top-5 boundary | 151.5 | −90.6% | +15.2% | |
| Podium (3rd) | 138.1 | −91.4% | +5.0% | |
| Best | 131.5 | −91.85% | 0% | `67` |
| shrapnel published local result | 113.9 | −92.9% | −13.4% | NOT container-verified, non-default config (S022) |
| shrapnel public target | <100 | −93.8% | −24.0% | declared target, HYPOTHESIS |

What the top 131.5 s implies (INFERRED, see file 08): near-total avoidance of the 300 s miss penalty, near-total no-op detection on no-op commits, statement-level selection, sub-second decision CPU, and good worker packing of the few large tests. It does NOT imply anything exotic: the documented public architecture can plausibly reach the 150–170 band (several teams did with public READMEs); the leaders are executing the same class of solution with more aggressive precision and lower waste.

## Where improvements are slowing (or not)

- Frontier-best sequence (verified endpoint timestamps): 149.7 (fortnite pirate token, pre-06:18Z) → 146.3 (ND, 06:18Z) → 138.1 (fortnite again, 07:28Z) → 136.1 (1212, 08:12Z) → 131.5 (67, 09:26Z). Improvement of best: −10.0% in the 3.1 h to 09:26Z, and the leader changed hands four times. Still moving; not converged. (P01's "best 149.7" missed ND's row — extraction gap, corrected here.)
- Cluster formation: top-3 within 6.6 s; 9 teams within 20%. The 150–175 band has 32 teams and is where convergence is fastest (mobility table in file 03).

## Performance-target scenarios

Each scenario lists: relevance, what must improve, evidence, and the hypothetical residue.

### T1 — Baseline-beating (≤ 1,614.1 s)
Relevance: floor; 218/225 already beat it, so it has no competitive value. Must improve: anything better than naive full-suite-on-3-workers. Evidence: population stats. Hypothetical: none. A1 verdict: not a target, a sanity gate.

### T2 — Competitive / top-quartile (≤ 187.3 s)
Relevance: clears Q1 and the top-50 boundary; a defensible first submission. Must improve: no-op detection (comment/whitespace/AST-identical edits), statement-level line coverage, fixture mapping, worker-count search. Evidence: multiple PUBLIC repos document exactly this architecture at 164–216 s (Undertaker 164.5, Anthony Teti 175.5, Kieran Brennan 197.0, crypto-kidz 205.2 — S022); shrapnel container-verified 166.3 with 0 misses. Hypothetical: whether the same architecture reaches it under unseen commits.

### T3 — Top-10 / podium-adjacent (≤ 158.0 s)
Relevance: top-10 practice board = plausible top-5 final invitation. Must improve: per-branch/operand-level maps, dynamic pruning probes that run cheap candidates and drop passing ones, decision CPU ≤ ~1 s, near-optimal worker packing of the ≥1 s tests (14 tests hold 76.2% of suite seconds). Evidence: shrapnel documents comparison-relation analysis and probe budgets (local 115.9); Undertaker/Kieran/crypto-kidz document runtime probes. Hypothetical: exact unseen-commit miss behavior of aggressive pruning.

### T4 — Leading-score matching (131.5–138.1 band)
Relevance: entering the tie-relevant zone of the current frontier. Must improve: all of T3 plus zero-waste CPU, sub-0.5 s decision time, and likely per-dialect/per-fixture fine maps. Evidence: the score is on the board (VERIFIED); the leader's method is UNKNOWN. Hypothetical: this scenario assumes the frontier stops moving — it has not (see mobility).

### T5 — First-place challenging (beat the FINAL frontier, target practice ≤ ~125 s)
Relevance: the only target that matters for the prize; the final frontier will be lower than today's (frontier moved −12% in 2.4 h). Must improve: T3 + generalization to unseen change kinds (final has ~1.5x commits, unseen kinds, 5 runs, idle machine) + tie-rule awareness (earliest submission wins ties; within-1-s band ranks by submission time). Evidence: extrapolated frontier trend (INFERRED); shrapnel's non-default local 113.9 s shows the architecture has documented headroom below today's best (PUBLICLY DOCUMENTED, not independently verified). Hypothetical: both the extrapolated frontier and the transferability of shrapnel's local numbers.

### T6 — Exceptional (< 100 s)
Relevance: shrapnel's declared target; would be decisive if real and generalizing. Evidence: shrapnel's local table (115.9/113.9 with relations+probe budget) is the only public datapoint below today's best. Hypothetical: container-verified status, unseen-commit recall, CPU accounting. Risk: pushing below ~110 plausibly starts trading recall for speed; one 300 s penalty erases ~20–30 s of savings. A1 assessment: treat as upside option, not as plan of record.

## Bottom line

- To WIN, plan against a final frontier around **125–135 s** (frontier trend + tie band), not against 131.5.
- The engineering distance from the documented public architecture (165–190 s) to the frontier is dominated by: (1) zero no-op waste, (2) probe-based recall-verified pruning, (3) CPU thrift, (4) packing quality on the 14 heavy tests. Each is measurable locally before any submission.
- Score advantage and tie-breaking advantage are different assets: an equal score submitted EARLIER outranks a later one (file 09). Landing a defensible ~150 s submission hours before optimizing below 140 is strictly better than arriving late at 131.5.
