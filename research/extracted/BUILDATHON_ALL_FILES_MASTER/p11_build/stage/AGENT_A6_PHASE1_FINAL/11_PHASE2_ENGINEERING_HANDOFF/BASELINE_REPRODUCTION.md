# BASELINE REPRODUCTION — E0 (UPDATED: KIT ARITHMETIC DONE, EXECUTION PENDING)

P11 §10.C. Purpose: establish the official baseline and prove understanding of the scoring
system before optimization. Status: **desk arithmetic done [KIT]; no execution yet** (no
Docker run, no score.py run has been performed — honest boundary).

## What is already established [KIT, reproducible]

1. Kit data parsed: 1,620 tests (+1 skipped), 103.047 s suite; 30 sample commits with answers;
   kinds {code 16, fixture 8, multi 3, comment 3}; 12 zero-fail commits.
2. Starter policy verified from shipped selector.py: every test, longest-first (float seconds)
   LPT across 3 workers.
3. Starter per-commit cost (ms arithmetic, LPT): **40.349 s** [KIT].
4. Board identity check: 40 × 40.349 = 1,613.96 s ≈ board 1,614.1 s (residual ≈ +0.1 s CPU) →
   practice batch ≈ 40 commits (H-B1); final ≈ 1.5× practice [official] ≈ 60 commits.
5. Faithful reproduction variants [KIT]: ms-LPT 30 commits = 1,210.5 s simulated; LPT-ascending
   variant 1,546.6 s; round-robin 2,218.9 s — quantifies scheduling-policy sensitivity.

## Remaining execution steps (Phase 2; exact commands documented in kit)

1. Unpack kit; `make sample` (builds amd64 image; runs starter under scorer limits; scores with
   score.py). **Expected:** simulated ≈ 1,210.5 s (30 commits, ms-LPT) ± variant; misses = 0;
   format ok.
2. Measure container CPU for the run (official definition) → total = simulated + CPU.
3. Replica (in-process) vs score.py on the same output: **must agree exactly** (simulated ms,
   misses) — Gate G0.2. Server parity is documented by RWX; board adds server CPU.
4. One practice submission → compare board total vs local total → calibrate CPU accounting
   (OQ-3/OQ-5).
5. Record all measurements in the ledger (image digest, data digest, dates).

## Required measurements

| Measurement | Expected |
| --- | --- |
| Starter simulated (30 commits) | ≈ 1,210.5 s [KIT] |
| Starter per-commit cost | ≈ 40.349 s (W=3) [KIT] |
| Misses | 0 (select-all never misses) |
| Replica vs score.py diff | 0 (bit-exact) |
| Board vs local delta | CPU-accounting explanation; any simulated-second gap ⇒ stop-and-reconcile |

## Failure conditions (any one ⇒ halt and reconcile)

1. Replica vs score.py mismatch on any commit or total.
2. Local simulated diverges from the [KIT] arithmetic beyond CPU explanation.
3. Any rejection code on the starter's own output (contract misunderstanding).
4. Board baseline row drifts from 1,614.1 s without explanation (re-derive; log).

## Exit criterion

Gate G0 green: baseline reproduced on real hardware, replica trusted, CPU calibrated. Then
E0b (SENTINEL+PIVOT floor) and all tuning may begin.
