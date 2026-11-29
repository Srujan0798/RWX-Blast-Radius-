# Nine-Part Architecture → RWX Responsibility Map

## Scope

This is a development/product placement map, not a requirement to deploy nine separate frameworks. The nine parts must operate as one system under one source of truth.

## 1. Council of Kangs

**RWX decisions worth high-tier independent reasoning:**
- Safety boundary for baseline-derived maps versus prohibited patch-to-failing-test memorization.
- Candidate dependency representations and the limitations of static analysis in Python.
- Conservative selection policy under the 300-second miss penalty.
- Worker allocation strategy under makespan + per-worker + global CPU cost.
- Interpretation of unseen-patch generalization risks.

**Method:** ask each model the same bounded question independently; require assumptions, proposed counterexamples, sources and a falsifiable test. Do not vote. Route disagreement into a small code/evaluator experiment. Model output is not evidence of algorithm correctness.

**Product placement:** none by default. Runtime LLM/API would conflict with offline execution and add unbounded latency/cost.

## 2. Hierarchical multi-agent orchestration

| Tier | Responsibilities | Acceptance gate |
|---|---|---|
| Chief architect (human/lead agent) | Scope, contracts, data flow, merge authority, stop/go decisions | Signed architecture/decision record |
| Senior research/review agents | Analyze difficult algorithms, source constraints, adversarial failure cases | Primary-source citations and explicit counterexample |
| Specialist engineers | Diff parsing, AST/import analysis, coverage maps, scheduling, packaging | Isolated branch + targeted tests |
| Execution workers | Bounded coding, fixture generation, doc extraction, lint/test runs | Reproducible command + artifact |
| Independent QA agent | Re-run tests, inspect output schema, find false negatives and resource violations | Separate clean worktree and report |

Parallelize independent research and modules with stable interfaces. Serialize: source contract → data structures → selector implementation → integrated scorer run → final packaging. Avoid multiple agents editing the same files.

## 3. Research-paper integration

Research is a source of hypotheses, not a substitute for pinned-repository facts. Use an evidence pipeline:

`paper claim → method summary → assumptions → RWX relevance → implementation sketch → measurable prediction → Phase 2 test`.

Core research topics: safe regression test selection, dynamic coverage contexts, static dependency analysis, program slicing, change impact, risk-based test prioritization, scheduling/resource allocation. See `08_RESEARCH_RESOURCE_MAP.md`.

## 4. Thirty skills/tools/plugins

- Engineering workflow skills: TDD, debugging, design, review, handoffs and bounded subagents.
- Code-understanding tools: graph extraction and codebase explanation.
- Project/memory tools: persistent context and spec/task workflows.
- Research tools: only for public papers and documentation.
- Design/video/marketing tools: no meaningful effect on code-scoring; do not activate.

Full row-by-row audit is `02_THIRTY_SKILL_AUDIT.csv`. Skill availability is not equivalent to installation or compatibility with every model host.

## 5. Harness and loop engineering

Development loop:

`Issue/spec → task DAG → isolated worktree → implement → focused tests → full local tests → static checks → scorer → benchmark record → independent review → merge`.

Required records: immutable commit hash, command, environment, exit code, stdout/stderr paths, score fields, CPU, memory, artifact size, reviewer and decision. Failed runs are retained, not overwritten.

A small project-specific harness is preferable to adopting multiple full agent platforms at once. Hermes Agent, ECC, DeepSeek Harness and Grok Build are reference implementations to compare; they are not all required dependencies.

## 6. Graph engineering

Candidate baseline graph schema:

- Nodes: source file, Python module, function/class definition, test node ID, test file, fixture, import package.
- Edges: `imports`, `defines`, `calls` (only when statically established), `covers` (from allowed baseline coverage), `uses_fixture` (from inspectable test metadata/collection).
- Derived index: path→module, symbol→source span, reverse import adjacency, test→covered source locations, source location→covering tests.

At runtime, parse the incoming diff, resolve changed files/symbols against the pinned-base graph, traverse relevant dependencies, and generate candidate tests. This is a hypothesis for Phase 2, not a proven winning design. Unknown/dynamic relationships must widen selection rather than silently claim no impact.

**Compliance:** build maps from the pinned base only where officially permitted. Do not store sample-answer mappings, patch hashes mapped to known failing tests, or change-pattern→failure-answer rules. Keep build logs, map provenance and schema auditable.

## 7. Dual-layer integration

| Capability | Development-time | Product-time |
|---|---|---|
| High-tier LLMs | Architecture/research/review | No runtime calls assumed |
| Agent swarms | Parallel code tasks | Not embedded |
| Skills | Instructions/checklists | Not runtime code |
| MCP/plugins | Access public docs/Git/IDE tools | No network/plugin dependency |
| Harness | Worktrees, test, scorer, traces | Small deterministic CLI/entrypoint |
| Graphs | Inspect and discuss architecture | Static baseline graph/index where allowed |
| Memory | Git logs and agent context | Immutable compact maps only |
| Orchestration | Task DAG/state/gates | Bounded program flow only |

## 8. Memory and state engineering

Authoritative state lives in the project repository:
- `PROJECT_STATE.md`: objective, contract, current commit, current score, next action.
- `DECISIONS.md`: alternatives, source, selected choice, rejected options, reconsideration condition.
- `RESEARCH_LEDGER.csv`: paper/source, claim, limits, potential method and verification.
- `EXPERIMENT_LEDGER.csv`: commit hash, command, container digest, input ID, score components, CPU/memory and artifact hash.
- `TASKS.md` or issue tracker: owner, dependencies, acceptance criteria and status.

Claude-Mem or other memory tooling can assist retrieval but must never be the only storage for facts, experiment outcomes or decisions.

## 9. Deterministic orchestration/control

Use a small state machine such as:

`DISCOVERED → SPECIFIED → ASSIGNED → IMPLEMENTED → TESTED → BENCHMARKED → REVIEWED → INTEGRATED`.

Failure states: `BLOCKED`, `REJECTED`, `NEEDS_EVIDENCE`. State changes require a corresponding artifact or command result. Only the integration authority can merge. Any retries are bounded and logged. Product runtime itself must remain deterministic, offline and bounded.

## Integration rule

A capability is approved only if it has (a) named RWX responsibility, (b) clear development/product placement, (c) acceptable license/security/compatibility, (d) low enough integration cost, and (e) a Phase 2 verification method.
