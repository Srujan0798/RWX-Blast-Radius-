# 13 — Experiment Priority Queue (§16)
Agent CPX · P09 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Ordering rules:**
- "Do not let P2 or P3 experiments delay P0 correctness."
- Inside a class, the order is by (blocks a gate) → (expected value per hour) → (cost).
- Hours are **estimates** (HYPOTHESIS) carried from the P08 task DAG where it has one.
- Time window: from the start of Phase 2 to the freeze at **2026-11-22T10:00Z**. The P08 DAG already shows a 0.5 h shortfall at a concurrency cap of 3 (R-62), so P2/P3 are expected to be cut.

**ID mapping:**
- X-01..X-15 are from P07/P08.
- **X-16** (D-65) is "total score vs starter on blind", the experiment P08 19 wrongly numbered X-10.
- The new P09 IDs are A-n (01), B*-n (02), SD/DY (04), AB (06), SG (07), PH (08), GN (09), DT (10) and AD (11).

## P0 — immediately essential (gate-blocking: AG1–AG4)
| # | Experiment | Purpose | Needs (K task) | Gate | Est. h | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | A-1..A-3: reproduce the starter's S30 number with the kit (`make sample`) and with ref_scorer | baseline + evaluator compatibility; **needs UE-16 lifted** | K00, K17 | AG3.1/3.3 | 0.5 | PLANNED (A-1 own-code part done: E-P9-1) |
| 2 | E-P9-2 corpus: ref_scorer vs `score.py` diff; fix the 4,301-digit case | evaluator compatibility | K17 | AG2.6 | 0.5 | PLANNED (spec part done) |
| 3 | B1–B4 I/O suites + AD-17/18/23–25 | output correctness and robustness | K04, K17 | AG2 | 2.0 | PLANNED |
| 4 | AG1.1–1.8: build and run under the official flags, nobody, permissions, size | runtime compliance | K02, K18 | AG1 | 1.0 | PLANNED |
| 5 | X-13: hunk applier vs `git apply` | parsing correctness | K05 | AG2.5 | 0.5 | PLANNED |
| 6 | X-06 + AD-14: T1 no false `[]` | missed-test detection (the cheapest high-risk rule) | K11 | AG4.3 | 1.0 | PLANNED |
| 7 | X-02 / GN-01 on SYN-dev then SYN-held (labels from our image, K15/K16) | missed-test detection | K15, K16, K12 | AG4.1/4.2 | 4.0 (labelling dominates: ≈ 103 s per plain full-suite run in the P05 sandbox, E-P5-4) | PLANNED |
| 8 | AD-01/02/03/07/09/11/20 fallback cases | safety fallback, part of AG4.4 | K13, K18 | AG4.4 | 1.0 | PLANNED |
| 9 | DT-01 / X-15: 5-run output hash; 90-commit stress; 2,000,000 B guard | runtime compliance + determinism | K18 | AG2.7/3.4 | 0.5 | PLANNED |
| 10 | PH-01 / X-04 + PH-05 wall on x86 | runtime compliance (CPU, deadline) | K21 | AG5.1/5.3 | 1.0 | PLANNED |

**Labelling budget (the binding constraint of P0 #7; arithmetic on a sandbox measurement, so HYPOTHESIS for the real hardware):**
\[t_{\text{label}} \approx n \times 103\,\text{s} / p\]
Here n is the number of mutants and p the number of parallel full-suite processes.
- n = 100 at p = 4 takes ≈ 43 min.
- n = 448 at p = 4 takes ≈ 3.2 h, which does not fit beside the rest of P0.
- The 03 §4 target of n = 448 for X-01 is therefore **not achievable** in the window unless measured throughput is much higher. The realistic plan is n ≈ 100–200 held mutants, stratified, with the rule-of-three bound reported honestly (03 §4: n = 100 → ≤ 2.95% miss rate at 95%).
- The labels must come from the **full** suite. Labelling only the tests our selector would choose would make the evaluation circular (R-65).
- Throughput is measured first, in **LB-01**: label 5 mutants, record the seconds per mutant on each ENV.

## P1 — high value
| # | Experiment | Purpose | Gate | Est. h | Status |
| --- | --- | --- | --- | --- | --- |
| 11 | X-05 / 05 matrix rows A–G1 on the same snapshot | architecture comparison | AG5.4 | 2.0 | PLANNED |
| 12 | SG-01..SG-07 (X-08) on real candidate sets | worker scheduling | AG2.4/5.4 | 0.5 | PLANNED (E-P9-3 on synthetic families: COMPLETED) |
| 13 | PH-02/03/07 profiling + DT-08 noise floor | CPU profiling; the ε for D-70 | AG5 | 1.0 | PLANNED |
| 14 | SD-* per-method safety experiments; DY-01..14 strata; X-12 blind spots; X-07 shuffled coverage; X-11 flaky | safety fallback evidence | AG4.6 | 3.0 | PLANNED |
| 15 | GN-03/04/05, X-09 | generalization | AG6 | 1.0 | PLANNED |
| 16 | X-16 (D-65): total vs starter with a CI | ship decision | AG5.4 | 0.5 | PLANNED |
| 17 | AB-01..AB-14 ablations (first those that remove complexity) | keep / drop components (D-70) | AG5.5 | 2.0 | PLANNED |
| 18 | X-14 + AG6.2 lookup-table scan; D-34 boundary | compliance | AG6.2/7.7 | 0.5 | PLANNED |

## P2 — optimisation (only after AG1–AG4 pass for the primary)
| Experiment | Hypothesis | Accept only if |
| --- | --- | --- |
| graph pruning (hub thresholds UE-03) | fewer readers at 0 misses | D-70 on SYN-held |
| bitsets for test sets (int bitmasks) | lower CPU for unions | PH-04 CI excludes 0, identical output |
| incremental analysis / caching across commits in one batch | lower CPU on 90 commits | PH-04 |
| parsing improvements (faster hunk parse) | lower CPU | PH-04 |
| fine-grained symbol analysis (X-03 / N-2 heavy tests) | lower simulated | D-70 |
| memory improvements (lazy map shards) | lower RSS / CPU | PH-03/PH-04 |
| XC-lite (X-01, K22, UE-01) | lower simulated | 0 false passes over ≥ 448 broken commits and D-70 |

## P3 — optional (offline research only; not on the competition critical path)
- Learned prediction of failing tests from code features. It would also need a compliance review: a model trained on patches risks being a "table from a kind of edit".
- Expensive automated search over rule thresholds.
- Agent self-improvement loops.

None of these is scheduled. They may be explored only after AG7 for the primary has passed, and they are labelled **offline research only**.

## Cut list (if time runs short), in order
1. All of P3.
2. P2 except the XC-lite gate check.
3. AB ablations beyond AB-01..AB-06.
4. GN-02 (already offline only).
5. If X-02 is not complete by 2026-11-22T06:00Z, ship CPX-B or the floor (P08 19 emergency path).
