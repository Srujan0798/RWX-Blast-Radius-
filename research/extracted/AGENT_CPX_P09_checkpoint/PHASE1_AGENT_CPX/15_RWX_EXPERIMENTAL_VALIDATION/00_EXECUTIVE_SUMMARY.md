# 00 — P09 Executive Summary: Proof-of-Work, Benchmark Engineering & Experimental Validation
Agent CPX · P09 v1.0 · 2026-11-21 · RWX — BLAST RADIUS (track selection final)

**What P09 is:**
- an experiment architecture that could prove the P08 design wrong, plus four small Phase 1 probes run on our own code;
- **not** a claim that the architecture works.

Every Phase 2 experiment is **PLANNED**. The kit was read as data and **not executed** (P02 boundary; UE-16). The leaderboard was not re-read in P09. The last reading in the dossier is 2026-11-21T12:53:21Z (E-P7-0).

## Verified in P09 (own code, sandbox; reproducible commands in each evidence JSON)
| ID | Result |
| --- | --- |
| **E-P9-1 baseline** | **Starter re-implementation** (LPT, k = 3) on the 30 samples: 40.349 s per commit, **1,210.470 s simulated, 0 misses**; stdout 259,440 B. **Run-all with a k-sweep** (k = 4): 36.817 s per commit. **Oracle** (exactly the failing tests): 94.351 s; 12/30 commits fail nothing. **Brief correction:** the official 1,614.1 s is the **practice** baseline (≈ 40 × 40.349 s), not the 30 samples (HYPOTHESIS about the practice batch size). |
| **E-P9-2 scorer** | 41 adversarial stdout cases: ref_scorer agrees with the SCORING.md text on all 40 decidable cases. Duration rounding agrees on all 1,620 tests. A static read of `score.py` found one real difference: integer literals > 4,300 digits (score.py `wrong_shape`, ref_scorer `not_json`) → fix in Phase 2. The diff run against `score.py` itself is PLANNED. |
| **E-P9-3 scheduling** | On 1,230 selection sets (the oracle sets + 1,200 random test-file families), **LPT + k-sweep reached the lower bound on every set**, so it is optimal on them. It matched brute force on 114 small sets. A fixed k = 8 was never optimal; k = 1 was optimal for 194/200 single-file sets. The starter's fixed k = 3 costs 0.36–3.46 s more per commit. Packer CPU 0.04–2.9 ms per set (sandbox). |
| **E-P9-4 hash seed** | Under `python -I`, `PYTHONHASHSEED=0` is ignored. str-set iteration order changed in 5/5 runs; int-set order did not. → **Output order must come from explicit sorting** (D-71). Re-run on the image's 3.13 is DT-02. |

## Errata to earlier protocols (originals preserved; recorded in DECISIONS)
- **D-65:** P08 19 reused X-10. The experiment "total vs starter" is now **X-16**; P07 X-10 is unchanged.
- **UE-06:** its default detector ("`lru_cache`/`cache` decorators") finds nothing, because sqlglot @ eb11aec has **0** such uses. The shuffled coverage pass X-07 is the real detector.
- **D-66:** "no empty workers" is **not** an official rule (the scorer drops them). It is product hygiene.

## The methodology in one table
| Stage | File | What could prove us wrong |
| --- | --- | --- |
| A baseline | 01 | the S30 number from `make sample` ≠ 1,210.470 s → our cost model is wrong |
| B I/O | 02 | any B1–B4 case rejected by `score.py` |
| C correctness | 03 | any miss on SYN-held; ranking is M first, then the official total (D-68) |
| D safety | 04 | a DY scenario with a miss; strata with n < 30 cannot narrow below L1 (D-69) |
| E comparison | 05 | the primary not better than CTRL-1 with a CI (X-16) |
| F ablation | 06 | a component that does not pay for itself (D-70) |
| G scheduling | 07 | M8 above the lower bound on real candidate sets |
| H profiling | 08 | CPU over 0.2 s + 0.025 s × N on **native x86** |
| I generalization | 09 | misses in any of 16 change-category strata; lookup-table scan findings |
| J determinism | 10 | > 1 stdout hash over 5 runs |
| K adversarial | 11 | any of AD-01..AD-26 failing its acceptance test |
| L gates | 12 | AG1–AG7, with measurable criteria |

**Supporting files:** priority queue 13, ledger schema 14, decision rules 15, runbook 16.

## The honest constraint
Labelling mutants needs full-suite runs, about 103 s each in the P05 sandbox.
- **n = 448** held mutants (the X-01 target) would take ≈ 3.2 h at 4 parallel processes, which does not fit beside P0.
- The realistic target is **n ≈ 100–200**. That gives a rule-of-three bound of ≤ 1.5–3% miss rate, not "safe" (R-65, 13).
- XC-lite therefore stays OFF by default.

## §20 acceptance checklist
| Criterion | Where | Status |
| --- | --- | --- |
| baseline reproduction specified | 01; E-P9-1 | done (own-code reproduction VERIFIED; kit run PLANNED) |
| official scoring represented accurately | 01, 03 §2, 07 §1; E-P9-2 | done; one edge-case difference recorded |
| I/O correctness covered | 02 (45 cases), 11 | done |
| test-selection safety covered | 03, 04, ER-8..ER-12 | done |
| worker scheduling evaluated independently | 07; E-P9-3 | done |
| CPU and memory profiling planned | 08 | done |
| fair comparison of architectures | 05, 06 §1, ER-2..ER-4 | done |
| ablations defined | 06 (AB-01..AB-14) | done |
| generalization defined | 09 (GC-01..16, GN-01..07) | done |
| adversarial cases documented | 11 (AD-01..26) | done; AD-26 is open (UE-17) |
| gates measurable | 12 | done |
| executable locally in Phase 2 | 16 §3 | yes, except authoritative CPU timing, which needs a native x86 host (R-67) |
