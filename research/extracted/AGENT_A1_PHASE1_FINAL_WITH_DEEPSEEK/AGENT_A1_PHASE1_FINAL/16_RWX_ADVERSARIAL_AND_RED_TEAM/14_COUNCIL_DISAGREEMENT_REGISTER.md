# Council disagreement register — A1 branch

## Scope limitation

The P10 protocol calls for seven agents to exchange reports and for each to challenge two peer conclusions. A2–A7 reports were not present in this branch at the time of P11. It would be false to attribute peer arguments or claim the cross-agent challenge gate passed. The entries below are **A1 internal challenges** against the prior P07/P08 design and must not be presented as the full council record.

| ID | Prior A1 claim | Counterclaim | Evidence / reasoning | Required experiment | Status / action |
|---|---|---|---|---|---|
| D-01 | Enrich with AST/name graph early | Permission and CPU costs uncertain; permitted maps are safer first step | Official page specifically names coverage/import/fixture maps; broader artifact permission not explicit | EXP-013 + feature ablation | REQUIRES PHASE 2 TESTING; gate enrichment |
| D-02 | Combined graph improves propagation | Mixed edges can amplify spurious links or hide provenance | Graphs have different semantics and confidence | EXP-005/006 | ACCEPTED RISK; separate indexes |
| D-03 | LPT k sweep is sufficient scheduler | LPT optimizes makespan approximation, not total score including CPU | full objective = max load + 2k + charged CPU | EXP-010 | REQUIRES PHASE 2 TESTING |
| D-04 | zero sample misses supports safety | 30 samples cannot prove unseen structural generalization | sample labels cover only known failing IDs | EXP-001/019 | ACCEPTED RISK; maintain fallback |
| D-05 | seven-agent council provides higher quality | invoking all models for routine tasks creates coordination and context overhead | no measured net benefit in Phase 1 | EXP-016 / time-boxed trial | SIMPLIFY OPERATING MODEL, retain seven roles |

## Required council action

Chief orchestrator should import actual A2–A7 reports, append their exact claims and citations, and run the specified challenges. Do not overwrite these A1 self-challenge entries or fabricate consensus.
