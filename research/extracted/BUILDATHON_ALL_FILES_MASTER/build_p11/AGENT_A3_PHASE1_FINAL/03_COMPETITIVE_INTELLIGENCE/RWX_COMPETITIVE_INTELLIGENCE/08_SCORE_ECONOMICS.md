# 08 — SCORE ECONOMICS (INDEPENDENT RECONSTRUCTION)

P03 FILE 08 | AGENT A1 | 2026-11-21 | Basis: SCORING.md (S005, re-verified UNCHANGED this cycle), track page formula (S002/S021), kit ground truth (S009), verifier `scoring_math_reproduction.py` 13/13 PASS (re-run this cycle), shrapnel container figures (S022)

## 1. The official scoring equation (VERIFIED restatement)

Per batch (30 practice commits; ~1.5x that in the final):

```
score = Σ_over_commits [ busiest_worker_test_seconds
                        + 2 × n_workers (n_workers ≤ 8; 0 workers ⇒ 0)
                        + 300 × 1{selection omits ≥1 failing test of that commit} ]
        + CPU_seconds_of_decision_program_across_batch
```
Three independent runs; **middle total** counts; halves-up rounding to 0.1 s.
- "Test seconds" are the ORGANIZER-RECORDED runtimes in `tests.json` (identity: test numbers; cost: durations — separate spaces).
- Decision-program CPU is charged per microsecond, build time is free (build is not the run), running sqlglot's tests to decide is allowed and charged.
- A missed failing test costs 300 s ONCE PER COMMIT (not per omitted test); a timeout/ ImportError counts as failure; one failing subtest fails its test.

## 2. Kit ground truth that drives the economics (VERIFIED, S009)

- 1,620 tests (1,526 with positive recorded seconds, 94 with 0.0 s), 58 files; suite total **103.047 s**; median test **0.003 s**; max **28.817 s**.
- **14 tests ≥ 1 s hold 78.51 s = 76.2% of all suite seconds.**
- 30 sample commits: 12 break nothing; failing-count distribution {0:12, 1:13, 2:1, 3:1, 8:1, 10:1, 37:1}; kinds code 16 / fixture 8 / multi 3 / comment 3.

## 3. Worked economics (V10 arithmetic, code-checked)

**Cost of running everything, well packed (8 workers, LPT):** busiest worker ≈ 103.047/8 ≈ 12.9 s if perfectly balanced; LPT real ≈ 15–16 s (max test 28.8 s forces it onto one worker ⇒ busiest ≥ 28.8 s; LPT busiest observed 34.3 s in kit reproduction). With 8 workers: 34.3 + 16 = **~50 s per breaking commit**; ×18 breaking commits ≈ 900 s + CPU. That is the "run everything" floor (~1,104.5 s container-verified by shrapnel with their packing; board baseline 1,614.1 with the starter's naive 3-worker split).

**Cost of a single miss:** +300 s. Equivalent to ~19 well-packed full-suite commits, or ~10x the entire selection cost of a good submission. One miss erases the entire advantage of an otherwise perfect batch.

**Break-even rule for skipping a risky test-group:** skip only if `expected_saved_seconds > P(miss | skip) × 300` (per commit, per batch with independence approximations). Skipping 20 s of low-risk tests is worth it at P(miss) < 6.7%; skipping 5 s at P < 1.7%.

**Why more workers can HURT:** each worker costs +2 s; the busiest worker sets the duration. For a selection with makespan M split across k workers: cost = M_k + 2k. If splitting reduces M by less than 2 s per added worker, adding workers loses. Tiny selections (median test 3 ms!) often cost least on 1–2 workers; only the 14 heavy tests justify 5–8 workers. Optimal k is selection-dependent — trying all k∈1..8 (documented approach) is near-free.

**Why fewer tests can be DISASTROUS:** tests are milliseconds each — the savings from pruning small tests are noise (~0.003 s each); the risk is 300 s. Only pruning (a) whole no-break commits (−entire commit cost), (b) multi-second tests (−seconds each), (c) the heaviest worker's critical path (−makespan) has economic meaning.

**CPU thrift:** the decision program's CPU is added 1:1. A 30 s decision across the batch = +30 s to the score — worse than running 30 extra seconds of tests. Documented public configs spend ~1.4–1.9 s CPU per run (shrapnel) and ~2.4 s per commit cap (Kieran). Zero-CPU design (precomputed maps, no runtime tracing, no subprocesses) is worth up to ~10–30 s of score.

## 4. Theoretical opportunities the function leaves open (VERIFIED mechanics; exploitation is INFERRED/HYPOTHESIS)

1. **No-break commit → "workers": [] = 0 cost.** 12/30 sample commits pay zero. Detecting a no-break commit perfectly is worth its full run-cost (~15–50 s each in the pack; unknown on unseen commits).
2. **Makespan, not sum, is charged.** Total worker seconds beyond the busiest are FREE (only the +2 s/worker overhead). Pack small tests under the shadow of a big test at zero marginal duration cost — the "free capacity" trick documented by two public teams.
3. **The 28.817 s test sets the floor** for any commit whose selection includes it (busiest ≥ 28.8 s). If it can be excluded with zero miss risk on a commit, that commit's floor collapses. (Which commits need it: UNKNOWN without failure analysis.)
4. **CPU-vs-probe trade**: probes buy recall evidence at CPU price; budget them only where expected saving > P(miss)×300.
5. **Rounding**: middle-of-3 halves-up at 0.1 s — irrelevant for strategy, relevant for tie bands near 1 s in the final (file 09).
6. **No shortcut through the miss penalty**: nothing in the equation suggests a exploit (misses are per-commit binary; CPU is monotonic; no negative costs). Grep-level review found no gaming surface; deep red-team deferred to P10 (HYPOTHESIS queue).

## 5. Calibration triangulation for C-01 (board baseline)

| Measurement | Value | Source |
| --- | --- | --- |
| Board baseline ("starter: run every test, 3 workers") | 1,614.1 s | S002/S018 |
| Kit LPT reproduction (local, 3 workers asc / 8 workers) | 1,210.5 / ~900 class | S009 + verifier (P02) |
| Container full-suite, tuned packing | 1,104.510 s | shrapnel, S022 |

All three are consistent once the worker split differs; the board number is starter-specific, not a theoretical bound. C-01 remains logged (D-010); no strategy impact; P09 resolves with one practice submission.

## 6. Score decomposition targets for a 125–135 s batch (INFERRED target model)

| Component | Budget |
| --- | --- |
| No-break commits (≈40% of batch) | ~0 s |
| Breaking commits, selection well packed, busiest-worker dominated | ~100–120 s total across ~18 commits (≈5.5–6.5 s busiest per commit) |
| Worker overhead | ~30–60 s (2 s × k × breaking commits, k small where possible) |
| Decision CPU | ≤ 2 s |
| Misses | 0 (any miss ≥ +300 s kills the plan) |

The binding constraint is **recall on unseen commits**, not speed: at this budget level one single miss (+300) is ~2.3x the entire batch score.
