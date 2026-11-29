# EXECUTIVE SUMMARY — Scheduler Engineer (Agent A5)

Builders Buildathon 2026 · P11 Final Intelligence Consolidation · RWX — Blast Radius
Target: sqlglot @ `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` · Report date: 2026-11-21

## Mandate

Owns worker-count selection (K), test-to-worker scheduling (L), and runtime/CPU optimization (N) - the layer that converts a selection into the cheapest valid schedule.

## Bottom line

Approves PRIMARY. A5's emphasis: scheduling alone (select-all across 8 workers) already beats the published baseline in every plausible scenario - bank that floor first, then spend selection risk budget carefully.

## What this package contains (start here)

1. **Verified competition intelligence** — `02_OFFICIAL_COMPETITION_INTELLIGENCE/` (re-verified
   live 2026-11-21): exact cost model (largest worker load + 2 s per non-empty worker), 300 s
   per missed commit, CPU time charged / build free, median-of-3 scoring, output contract.
2. **Architecture** — `07_WINNING_TECHNICAL_ARCHITECTURE/PRIMARY_ARCHITECTURE.md` (components
   A–O, nine fields each) + backup + ADRs + diagrams.
3. **Phase 2 execution** — `11_PHASE2_ENGINEERING_HANDOFF/` (8 files: environment, inspection,
   baseline reproduction, sequence, allocation, gates, task DAG, submission checklist).
4. **Evidence** — `12_SOURCE_AND_EVIDENCE/` (21 sources with retrieval dates; 30 evidence
   entries with classes) and honest gap accounting in `COMPLETION_REPORT.md`.

## This agent's verdict (P11 §15, full version in `10_ADVERSARIAL_AUDIT/AGENT_VERDICT.md`)

- **Strongest finding:** Under the verified formula cost = max load + 2000 ms x k, the optimal policy is searching all k in {1..8} with LPT partitions (never trusting the closed form), and spending the slack below the maximum load on miss-risk hedging - free insurance that the scoring rules pay for.
- **Strongest rejected approach:** Runtime ILP/bin-packing solvers: their marginal makespan gain over LPT+search is noise at this scale, and their CPU cost is charged to the score.
- **Highest-priority uncertainty:** Exact CPU-accounting magnitude: starter CPU (Q2) and measurement noise determine how much CPU budget every other component really has.
- **Most important Phase 2 experiment:** E6: scheduling sweep across k=1..8 on real durations, verifying the hedge invariant and replica-best k selection.
- **Recommended architecture:** PRIMARY (scheduling components identical in both architectures).
- **Backup:** BACKUP shares K/L/N fully - scheduling is architecture-independent.
- **Confidence:** 0.85: scheduling math is verified-formula arithmetic with a published worst-case bound; residual uncertainty is CPU measurement noise, not the algorithm.

## Honesty banner

No experiments or benchmarks were executed during Phase 1 (desk arithmetic on kit data only);
no performance figure in this package is a measurement. Protocol statuses: P01–P10 COMPLETED
with original artifacts preserved verbatim in this archive; residuals declared (see
`COMPLETION_REPORT.md` and `00_AGENT_PROFILE/COMPLETION_STATUS.md`).
