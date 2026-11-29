# P09 — Proof-of-Work, Benchmark Engineering & Experimental Validation

STATUS: COMPLETED (PLANNING ONLY — ZERO EXPERIMENTS EXECUTED) | DATE: 2026-11-21 |
Canonical: 09_EXPERIMENTAL_VALIDATION/

P09 is a validation blueprint, not a results report — the anti-fabrication charter is
explicit in every file. It established VERIFIED-ARITHMETIC anchors from officially
shipped kit data: suite 103.047 s / 1,620 tests (+1 skipped); starter full-suite LPT-3
40.349 s/commit; 40 x 40.349 = 1,614.0 vs board 1,614.1 (H-B1 arithmetic-supported);
W=8 provably worse than W=4 on the full suite (44.817 vs 36.817 s); zero-miss sample
band ~= 1,210.47 s. Plans: baseline reproduction (10-question answer table, local-scorer
spec, E-21..E-26), I/O contract batteries (E-27..E-34), selection correctness with
ground-truth policy + registered falsifiable predictions (E-35..E-40), safety battery
9 techniques x 11 dynamic features (E-41..E-49), architecture comparison with fairness
protocol E-50 (E-51..E-57a/b), 12-component ablation register (E-58..E-69), scheduler
benchmarks (E-70..E-78), CPU/memory/wall profiling (E-79..E-85), generalization
C1-C12 categories + holdout/overfit audit (E-86..E-93), determinism (E-94..E-99),
adversarial catalogue ADV-01..20 (E-100..E-109), gates G1-G7 wired to the T-DAG,
P0-P3 priority queue (central ledger E-00..E-119), benchmark ledger schema CSV,
experimental decision rules (promotion/demotion/rejection/stop), Phase 2 runbook
R-1..R-19.
