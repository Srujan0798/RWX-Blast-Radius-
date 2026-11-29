# 15 — Engineering Hypotheses (P05 v1.0)

Every item here is a **HYPOTHESIS**. None is an established result. Each has a falsification test in 16.

| ID | Hypothesis | Basis | Falsified if | Exp. |
| --- | --- | --- | --- | --- |
| H-01 | Choosing k per commit with LPT is never worse than any fixed k, and is within 1% of the lower bound on ≥ 99% of selections | B24; E-P5-5 (LPT = LB at every k for run-all) | any held-out selection where LPT(k*) + 2k* > LB(k*) + 2k* + 1% | Q3 |
| H-02 | A selector built only from line coverage (C0) misses on table/class-body edits in sqlglot | E-P5-4 (28.7% of lines unattributed) | 0 misses for C0 on ≥ 50 class-body/table edits | Q1 |
| H-03 | A static-only import map is unsafe for dialect edits unless the dialect registry is modelled | E-P5-2b (38/60 test files) | 0 misses for static-only on ≥ 50 dialect-module edits | Q1 |
| H-04 | Hybrid C3 (function coverage + checksums + shared-variable names + registry edges + add/remove rule + fixture map + fallback) has 0 misses on a blind held-out corpus | B02 safety argument; B12 design; TX-02..09 | any miss not explained by a flaky test | Q1 |
| H-05 | C3 selects fewer recorded seconds than "import-closure" (C1) by a large margin on typical edits | E-P5-4: 2.89% of tests per random line vs 9.43% per random file (file level); the import closure is coarser still | median selected seconds of C3 ≥ 0.8 × C1 | Q2 |
| H-06 | Unpruned name propagation gives no useful precision on sqlglot at either granularity; coverage gating is required | E-P5-3/3b (≈68% saturation; ratio 1.00) | a pruning-free name selector with < 30% median selected elements | Q2 |
| H-07 | Checksum-equal patches (comment/format-only) never have failing tests on sqlglot | B05/B12 checksum reasoning | any held-out checksum-equal commit with a failing test | Q2 |
| H-08 | Build-time maps recorded on 3.14 differ materially from 3.13 | E-P5-3 (`__annotate__`), interpreter-specific bytecode | identical import sets and element checksums between 3.13 and 3.14 for ≥ 99% of elements | Q4 |
| H-09 | Selector CPU (load maps + parse patch + propagate + LPT) is < 0.5 s per batch start + < 50 ms per commit on amd64 | E-P5-3 timings (sandbox), map sizes | measured CPU above these on native x86 | Q4 |
| H-10 | Slack filling adds ≥ 1 risk-ranked excluded test on ≥ 30% of commits at zero score cost | 10 §6 | slack < smallest candidate test on > 70% of commits | Q3 |
| H-11 | Some sqlglot tests are not deterministic or isolated (shared caches), creating misses independent of the selector | B12 pylint case; B25 | 0 outcome differences over 5 repeated baseline runs and 2 random orders | Q6 |
| H-12 | Prediction-based dropping (U1) cannot be certified within the event window | 09 §3 (89 zero-miss commits for 3.33%) | ≥ 89 blind held-out commits labelled AND bound < Δ/300 | Q7 |

## Combination thesis (what P05 suggests, still HYPOTHESIS)
The literature splits into:
- **safe-but-coarse** dynamic file RTS (B05, EkstaziP 7.42%);
- **cheap-but-unsafe** static RTS (B06, B08, BabelRTS 76.6% safe);
- **precise** name-based propagation that depends on dynamic gating (B12).

On sqlglot, three things combine:
1. Line coverage is already selective (E-P5-4).
2. The unsafe residue is concentrated in a few identifiable mechanisms: import-time tables, lazy dialect loading, added definitions.
3. Scheduling can be solved exactly.

So the simplest candidate is the *coverage backbone plus targeted name rules* (C3). It is not a full NameRTS port: NameRTS's file-level CF probes are replaced by per-test baseline coverage, which carries the same safety argument (B02, B12 §5) at test-ID granularity.
