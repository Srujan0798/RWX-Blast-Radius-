# AGENT ALLOCATION (P11 §10.E)

Authoritative ownership: 08_INTEGRATED_SYSTEM_DESIGN/16_AGENT_OWNERSHIP_MATRIX.md
(CORE1-7 / F8-F9 mapping). P10 minimum effective system (binding under the live clock):
AG-6 + AG-7 + AG-4 + AG-1 + part-time AG-3; <= 2 council sessions; premium models only
for judgment work (T-01 policy, T-16 thresholds, T-23 unseen-kind rules, AG-4 reviews).

| Role | Owner | Owns | Key gates |
| --- | --- | --- | --- |
| Chief architect | AG-1 | selector architecture, build/run phase split, final say within contract | AG-4 review + council adjudication |
| Technical planner | AG-2 | task DAG, integration gates, submission schedule, tie-aware ladder | gate checklist |
| Research authority | AG-3 | RULE_PROVENANCE (rule -> citation -> experiment), calibration B6 | every rule cites source + experiment |
| Red-team reviewer | AG-4 | challenges omission rules, audit boundary, unseen-kind risk; GATES EVERY SUBMISSION | written objection or pass |
| Static-analysis engineer | AG-5 | G1/G2/G5 maps from the pin; legality ledger | map vs replay miss=0 on sample |
| Selection algorithm engineer | AG-6 | decision program: parse -> changed files -> closure -> pack -> emit | local scorer validity + score target |
| Scheduler engineer | (AG-6 lane, M8) | worker-count sweep + exact/local-search assignment | kit anchors reproduced |
| Testing engineer | AG-7 | replay harness, CI amd64, regression tracking, submission records | harness reproduces kit ground truth first |

## Council lane mapping (P11 consolidation)

A1 -> AG-1/AG-2 adjacency (feasibility + strategy); A2 -> strategy inputs (competitive);
A3 -> AG-3; A4 -> AG-5; A5 -> orchestrator + AG-4 review lane; A6 -> AG-6 (M8/PIVOT);
A7 -> AG-4 + AG-7. Coordination rules: single-writer ownership; parallel-safe set
T0-T2 = AG-3 || AG-5 || AG-7 with AG-1/AG-2 converging; AG-6 joins at contract freeze
(T-08); AG-4 gates every advance; conflicts escalate to council adjudication, never
majority voting.
