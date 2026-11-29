# 13 — EXPERIMENT PRIORITY QUEUE (P09 §16)

PROTOCOL: P09 | OWNER: AG-2 (DAG) with AG-4 gate
STATUS: PLANNED. Priorities by expected value and time. BINDING RULE: P2/P3 NEVER
delay P0 correctness. Priority is also the execution ORDER inside each Phase 2
timebox (T0–T6, P08 blueprint).

---

## 1. P0 — Immediately essential (correctness floor; nothing else ships without these)

| Rank | ID | Experiment | Why P0 | Bound gate |
| --- | --- | --- | --- | --- |
| 1 | E-21 | Scorer-parity battery | every number we will ever trust flows through the scorer | G3 |
| 2 | E-22 | Kit end-to-end replay | proves environment + arithmetic chain | G1/G3 |
| 3 | E-23 | Baseline decomposition audit | validates scoring interpretation vs board 1,614.1 | G3 |
| 4 | E-29 | Output-contract battery | invalid run = voided submission | G2 |
| 5 | E-30 | Rejection-rule parity | run-killer drill | G2 |
| 6 | E-31 | Execution-robustness battery | fallback = legal plan always | G2/G4 |
| 7 | E-27/E-28 | Input + metadata batteries | contract floor | G2 |
| 8 | E-35/E-36 | Replay harness + penalty decomposition | correctness measurement backbone | G3/G4 |
| 9 | E-24/E-25 | Measurement planes + environment parity | no conflated numbers; amd64 discipline | G1 |
| 10 | E-26 | Baseline freeze certificate | unlocks all comparative work | G3 |
| 11 | E-32 | Batch-scale contract run | deadline validity at final scale | G2/G5 |
| 12 | E-39 | Cross-architecture correctness league (misses floor) | safety-first comparison | G4 |

## 2. P1 — High-value (differentiation work, after the floor is green)

| Rank | ID | Experiment | Why P1 |
| --- | --- | --- | --- |
| 1 | E-50..E-57 | Fairness protocol + architecture comparison | picks the winner on evidence |
| 2 | E-70..E-78 | Worker scheduling benchmarks | decoupled score gains; refutes always-8 |
| 3 | E-79/E-80/E-83 | CPU attribution + budget + wall | CPU is scored; deadline is survival |
| 4 | E-41..E-49 | Safety validation + dynamic battery | the 300 s asymmetry defense |
| 5 | E-86..E-92 | Generalization experiments | final-batch robustness |
| 6 | E-94 | Byte-identity drill | determinism = valid 3 runs |
| 7 | E-26b* | (inherited E-20) instrumented practice submission | H-B1 confirmation; costs a slot — spent once, deliberately |

## 3. P2 — Optimization (only after P0/P1 green)

| ID | Experiment | Why P2 |
| --- | --- | --- |
| E-58..E-69 | Ablation ladder | removes expensive non-earners |
| E-68/E-69 | Caching + artifact packing CPU economics | CPU is scored |
| E-61/E-60 | Graph pruning / bitset refinements | DS register micro-wins |
| E-81/E-82 | Memory/storage compaction | headroom |
| E-57b | Implementation-vs-architecture separation | honest attribution |
| E-84 | Parallel-overhead probe | only if architecture ever changes (D-043) |

## 4. P3 — Optional (explicitly deferred; never on the critical path)

| ID | Experiment | Why P3 |
| --- | --- | --- |
| — | Advanced learned prediction of failure probability | banned-adjacent: risks lookup-table semantics; no calibrated path under time budget |
| — | Expensive automated search over tier thresholds | marginal vs E-87 protocol |
| — | Complex agent self-improvement loops in the product runtime | P06 boundary: runtime is deterministic, no model calls (Mode-7 wall) |

## 5. Central experiment ledger index (single ID space; ALL rows PLANNED)

| ID block | Stage | Count | File |
| --- | --- | --- | --- |
| E-00..E-10 | P05 queue (inherited) | 11 | 11_/16_PHASE2_EXPERIMENT_QUEUE.md |
| E-11..E-20 | P07 queue (inherited) | 10 | 13_/14_PHASE2_EXPERIMENT_QUEUE.md |
| E-21..E-26 | A baseline | 6 | 01_ |
| E-27..E-34 | B contract | 8 | 02_ |
| E-35..E-40 | C selection correctness | 6 | 03_ |
| E-41..E-49 | D safety | 9 | 04_ |
| E-50..E-57 | E comparison (incl. E-57a/b) | 8+1 | 05_ CSV |
| E-58..E-69 | F ablation | 12 | 06_ |
| E-70..E-78 | G scheduling | 9 | 07_ |
| E-79..E-85 | H profiling | 7 | 08_ |
| E-86..E-93 | I generalization | 8 | 09_ |
| E-94..E-99 | J determinism | 6 | 10_ |
| E-100..E-109 | K adversarial (ADV-01..ADV-20 mapped) | 10 | 11_ |
| G1..G7 | L gates (not experiments; evidence rows) | 7 | 12_ |

Total: 120 experiments specified (21 inherited + 99 new), all PLANNED; 7 gates.

## 6. Inherited-queue absorption map (no orphan IDs)

| Inherited | Absorbed into | Note |
| --- | --- | --- |
| E-00 pin harness | E-21/E-22/E-25 | scorer parity + kit replay + environment |
| E-01 coverage map | E-45 + E-11 | capture semantics gate |
| E-02/E-02b/E-03 name graph | E-44 + E-12/E-13 | replay bands |
| E-04 calibration corpus | E-49 + E-88 | battery unification |
| E-05 trigger tiers | E-48 + E-89 | fire-rate audit |
| E-06 function ranges | E-58/E-59 ablation cross-check | L1b value |
| E-07 adaptive workers | E-70..E-78 | superseded by fuller sweep |
| E-08 gate calibration | E-90 + ADV-14 | empty-plan gate |
| E-09 stack sweep | E-57a + E-58..E-69 | league + ablations |
| E-10 final-build refresh | 16_ runbook step R-9 | binding at final build |
| E-11..E-13 build/replay/oracle | E-45/E-44/E-38 | bands preserved |
| E-14 mutation corpus | E-49 (THE safety experiment absorbed) | misses = 0 criterion preserved |
| E-15 scheduler sweep | E-76 | bound criterion preserved |
| E-16 CPU | E-80 | cap/target preserved |
| E-17 unseen kinds | E-88/E-89 | corpus unified |
| E-18 ablation ladder | E-58..E-69 | ladder preserved |
| E-19 batch dry run | E-32/E-92 | envelope preserved |
| E-20 batch-size validation | P1 rank 7 (practice submission) | H-B1 arithmetic now supporting (01_ §2) |

## 7. Sequencing discipline

P0 first and always (correctness before cleverness); P1 unlocks only after E-26
certificate; P2 runs only in timeboxes with P0/P1 green; P3 does not run during the
competition window. If the clock (R-002) forces a cut, cuts happen bottom-up: P3 → P2
→ P2 → P1 breadth — NEVER the mutant-corpus safety gate (E-49) and NEVER the contract
batteries (E-27..E-31).
