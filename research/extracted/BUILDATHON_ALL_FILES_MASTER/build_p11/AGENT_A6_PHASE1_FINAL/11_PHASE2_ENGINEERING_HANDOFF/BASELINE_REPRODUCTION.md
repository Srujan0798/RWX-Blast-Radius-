# BASELINE REPRODUCTION (P11 §10.C) — the first exact experiment (E-00/E-21)

GOAL: establish the official baseline locally and bind every later number to it.
STATUS CLASS: all inputs below are VERIFIED from the preserved kit; the reproduction
itself is Phase 2 execution.

## Experiment E-00 (exact, first)

- INPUTS: the starter kit (or its live twin), 30 sample commits, tests.json.
- ENVIRONMENT: Docker --platform linux/amd64 on the MacBook; the official image
  constraints enforced locally (2 cores / 4 GB / no network / nobody).
- PROCEDURE: run the starter selector unmodified via `make sample` (VERIFIED command).
- EXPECTED OUTPUT: validity OK; simulated seconds per commit ~= 40.349 (full-suite,
  LPT-3 worker split, W=3) — kit arithmetic anchor; 0 misses (all tests run).
- REQUIRED MEASUREMENTS: (a) per-commit cost table; (b) batch simulated total
  (expect ~1,210.47 s band = 30 x 40.349 - epsilon); (c) container CPU seconds
  (build NOT charged; run charged); (d) wall time vs the 3-minute limit.
- COMPARISON WITH OFFICIAL REFERENCE: submit once to the practice board; board number
  = middle of 3 runs INCLUDING server CPU; expect board ~= local simulated + CPU delta.
  The 1,614.1 baseline anchor (40 x 40.349) is a 40-commit-batch reading — E-20 on the
  live board confirms/refutes H-B1; do NOT hard-code 40/60 anywhere (XD-09).
- FAILURE CONDITIONS: local != kit anchor by > 1% -> platform mismatch (re-verify
  --platform linux/amd64, requirements.lock); board delta unexplained -> CPU-charging
  misunderstanding (re-read SCORING.md; re-run verify_scoring_math_A1.py); any
  validity rejection -> stop everything (contract bugs are run-killers, G2).

## Successor experiments (already specced — do not re-derive)

E-21..E-26 baseline family (local-scorer spec, 10-question answers); E-27..E-34 I/O
contract batteries; E-35..E-40 selection correctness; E-41..E-49 safety battery;
E-50..E-57a/b architecture comparison; E-58..E-69 ablations; E-70..E-78 scheduler
benchmarks; E-79..E-85 CPU/memory/wall; E-86..E-93 generalization; E-94..E-99
determinism; E-100..E-109 adversarial; E-120..E-155 P10 adversarial battery.
Full plans: 09_EXPERIMENTAL_VALIDATION/ (120-experiment register, decision rules,
runbook R-1..R-19). All PLANNED — zero executed in Phase 1.
