# BENCHMARK METHODOLOGY (CONSOLIDATED FROM P09 — PLAN ONLY, NOTHING BENCHMARKED)

**No experiment or benchmark has been executed.** Desk arithmetic on the shipped kit data was
performed during P09/P10 and is VERIFIED ARITHMETIC (deterministic computation, reproducible
by `scripts/p09_kit_arithmetic.py` / `p10_desk_arithmetic.py` — not benchmarking). This file
defines how Phase 2 runs the real experiments.

## M1. Environments

- E-DEV: MacBook Pro M4 Pro; Docker with `--platform linux/amd64` (scorer parity), kit
  Makefile flags as the canonical harness.
- E-OFFICIAL: **the official local scorer ships in the kit (`score.py`)** — the scoring
  authority for all local work; RWX documents server parity ("the two are compared on
  thousands of outputs before the event"). Board deltas add server-side CPU.
- Every experiment records: image digest, our repo commit, tests.json digest, date, CPU.

## M2. Measurement rules

- Local scoring: `python3 score.py <data_dir> sample/answers.json output.jsonl --cpu-seconds X`
  (simulated seconds exact; CPU passed in from a measured run).
- CPU: all processes user+sys start→exit (official definition); local proxy: cgroup stats or
  `getrusage(RUSAGE_CHILDREN)` around the container run; report ≥3 runs (median + spread).
- Decompose per commit with the replica (per-commit cost, level, k*, misses) to localize
  regressions.

## M3. Anti-overfit protocol (finals include unseen kinds; ≈1.5× commits)

1. Sample answers (30 commits) are the only labeled data; the program never sees them at run.
2. Tuning: leave-one-kind-out CV over the four sample kinds (code/fixture/multi/comment);
   report the WORST held-out fold.
3. Synthetic mutation harness (GS-01..16 lineage): docs-only/comment edits (not promised
   harmless!), config edits, test-file edits, renames/moves, new files, cross-module refactors;
   zero misses required without per-mutation tuning.
4. Legality screen on every tuned constant: no patch→tests or kind→tests tables shipped;
   methodology documented ("top entries are read").

## M4. Regression discipline

- Append-only JSONL ledger (foundation 8); each entry: variant id, diff, gates passed, scores,
  CPU, notes. Promotion needs G2+G3 green, no gate regression, and red-team sign-off for
  architecture-level changes (last-green policy: SENTINEL+PIVOT is the revert target).

## M5. Reporting template (per experiment)

```
E-id: ...  date: ...  image: ...  n_runs: 3
simulated: median X s (min/max Y/Z)   CPU: median C s
misses: 0   level histogram: wall+L1b a% / +L2 b% / +file c% / select-all d%
selection: mean |S|, mean selected seconds, k* histogram
verdict: promote / revert / investigate — reviewer: <role>
```
