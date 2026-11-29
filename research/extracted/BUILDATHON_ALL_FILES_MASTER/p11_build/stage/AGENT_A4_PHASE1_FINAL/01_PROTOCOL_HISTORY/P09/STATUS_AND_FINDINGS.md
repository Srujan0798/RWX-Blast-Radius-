# P09 — EXPERIMENTAL VALIDATION AND BENCHMARK METHODOLOGY

**P11 audit status: COMPLETED (methodology + kit arithmetic preserved; NO experiments run —
none claimed).**
Original outputs preserved at `01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/15_RWX_EXPERIMENTAL_VALIDATION/`
(executive summary, **01_BASELINE_REPRODUCTION_PLAN.md**, input/output test plan, selection
correctness plan, safety validation, architecture comparison matrix) plus the kit arithmetic
scripts (`scripts/p09_kit_arithmetic.py`) whose outputs are quoted as VERIFIED ARITHMETIC
throughout this package. The 120-experiment plan and P10's added E-120..E-155 are the
authoritative catalogue.

## Consolidated findings

1. **Metric hierarchy:** official score (median-of-3 of simulated + CPU) → simulated seconds,
   miss count, CPU seconds, makespan distribution, metadata size, variance.
2. **Kit-verified anchors [ARITHMETIC]:** suite 103.047 s; W-sweep (best W=4, 36.817 s);
   starter 40.349 s/commit ×40 ≈ board 1,614.1 (practice ≈ 40 commits); oracles (test ≈ 125.8,
   file ≈ 342 s/40); LPT gaps; θ0 band.
3. **Anti-overfit protocol:** leave-one-kind-out over the four sample kinds; synthetic mutation
   harness (GS-01..16 lineage); "worst fold" reporting; legality screen on tuned constants.
4. **Reproducibility:** image digests, data digests, replica ≡ score.py bit-match before tuning;
   CPU measured per the official definition.

## Status basis

Deliverables exist (methodology + plans + arithmetic). Explicit boundary: no Docker run, no
benchmark, no experiment has been executed; nothing in this package reports experimental
results.
