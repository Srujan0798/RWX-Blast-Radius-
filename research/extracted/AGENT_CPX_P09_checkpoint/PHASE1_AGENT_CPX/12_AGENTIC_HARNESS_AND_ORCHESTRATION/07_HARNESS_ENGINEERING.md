# 07 — Harness engineering
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Specified harness:** Claude Code (primary) + Codex CLI (reviewer) + our two hooks and `taskgraph.py`, configured from files in the dev repo. Patterns borrowed from other harnesses are cited at the point of use. Everything about runtime behaviour is OFFICIALLY DOCUMENTED and becomes verified only at the T0 check.

## A. Execution environment
| Aspect | Design | Source |
| --- | --- | --- |
| Shell execution | CC Bash tool inside the CC sandbox (`sandbox.enabled: true`); network allowlist empty except during the setup task (PyPI/GitHub) | sandbox covers shell only; network via proxy with allowlist (S-135) |
| Tool calling | built-in Read/Grep/Glob/Edit/Write/Bash; no MCP (06 D) | S-130 |
| Filesystem | each worker writes only in its worktree **and** only its `outputs` paths (guard hook); `filesystem.denyRead` for `~/.ssh`, `~/.aws` | S-135 says the default read policy allows these |
| Isolated workspaces | `isolation: worktree` per subagent; fallback `git worktree add` by hand (measured 0.13–0.15 s, 17.4 MB per worktree, E-P6-4) | S-130, E-P6-4 |
| Permissions | `permissionMode: acceptEdits` for workers (edits inside worktree); `permissions.disableBypassPermissionsMode: "disable"` in project settings; `deny` rules for `kit/**` | S-134 |
| Resource restrictions | ≤ 3 concurrent workers; depth 1; ≤ 2 full test runs at once; product tests under `docker run --cpus 2 --memory 4g --network none --read-only` (P04) | D-32, E-P6-3, E-P6-4 |

## B. Agent lifecycle
| Stage | Mechanism | Pattern source |
| --- | --- | --- |
| Initialization | session loads CLAUDE.md (< 200 lines) and the task card. Scripted runs use `claude -p` **without** `--bare`, and only inside our own repo, because `--bare` skips hooks, skills, subagents and CLAUDE.md and needs `ANTHROPIC_API_KEY` instead of the subscription login (S-138). **Never** run `claude -p` without `--bare` inside a third-party tree (kit, cloned skill repos): there a `-p` session runs the project's hooks and `.mcp.json` "even in a folder you've never trusted", with no trust dialog (S-138; R-41) | S-133, S-138 |
| Planning | A1 with `writing-plans` skill; plan = task-graph nodes, validated by `taskgraph.py` | S-155 orchestrator-workers |
| Task assignment | A1 sets status `ready`→`running` with owner; one task per owner (simulation constraint) | Hermes Kanban claim lock (S-149) |
| Tool execution | inside worktree; guard hook checks every write | S-131 |
| Completion | **never by the agent's claim alone**: acceptance command exit 0 + reviewer ≠ owner → `review`→`done`; "done" = merged | Hermes: "A commit or diff alone never automatically completes a task" (S-149); Huang et al. (S-160) |
| Failure handling | acceptance fail → `failed`; maxTurns partial → `failed`; rate limit → requeue without counting | Hermes exit 75/78 (S-149) |
| Recovery | fresh context + smaller card; worktree discarded; event log replay reconstructs state | DSH event-sourced log (S-150) |

## C. Agent capabilities
| Capability | Setting |
| --- | --- |
| Skills | 8 project skills (06 A); no user/plugin skills |
| Hooks | 2 (06 C) |
| Subagents | 5 definitions (A3–A7) in `.claude/agents/`; A2 is a Codex process, not a CC subagent |
| Memory | CLAUDE.md + git; **auto memory off** (`autoMemoryEnabled: false` or `CLAUDE_CODE_DISABLE_AUTO_MEMORY`, S-130/S-133); subagent `memory:` not set |
| Context management | auto-compaction default; subagents return ≤ 2,000-token summaries; logs on disk read with `rg/head/tail` (S-157) |
| Tool routing | by subagent `tools:` field per role (A2-like read-only roles: Read, Grep, Glob) |
| Model switching | per subagent `model:` field; changed only by A1 after E-P4-3 or the reliability ledger (13) |

## D. Observability
| Signal | Source | Stored |
| --- | --- | --- |
| execution trace | `log_event.py` hook lines (tool, exit, files, agent) | `ops/events.jsonl` (git) |
| tool-call records | same; CC transcripts stay local | events.jsonl |
| error reports | PostToolUseFailure + failing test names (`pytest -rf`) | task comment + events |
| task history | state transitions validated by `taskgraph.py --log` | events.jsonl |
| tokens / cost | `claude -p --output-format json` → `total_cost_usd` per scripted run (S-138); interactive: `/cost`; optional OTel (S-140) | `ops/costs.csv` |
| resources | `/usr/bin/time -l` (macOS) on test runs | bench/ |

## E. Continuous improvement (bounded, evidence-driven)
- **Feedback:** every task ends with an acceptance result. That result is the only learning signal; self-assessment is not used (S-160).
- **Automated evaluation:** `eval/run.py` on the held-out corpus for every selector candidate (N8).
- **Regression checks:** every merge reruns the eval and the unit tests. Any rise in misses blocks the merge.
- **Reflection:** after a failed task, the worker writes a 3-line root cause (systematic-debugging). A1 decides whether it becomes a CLAUDE.md rule. At most 1 rule is added per incident, and CLAUDE.md stays under 200 lines.
- **Procedure refinement:** a change to a skill or card template must cite ≥ 2 incidents in the reliability ledger (13). Hermes-style self-modifying skills are **rejected** because they cause drift (01).
- **Reusable workflows:** the 4 loop templates in 08 are the only workflows. A new one requires a demonstrated repeat.

## Harness patterns: adopted vs rejected
| Pattern | From | Decision |
| --- | --- | --- |
| worktree per worker | CC, Hermes, Grok | ADOPT |
| PreToolUse blocking guard | CC, Grok, Hermes shell hooks | ADOPT |
| claim lock + heartbeat + dispatcher | Hermes Kanban | ADOPT conceptually (a JSON file + A1 is the dispatcher; no daemon) |
| rate-limit requeue vs terminal circuit breaker | Hermes (75/78) | ADOPT |
| event-sourced session log | DSH | ADOPT as JSONL |
| `/goal` judge-model loop | Hermes, Codex | REJECT as the stopping authority; tests are the judge |
| Mixture-of-Agents aggregation | Hermes provider; MoA paper (S-166): 65.1 % vs 57.5 % on AlpacaEval 2.0, a chat-quality benchmark | REJECT for code (not transferable; cost) |
| agent teams with mailbox | CC (experimental) | REJECT (S-137) |
| self-improving skills + curator | Hermes | REJECT (drift) |
| Agentless fixed pipeline | Xia et al. (S-167): 32.00 % on SWE-bench Lite at $0.70 with a 3-phase pipeline | ADOPT as the principle: fixed workflows over free-roaming agents where the path is known |
