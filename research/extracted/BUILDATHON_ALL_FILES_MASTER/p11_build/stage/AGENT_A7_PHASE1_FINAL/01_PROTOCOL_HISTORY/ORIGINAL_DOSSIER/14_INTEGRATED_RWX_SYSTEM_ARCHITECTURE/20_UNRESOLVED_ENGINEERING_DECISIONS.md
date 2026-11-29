# 20 — UNRESOLVED ENGINEERING DECISIONS

P08 FILE 20 | AGENT A1 | 2026-11-21 | Protocol §13 ("unresolved questions" per ADR) + §15. Carries
forward P07 UQ-18..27 where still open and adds engineering-specific items. None blocks Phase 2 start
(each has a documented default + gate).

---

**UED-01 (ex-UQ-18) Practice-batch size H-B1.** Status: HYPOTHESIS (40 practice / ~60 final).
Default: ×40/×60 scaling with labels. Gate: E-20. Impact if wrong: proportional re-scaling of budgets;
design unaffected.

**UED-02 (ex-UQ-20) AN[t] capture cost and semantics.** Status: UNRESOLVED until E-11/E-12.
Default: full AN[t]; downgrade to file-aggregate name sets on CPU breach (AD-05 ladder).

**UED-03 (ex-UQ-21) Name-graph scale/collisions on sqlglot.** Status: UNRESOLVED. Default: full graph,
hub-budget demotion rule armed. Gate: E-12.

**UED-04 (ex-UQ-22) Import-safety proof completeness.** Status: HYPOTHESIS (parse + structural delta
⇒ import-safe). Default: rule ON. Gate: E-17 structural corpus. Residual: import-time side effects of
body code (covered by T2/labeled-run evidence).

**UED-05 (ex-UQ-23) Audit reading of non-enumerated pin-derived artifacts (A2/A5/A6/A7/A8).**
Status: UNRESOLVED-lean-compliant. Default: ship with derivation chain (maps/MANIFEST.md); drop-ladder
documented. Owner of final call: orchestrator/P10.

**UED-06 (ex-UQ-24) Spending one submission slot on E-20.** Status: P09 strategy call. Default: only
if slots remain after the ladder is secure.

**UED-07 (ex-UQ-25) Fixture-kind mechanism.** Status: UNRESOLVED (8 sample `fixture` commits break
exactly 1 optimizer test each). Default: A4 fixture map + conftest-chain conservative rule. Gate:
E-17 conftest class + dev-only patch inspection.

**UED-08 (ex-UQ-26) String-literal edge inflation.** Status: UNRESOLVED. Default: ON with hub-budget;
restrict to class-like literals if inflation measured. Gate: E-12 ablation.

**UED-09 (ex-UQ-27) Final-batch composition drift.** Status: UNRESOLVED by nature. Default: layered
supersets + conservative gate + final-build recalibration (E-10) + safest-config switch (AD-01 hook 5).

**UED-10 (new) Exact per-artifact binary encodings.** Status: HYPOTHESIS (columnar varint layout named
in AD-05; T-08 owns the schema). Default: magic+version+row-checksums header. Gate: round-trip tests +
E-16 load timing. Impact: contained (loader isolates consumers).

**UED-11 (new) Unidiff vs hand-rolled parser twin.** Status: DECISION-pending-A/B (T-04, council #1).
Default: unidiff 1.0.1 (AD-06). Gate: parser A/B on sample + malformed fixtures.

**UED-12 (new) Scheduler upgrade trigger calibration.** Status: UNRESOLVED (realized LPT-vs-best gap
on kit-shaped loads). Default: best-of-3 heuristics; bounded BnB only if E-15 gap > 0.5 s.

**UED-13 (new) Defensive-mode granularity on partial artifact corruption.** Status: UNRESOLVED (all-
commits SUITE vs per-artifact degradation). Default: all-commits SUITE (simplest, safest); refine only
if E-16 shows cost concern. Gate: chaos fixtures F1.

**UED-14 (new) R-002 clock vs T-01..T-24 scope.** Status: UNRESOLVED until Phase 2 starts (≈ 23 h
remaining at P08 close per R-002 cadence). Default: T-19 early-submission priority over T-20 polish;
scope reduction order documented in 19_ §1 (drop T-23 breadth first, never T-21).
