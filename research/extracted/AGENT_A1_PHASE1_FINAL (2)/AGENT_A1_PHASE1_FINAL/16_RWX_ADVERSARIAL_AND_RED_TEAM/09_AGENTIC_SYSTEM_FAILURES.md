# Agentic system failure analysis

The nine-part operating architecture is development infrastructure. None of it belongs in the submitted runtime unless independently shown to be necessary and compliant; the current recommended product needs no agents, network or model calls.

| Failure | Cause | Control |
|---|---|---|
| Coordination overhead | too many model round-trips / overlapping tasks | route only high-impact decisions to council; single owner per module |
| Conflicting implementations | parallel writes to shared interfaces | architecture owner freezes contracts; branch isolation; integration gate |
| Context loss / stale memory | duplicated or outdated decision records | append-only decision log, dated source snapshots, explicit supersession |
| Bad model routing | cheap model handles high-risk compliance or math | tier by task risk; independent verification of score/compliance |
| Recursive delegation | no depth, budget or ownership limits | bounded delegation depth, task budget, explicit stop conditions |
| Tool/skill mismatch | assumption that catalogued repo is installed/compatible | verify source, install status, license and environment before activation |
| Superficial code review | generated code passes lint but violates semantics | tests, differential behavior checks, mutation/adversarial cases |
| Integration drift | workers use different API/data contracts | schema-first interfaces, contract tests, serialized integration ownership |
| Duplicate implementation | multiple agents solve same task | task DAG with unique owner and deliverable |
| Overengineered control plane | orchestration costs exceed selection improvement | minimum effective system: planner, two or three specialists, integrator, adversary; council on decisions only |

## Minimum effective local operation

Keep seven assigned roles because the operation is organized around seven workstreams, but roles can be idle or combined only at an approved handoff—not by deleting council seats. For a deadline-constrained implementation, use: chief architect/integrator, static-analysis specialist, graph/index specialist, selector specialist, scheduler specialist, testing/measurement specialist, independent red-team/release reviewer. Invoke multiple foundation models only for architectural, compliance or unresolved evidence questions; do not call every model for every code edit.

## Product boundary

Build-time metadata generation may use allowed public baseline data. At runtime the selector should be deterministic, offline, single-process where practical, bounded, and free of cloud models, MCP, agent frameworks, telemetry or remote memory.
