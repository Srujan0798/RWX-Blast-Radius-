# Nine-Part Operating Architecture — RWX Engineering

## Architecture principle

Nine capabilities are not nine independent platforms. They are **nine responsibilities** composed into a single controlled workflow. Seven are operating modes; two are foundations that keep the system coherent.

| ID | Capability | Primary responsibility | Inputs | Outputs | RWX application | Layer |
|---|---|---|---|---|---|---|
| M1 | Council of Kangs | Independent model reasoning and criticism | Decision brief, evidence bundle, alternatives | Separate proposals, disagreements, confidence, tests to resolve | Compare selector/safety/scheduling hypotheses; red-team uncertain dependencies | Development only |
| M2 | Hierarchical orchestration | Delegate bounded tasks by expertise and risk | Task DAG, contracts, model/tool registry | Owned work, artifacts, status and review records | Static-analysis, test-map, scorer, performance and verifier workstreams | Development only |
| M3 | Research integration | Convert papers/docs to falsifiable engineering experiments | Source corpus, citations, official rules | Method summaries, assumptions, experiment specs | NameRTS ideas, slicing, coverage, RTS, scheduling research | Development only; selected algorithms may be implemented in product |
| M4 | Skills/tools/plugins | Load reusable procedures and external tools only when needed | Task class and compatibility metadata | Activated skill/tool with version and permissions | TDD, debugging, code search, Python analysis, reviewer checklists | Development only |
| M5 | Harness/loops | Execute bounded work and verify outcomes | Task contract, repo/worktree, test command | Patch, logs, test report, traces, status | Code/build/test/review iteration; avoid unbounded self-improvement | Development only |
| M6 | Graph engineering | Model task dependencies and product relationships | Source metadata, coverage, import/name edges, task dependencies | DAGs, adjacency maps, reachability and impact candidates | Project DAG in control plane; permitted baseline code/test maps in selector | Both, with separate graph artifacts |
| M7 | Dual-layer integration | Enforce boundary between tool-rich development and offline product | Architecture and official RWX requirements | Dependency allowlist and product boundary | No live LLM/MCP/harness; only necessary deterministic selector/scheduler | Boundary control |
| F8 | Memory/state engineering | Preserve authoritative knowledge and execution state | Decisions, source facts, task results, runs | Versioned records, searchable history, state snapshots | Git Markdown/YAML; SQLite task/run index; JSONL event stream | Development only |
| F9 | Deterministic control plane | Decide what/when/who/dependencies/acceptance | DAG, state, resources, policies | State transitions and integration decisions | Single-writer orchestrator, retries, gates, artifact integrity | Development only |

## Relationship of the nine components

- M1 supplies alternatives, but F9 owns the decision state.
- M2 allocates tasks, but F9 enforces ownership and dependencies.
- M3 supplies methods, but M5 and the official scorer validate them.
- M4 equips an agent, but it does not grant additional permissions.
- M5 runs work, but cannot accept its own changes without independent gates.
- M6 represents relationships, but does not itself make an unsafe test selection safe.
- M7 forbids development-time dependencies from leaking into the product.
- F8 preserves evidence, but memory never outranks the pinned source, official rules or actual benchmark.

## Minimum viable composition

For the current buildathon, implement no generic multi-agent platform. Use:

- Existing primary coding host for subagents, tool use and coding.
- Git worktrees for write isolation.
- YAML/JSON task contracts and a simple task DAG.
- SQLite for task/attempt/run metadata.
- Markdown for durable architecture, decisions and risk registers.
- JSONL for event logs.
- Shell/Python scripts for deterministic validation.
- Official scorer and runtime image as the final authority.

## Failure principle

AI model output is an untrusted proposal. Only deterministic acceptance checks and designated human/architect approval can move an artifact to `ACCEPTED` or merge it to the integration branch.
