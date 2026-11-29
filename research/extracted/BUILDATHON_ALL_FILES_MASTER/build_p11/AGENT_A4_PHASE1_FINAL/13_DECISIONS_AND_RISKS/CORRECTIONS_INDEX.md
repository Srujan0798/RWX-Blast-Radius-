# CORRECTIONS INDEX — P10 architecture corrections (P11 §9 integration)

Authoritative register: 10_ADVERSARIAL_AUDIT/15_ARCHITECTURE_CORRECTIONS.md
(COR-01..COR-12 with triggers, experiments, priorities, costs). Classification below
uses the P11 §9 classes; nothing is hidden or averaged.

| ID | Correction (one line) | P11 §9 class | Validation |
| --- | --- | --- | --- |
| COR-01 | Scoping invariant on the selection pipeline (changed-symbol analysis scoped; no cross-file symbol leapfrog) | RESOLVED (design rule) | unit tests + E-35..E-40 |
| COR-02 | "LPT solves assignment exactly" is FALSE — gaps up to 2,000 ms/commit (18.4 s/40 upper bound); scheduler = exact W<=2 + pass-bounded local search W>=3, fee-aware sweep | RESOLVED (VERIFIED ARITHMETIC) | E-70..E-78 |
| COR-03 | Empty-plan gate theta0 = 6.15% derived from wrong cost class; band 0.33-1.67%; gate default-OFF, re-derive with margin | RESOLVED (VERIFIED ARITHMETIC) | E-08/E-04; gate ON only after |
| COR-04 | Structural patch-class rules (non-Python, config, docs, binary handling) formalized — structural flag must be sound | REQUIRES PHASE 2 TESTING | E-17 structural corpus |
| COR-05 | Fail-safe enumeration keyed on /data/commits DIRECTORY (never on parsed commits) — missing_commit voids runs | RESOLVED (design rule, P0) | emitter contract battery g2 |
| COR-06 | Artifacts ID-keyed with live join + number validation (renumbered final tests.json = unknown_test voids runs) | RESOLVED (design rule, P0) | g2 + E-29 |
| COR-07 | A1 artifact completeness assertion (every build-time artifact accounted) | RESOLVED | build checks |
| COR-08 | Pre-committed drop-ladder for non-enumerated artifacts under a hardened UQ-23 audit reading | ACCEPTED RISK (documented posture) | none in Phase 1; posture executed if triggered |
| COR-09 | Priced expansion ladder for uncertainty widening (cost-documented conservatism) | ACCEPTED RISK | E-48/E-90 |
| COR-10 | Ops hardening: council sessions capped <= 2; g3 unwaivable; LANCE two-key activation | RESOLVED (procedural) | T0-T6 blueprint |
| COR-11 | Model-routing tier checks (premium only for judgment tasks) | RESOLVED (procedural) | routing matrix |
| COR-12 | Packaging/license gates (MIT, attribution, no vendoring, mode/readability audits) | RESOLVED | G1 + LICENSE_AUDIT.md |

## Rejected design elements (P10 verdict, verbatim enforcement)

Any patch->tests or kind->tests table (incl. answer-derived constants); runtime test
execution / instrumentation / modified xdist; runtime graph traversal + per-commit
incremental closures; merged super-graph or cross-layer intersection on safety layers;
LANCE default-ON; theta0 = 6.15% as a constant; "LPT is exact" claims; unconditional
empty plans; point-value batch budgets hard-coding 40/60; vendored research code;
premium models for mechanical tasks; > 2 council sessions; vector memory / graph
engines / agentic machinery inside the product image.

## Disagreements (P10 Stage B — preserved, not averaged)

12 registered disagreements across 7 lanes with evidence, resolution and residual
uncertainty: 13_DECISIONS_AND_RISKS/DISAGREEMENTS.md (copy of P10 14_). Per P11 §16
the orchestrator's master decision register supersedes; this archive does not assume
its lane recommendation wins.
