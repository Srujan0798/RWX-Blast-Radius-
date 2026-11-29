# P10 — Adversarial Council, Red-Team Challenge & Architecture Stress Testing

STATUS: COMPLETED (ANALYSIS ONLY — ZERO REPRODUCED FAILURES) | DATE: 2026-11-21 |
Canonical: 10_ADVERSARIAL_AUDIT/

P10 attacked the architecture before the evaluator could. Stage A: independent red-team
lanes over compliance, missed tests, static analysis, graphs, coverage, scoring math,
generalization, runtime, the agentic boundary, and licensing. Stage B: council challenge
with 12 registered disagreements, adjudicated without majority voting (official-rule and
verified-arithmetic arguments outrank consensus).

Headline results (all VERIFIED ARITHMETIC on kit data or explicitly classed as
mechanism analysis): (1) COR-02 — "LPT solves assignment exactly" is FALSE (counterexample;
gaps up to 2,000 ms/commit; 18.4 s/40 upper bound); (2) COR-03 — the empty-plan gate
theta0 = 6.15% was derived from the wrong cost constant; correct band 0.33-1.67%, gate
default-OFF; (3) COR-05/COR-06 — two contract hazards that void runs (missing_commit /
unknown_test) elevated to the top engineering priorities; (4) zero-miss supremacy
re-quantified — one miss (+300 s) = 8.15 full-suite commits; (5) generalization narrowed
to provable superset laws LG-1/2/3 plus documented residuals; (6) compliance clean but
UQ-23 (audit reading of non-enumerated artifacts) unresolved with a pre-committed
drop-ladder (COR-08); (7) W-sweep confirmed mandatory (W=8 worse than W=4); (8) minimum
effective system for the deadline fixed (AG-6/7/4/1 + part-time AG-3, <= 2 council
sessions, nothing agentic in the image); (9) verdict MODIFY PRIMARY — corrected INTEGRAL
survives, prohibited elements enumerated, backup ships first. Registers: FMEA 48x14
(11_), experiments E-120..E-155 (12_), corrections COR-01..12 (15_), final verdict
(16_) with 15/15 acceptance self-check.
