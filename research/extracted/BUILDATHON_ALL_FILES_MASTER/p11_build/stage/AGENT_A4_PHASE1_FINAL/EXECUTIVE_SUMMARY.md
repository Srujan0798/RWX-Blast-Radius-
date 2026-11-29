# EXECUTIVE SUMMARY — Selection-Algorithm Engineer (Agent A4)

Builders Buildathon 2026 · P11 Final Intelligence Consolidation · RWX — Blast Radius
Target: sqlglot @ `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` · Report date: 2026-11-21

## Mandate

Owns test selection (I) and the uncertainty/safety fallback (J) - the policy that decides which tests run for each commit, under the 300-second miss asymmetry.

## Bottom line

Approves PRIMARY with one emphasis: the ladder's calibration (E4) is the product. The architecture is the vessel; the tuned thresholds are the value.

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

- **Strongest finding:** The 300,000 ms per-commit miss penalty makes hedging almost always EV-positive: a test added inside a worker's slack costs zero simulated seconds (verified makespan semantics), and any hedge costing t seconds is worth taking whenever it averts a miss probability above t/300,000 - recall-first is not caution, it is arithmetic.
- **Strongest rejected approach:** An ML ranking trained on the 30 sample commits (ADR-006): data starvation, unseen kinds in finals, and literature showing analysis-based cores outperform learned margins on small data.
- **Highest-priority uncertainty:** Calibration transfer: whether thresholds tuned on the sample kinds survive unseen final kinds - the central risk of the whole approach.
- **Most important Phase 2 experiment:** E4: tier-sweep calibration under leave-one-kind-out validation - zero misses on every fold while maximizing savings.
- **Recommended architecture:** PRIMARY; J ladder levels with per-kind L0/L1 boundaries.
- **Backup:** BACKUP (its broad tiers equal our L2; shared EV logic).
- **Confidence:** 0.70: policy direction near-certain (arithmetic-backed); specific calibrated numbers unknown until E4. Basis: verified scoring math + RTS literature.

## Honesty banner

No experiments or benchmarks were executed during Phase 1 (desk arithmetic on kit data only);
no performance figure in this package is a measurement. Protocol statuses: P01–P10 COMPLETED
with original artifacts preserved verbatim in this archive; residuals declared (see
`COMPLETION_REPORT.md` and `00_AGENT_PROFILE/COMPLETION_STATUS.md`).
