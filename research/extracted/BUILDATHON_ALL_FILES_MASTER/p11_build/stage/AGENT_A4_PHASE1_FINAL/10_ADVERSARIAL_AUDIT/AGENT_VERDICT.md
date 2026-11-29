# INDEPENDENT FINAL VERDICT — AGENT A4 (Selection-Algorithm Engineer)

P11 §15. Authored independently for this agent; not copied from any other archive.

## Strongest technical finding

The 300,000 ms per-commit miss penalty makes hedging almost always EV-positive: a test added inside a worker's slack costs zero simulated seconds (verified makespan semantics), and any hedge costing t seconds is worth taking whenever it averts a miss probability above t/300,000 - recall-first is not caution, it is arithmetic.

## Strongest rejected approach

An ML ranking trained on the 30 sample commits (ADR-006): data starvation, unseen kinds in finals, and literature showing analysis-based cores outperform learned margins on small data.

## Highest-priority remaining uncertainty

Calibration transfer: whether thresholds tuned on the sample kinds survive unseen final kinds - the central risk of the whole approach.

## Most important Phase 2 experiment

E4: tier-sweep calibration under leave-one-kind-out validation - zero misses on every fold while maximizing savings.

## Recommended architecture

PRIMARY; J ladder levels with per-kind L0/L1 boundaries.

## Backup approach

BACKUP (its broad tiers equal our L2; shared EV logic).

## Critical risks

1. F-01 silent omission remains the top failure mode until E4 passes.
2. F-15 overfit thresholds to sample kinds.
3. Over-triggering to L3 erasing savings (F-03).

## Confidence assessment

0.70: policy direction near-certain (arithmetic-backed); specific calibrated numbers unknown until E4. Basis: verified scoring math + RTS literature.

## Independence statement

This verdict was written from this agent's role evidence within the shared consolidated
corpus; role emphasis and risk weighting are this agent's own. Cross-agent contradictions are
expected and are the council's raw material (P11 §16).
