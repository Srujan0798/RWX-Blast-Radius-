# 16 — Implementation priority (P0–P3)
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Total infrastructure budget: ≈ 1.25 h** (T0 0.5 h + N0 0.75 h) out of ≈ 27 h left at 12:40 UTC. Everything below P1 waits for measured need.

## P0 — essential (without these, implementation becomes unreliable)
| Item | Time | Why | Evidence |
| --- | --- | --- | --- |
| T0 checks: CC version, 2 worktree subagents, deny hook blocks a `kit/` write, Codex review round-trip, Docker amd64 under scorer flags, GH x64 job | 0.5 h | every runtime claim in P06 is UNTESTED until this | P04 file 14 |
| git repo with protected `main`, `agent/<id>` branches, tags at gates | in N0 | single source of truth; rollback | 09 |
| CLAUDE.md/AGENTS.md (< 200 lines) + `rwx-task-protocol` skill | in N0 | known state and contract for every agent | S-133, S-156 |
| `ops/taskgraph.json` + `taskgraph.py` (already built) | 5 min to copy | what/when/who/depends/accepted | E-P6-3 |
| `guard.py` PreToolUse hook (path ownership, kit deny, no main push) | in N0 | prevents silent overwrites and compliance accidents | S-131 |
| `.claude/settings.json` (deny rules, sandbox + `failIfUnavailable`, bypass disabled, concurrency 3, depth 1, auto memory off) | in N0 | safety and resource limits | S-134, S-135, S-130 |
| acceptance command in every card; eval harness (N8) | product DAG | tests decide (D-33) | S-160, S-163 |
| boundary test (15) | in N1 | the product must not contain dev layers | D-34 |

## P1 — high-value accelerators
| Item | Time | Why |
| --- | --- | --- |
| 5 subagent definitions (A3–A7) | 20 min | parallel streams; peak useful parallelism is 3 (E-P6-3) |
| 4 copied Superpowers skills + `rwx-eval-run`, `rwx-review`, `rwx-compliance-check` | 20 min | TDD/verification discipline; review consistency |
| `log_event.py` hook + `ops/costs.csv` from `total_cost_usd` | 15 min | observability and reliability ledger |
| Codex `exec` read-only reviewer script | 10 min | cross-family review (S-162, S-165) |
| GH Actions jobs: unit, eval, boundary, x64 timing | in N1/N10 | regression detection, native CPU numbers |
| E-P4-3 model calibration (≤ 45 min) | at T0 | evidence-based routing |

## P2 — optional (only if slack exists)
| Item | Condition |
| --- | --- |
| Graphify cross-check (S08) | E-P4-6 passes and A3 has slack (N3 has 0 slack, on the critical path) |
| `reliability.csv` automation script | after ≥ 10 completed tasks |
| OTel export (S-140) | if costs.csv proves insufficient |
| Headroom (S16) | only after a recorded context-overflow incident |
| diagram-design skill | if a docs node asks for an SVG |
| N11 dynamic verification | if G2 leaves ≥ 2 h slack |

## P3 — deferred (do not build in Phase 2)
| Item | Reason |
| --- | --- |
| graph engine (LangGraph-style), SQLite Kanban daemon | 20 nodes, one writer; JSON + validator suffices (E-P6-3, D-31) |
| CC agent teams | experimental, ~7× tokens, overwrite risk (S-137, S-139) |
| Hermes Agent / DeepSeek Harness installs | drift; preview "not production-ready" (S-150) |
| standing multi-model council / debate rounds | debate ≈ voting gains; no expected-correctness gain (S-163) |
| vector memory, knowledge-graph memory, Claude-Mem | no retrieval problem at this scale (09) |
| plugins and MCP servers | hooks on global events; outside sandbox (06) |
| generalized agent platform of any kind | protocol §13 rule; time |
