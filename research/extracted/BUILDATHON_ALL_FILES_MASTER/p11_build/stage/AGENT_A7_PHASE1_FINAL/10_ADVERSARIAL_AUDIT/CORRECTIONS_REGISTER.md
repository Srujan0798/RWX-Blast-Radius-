# CORRECTIONS REGISTER — P11 §9 (P10 CORRECTIONS INTEGRATED)

The authoritative register is `01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/16_RWX_ADVERSARIAL_AND_RED_TEAM/15_ARCHITECTURE_CORRECTIONS.md`
(12 corrections with triggering findings, required changes, validating experiments, priorities
and costs, plus 6 reaffirmed simplifications and 6 rejected proposals). The P11 layer below
records each correction's integration status into this package's documents.

| ID | Component | Correction (abridged) | Where integrated | P11 classification |
| --- | --- | --- | --- | --- |
| COR-01 | A5 name graph | strict Visible scoping; ambiguity → module-tier widening; never narrow on unresolved binding | PRIMARY component I; AN-4 | RESOLVED (design); E-122 validates |
| COR-02 | Scheduler | LPT not exact; exact W≤2 (ms-bitset subset-sum); pass-bounded local search W≥3; fee-aware argmin; CPU < 5 ms/commit | SCORING_MODEL §10; AN-7; component K/L | RESOLVED (VERIFIED ARITHMETIC) |
| COR-03 | AEGIS gate | θ0 from actual defensive-plan cost; band 0.33–1.67%; OFF by default; never unconditional empties | FALLBACK_LADDER; AN-9; lever L4 | RESOLVED (derivation corrected); re-run validates |
| COR-04 | R-rules | new-file parent-package chain; rename-as-delete+add closure incl. module-path strings; delete closure | FALLBACK_LADDER wall item 6 | RESOLVED (design); E-136/137/152 validate |
| COR-05 | Fail-safe | enumerate `/data/commits` DIRECTORY first; every file gets a line; parse-fail → safe plan | component M; DATA_FLOW I2 | RESOLVED (procedure) |
| COR-06 | Artifact keying | key maps by test-ID string; live number join; validate every emitted number | I1/I2/I3; ADR-011 | RESOLVED (procedure) |
| COR-07 | Build completeness | collected tests == tests.json entries; structural fill for record-less tests | component A/F; AN-1 | RESOLVED (design); E-131/E-45 validate |
| COR-08 | Artifact set posture | pre-committed drop-ladder under audit doubt (UQ-23): three-enumerated-maps posture | component O; BACKUP policy; OQ-4 | ACCEPTED RISK (managed) |
| COR-09 | Expansion rungs | every rung quotes its measured cost class | FALLBACK_LADDER; AN-6 | RESOLVED (design) |
| COR-10 | Dev ops | council ≤2 sessions; gate g3 unwaivable; LANCE two-key activation | AGENT_ALLOCATION agreements; K12 | RESOLVED (process) |
| COR-11 | Model routing | premium models only for judgment work; tier checks in task records | AGENT_ALLOCATION; TASK_DAG model tiers | RESOLVED (process) |
| COR-12 | Packaging/license | NOTICE/attribution for unidiff; coverage.py license check; third-party identifier grep | LICENSE_AUDIT; SUBMISSION_CHECKLIST | RESOLVED (procedure) |

## Reaffirmed simplifications (P10, adopted)

Single runtime process (stdlib + unidiff, zero subprocesses); no runtime graph traversal
(build-time full closures + runtime set intersection); per-layer indexes unioned at selection
with audit provenance (no merged super-graph); symbol graph stays an A2 view; runtime test
execution rejected (charged CPU + wall + flakiness); Mode-7 wall — zero agentic machinery in
the image.

## Rejected proposals (council, retained for the record)

Drop the import layer (fails differently than coverage — unsafe); parallel runtime parsing
(wall-only gain, CPU sums); runtime probes/xdist/instrumentation (contract + CPU + validity);
deeper L2 context gates for precision (safety must not depend on them); convergent local
search in the scheduler (CPU risk for marginal seconds); vector memory/graph engines in dev ops
(cost without decision value).
