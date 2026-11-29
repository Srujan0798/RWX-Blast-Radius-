# 10 — Scoring Optimisation Against the Official Formula (P07 v1.0)

Source of truth: SCORING.md (S-003), re-fetched 2026-11-21T12:53:10Z. It is byte-identical to the P02 snapshot, and its rules were quoted in 01 §1.

## 0. Discrepancy recorded (P07 rule: "if previous summaries differ from the official document, record it")
The P07 brief says "30 sample commits. Baseline 1,614.1." The 1,614.1 s baseline belongs to the **practice batch of about 40 commits** (40 × 40.349 s, P02 08/02). It is not the 30 samples: 30 × 40.349 = 1,210.5 s.
Authoritative rule used here: the official text and the kit. Everything else in the P07 constraint list matches the official text.

## 1. Decomposition
\[ \text{Total} = \sum_{c} \big(\max_w L_{c,w} + 2k_c\big) + 300\,M + \text{CPU}_{\text{container}} \]
The selector is one process per batch (all commits' lines go to one stdout, in any order, VF), so interpreter start-up is paid once per batch.

Each commit falls into one of four classes:
| Class | Ideal answer | Ideal cost | Typical waste |
| --- | --- | --- | --- |
| harmless (no failing test) | `[]` | 0 | 2 s + L if any worker is emitted |
| breaking, light failures | the one worker containing F | 2 + L(F) ≈ 2.0–2.6 s (samples) | extra tests (ms), or an extra worker (2 s) |
| breaking, heavy failure (tpcds/tpch in F) | the worker with the heavy test | 2 + d_heavy (e.g. 25.454 s on two samples) | none if exact |
| unclassifiable | fallback | ≤ 36.817 s | up to 34 s over the oracle |

## 2. Sample reference points (EV on the 30 samples; NOT the practice or final batch)
| Quantity | Value | Source |
| --- | --- | --- |
| Oracle simulated, 30 samples | 94.351 s | E-P7-2 |
| Harmless commits | 12/30 (3 AST-identical Python-only, 9 code edits) | E-P7-2 |
| Breaking commits | 18/30; failing-set size mostly 1, max 37 | E-P7-2 |
| Heavy tests in F | tpcds 2 commits, tpch 1, max_nodes 0, generator_memory 0 | E-P7-2 |
| Run-all every commit | 30 × 36.817 = 1,104.5 s | E-P7-1 |

## 3. Lever ranking (exact arithmetic, E-P7-4)
1. **Misses**: 300 s each. One miss equals ≈146 harmless commits answered `[]` instead of 2.05 s.
2. **`[]` on harmless commits**: 2 + L each. With the sample mix extrapolated to 60 final commits (an assumption), that is ≈ 24 harmless commits × ≈2.05 s ≈ 49 s.
3. **Heavy-test leakage**: up to +28.8 s per commit (`test_max_nodes`) when a coverage-selected heavy test does not actually fail.
4. **Fallback rate**: each fallback ≈ +34 s over a light oracle.
5. **CPU**: 1:1. 0.1 s/commit × 60 = 6 s, which is six times the 1 s final tie band.
6. **Worker count**: k = 1 for T ≤ 4 s. A wrong k costs 2 s each time.

## 4. Leaderboard context (VF snapshot, 2026-11-21T12:53:21Z, E-P7-0)
#1 "67" 130.8; #2 136.1; #3 138.1; #4 144.9; #5 145.6. In the visible top 50: 3 entries < 140, 5 < 150, 15 < 160.

Budget inference (TI, conditional on "practice batch resembles the samples", UN-P7-01):
- Sample-rate oracle for 40 commits ≈ 94.351/30 × 40 ≈ 125.8 s.
- The leader's 130.8 then leaves ≈ 5 s for *all* of: CPU, over-selection and extra workers. That is ≈ 0.125 s/commit.
- A design that pays 2.05 s on each harmless code edit (≈ 9/30 × 40 = 12 commits → ≈ +24.6 s) would land near ≈150 under the same assumption, around rank 5–15 of the snapshot.
- **Therefore (TI): under the sample-resemblance assumption, first place needs (i) zero misses, (ii) `[]` on most harmless *code* edits, and (iii) total CPU on the order of ≤ 0.1 s/commit.**
- The assumption may be false: the practice batch may contain different kinds. This is the most important open quantity (X-09 cannot measure it directly; only our own leaderboard submissions can).

## 5. Implications for execute-to-certify (H)
- Measured sandbox overhead 0.173–0.482 s/commit (E-P7-3). Applied to every commit, that is 7–19 s per 40 commits, which is larger than the ≈5 s budget above. **H must be selective and cheaper than the measured prototype.**
  - Run XC only when S_h = ∅ (no heavy candidate) and Σd(S_c) is small. Otherwise there is nothing to gain.
  - Amortise: one pre-imported parent per batch; fork per commit; re-import in the child only the reverse-dependency closure of the changed modules (file 14 N-4). For dialect-layer edits (15/35 changed files on the samples, E-P7-2) that closure is small. For core modules it is the whole package (≈0.121 s).
  - Net gain per harmless commit ≈ 2 + L − o − r. Net loss per breaking commit ≈ o + r. Break-even harmless share = (o + r − ΔL)/(2 + L − ΔL) (E-P7-4: 9.6% at o = 0.173 s).
- False-pass risk: one false `[]` costs 300 s, which equals ≈146 correct certifications at ≈2.05 s. A false-pass rate must be ≪ 0.68%. Demonstrating < 0.667% at 95% needs ≥ 448 zero-false-pass certifications (exact Clopper–Pearson, P05 09 §3). X-01 is sized accordingly.

## 6. Heavy-test economics
| Test | d (s) | Drop worthwhile iff P(fail) < | Sample failures |
| --- | --- | --- | --- |
| test_max_nodes | 28.817 | 9.6% | 0/30 |
| test_execute_tpcds | 21.454 | 7.2% | 2/30 |
| test_generator_memory | 6.686 | 2.2% | 0/30 (flaky, R-38) |
| test_execute_tpch | 3.863 | 1.3% | 1/30 |
| test_optimized_tpch | 3.537 | 1.2% | — |

Policy (AH): never drop a heavy test that has T2 evidence (exact coverage of the changed lines). For precision, give heavy tests *finer* evidence (arc/branch coverage, plus argument-level traces for the giant inputs) rather than gambling (file 14 N-2). The sample rates are not used as probabilities: 30 commits are far too few, and that would edge toward P3.

## 7. CPU engineering targets (AH, all to be measured in X-04/X-08)
- One process per batch.
- No `import sqlglot` in the main selector process unless XC runs. Maps in a compact binary (array/bitset) format, lazily loaded per changed file.
- Emit with `json.dumps(separators=(",",":"))`.
- Target: < 30 ms total selector CPU per batch, excluding XC.

## 8. Output validation (algorithm R)
Each line must be exactly one JSON object with `commit` (str) and `workers` (list of lists of ints). Requirements: no duplicate numbers; ≤ 8 non-empty workers; numbers must be valid test numbers (skipped tests have no number, VF); one line per commit id; trailing newline handling per the official rules. The validator runs before print. On failure, emit a one-worker run-all line for that commit.
