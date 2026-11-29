# 19 — PHASE 2 INTEGRATION BLUEPRINT

P08 FILE 19 | AGENT A1 | 2026-11-21 | Protocol §16 item 16: how Phase 2 starts WITHOUT inventing
missing architecture — every engineering task is already owned, contracted, gated, and scheduled.
Integrates: P04 timeboxes (T0–T6), P06 operating mechanics (gates g0–g7, council calendar, command
surface), P05/P07 experiment queue (E-00..E-20), P08 task DAG (T-01..T-24).

## 1. Unified Phase 2 sequence (hours from Phase 2 start; D-021 margin policy governs the end)

| Window | Phase (P04/P06) | P08 tasks | Experiments | Gate |
| --- | --- | --- | --- | --- |
| 0–1 | T0 Bootstrap | T-01 (arch freeze), T-02 (scaffold+CI) | — | g0; contracts signed |
| 1–3 | T1 Measurement | T-03 (replay), T-04 (parser A/B) | E-00 | g1; council #1 |
| 2–6 | T2 Maps | T-05/T-06/T-07 (build passes, parallel), T-08 (contract freeze) | E-11, E-12 build | g2 (map contract) |
| 4–9 | T3 Selector v1 | T-09 (calibration, parallel), T-10..T-18 (modules) | E-13, E-15 | g3 |
| 9–15 | T4 Refinements | T-20 (integration + ablation), T-16 config decisions | E-18, E-05 | g3 after each change; council #2/#3 |
| 15–21 | T5 Adversarial + freeze | T-21 (mutants), T-22 (CPU/wall), T-23 (stress) | E-14, E-16, E-17, E-19 | g4; council #4; NO new capability |
| 21–29 | T6 Submission ladder | T-19 EARLY backup entry (target ≤ hour 23), T-24 (freeze + slots) | E-20 (H-B1 check) | g5/g6/g7 rollback rule |

Note: T-19 is scheduled OFF the critical path — the backup image is submitted EARLY (tie-band ladder,
D-016) as soon as g3-green on the sample replay, independent of graph-layer progress.

## 2. What Phase 2 does NOT need to decide (already frozen by P08)

- Module boundaries, contracts, schemas (07_); artifact formats and integrity (AD-05); dependency
  whitelist (AD-06); scheduling policy (AD-08); gate formula (AD-09); insurance rule (AD-11);
  fail-safe semantics (AD-12); directory layout (15_); ownership (16_).
- Remaining Phase-2 degrees of freedom are exactly the gated knobs: `--gate` ON/OFF (E-08),
  `--lance-mode` (E-14/E-17), L2 granularity (E-12), artifact-mode (E-16), parser twin (T-04),
  probed pruning (E-03/AD-13).

## 3. Definition of done for Phase 2 start (protocol §17 final bullet)

Every module has: a contract (07_), an owner (16_), a task row (17_), an acceptance test mapping to an
E-experiment, and a fallback path (13_). Nothing on the critical path requires an unresolved decision;
the UNRESOLVED items (20_) are all gated knobs with documented defaults.

## 4. Rollback and freeze discipline (restated from P06 file 17 §7; binding)

1. No new capability after T5 begins. 2. No new work inside the last 3 h (D-021). 3. A failed gate
blocks advancement; the ladder falls back to the last green config (g7). 4. Any submission with
misses ≠ 0 → immediate rollback to last miss-free config. 5. Final-entry choice = worst-case
robustness ranking (council #4), not best-practice-chasing (R-014/R-031).
