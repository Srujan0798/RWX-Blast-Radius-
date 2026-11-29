# Graph and Task Orchestration

## Two separate graph domains

1. **Development task DAG:** controls agent task dependencies and integration sequencing.
2. **Product-time RWX analysis graph:** any permitted baseline-derived source/test dependency and coverage structures used by the selector.

Do not mix the two graphs or serialize development agent state into the submitted product.

## Development DAG schema

Node: task ID, owner, reviewer, artifact, state, resource requirements, budget.  
Edges: `depends_on`, `blocks`, `reviews`, `produces`, `consumes`.

Scheduling:
- task becomes READY only when dependencies are ACCEPTED;
- allocate worktree and CPU/memory budget before dispatch;
- prioritize critical-path tasks and tasks with high uncertainty/score impact;
- allow independent research/review/implementation work to parallelize;
- serialize shared-file edits and constrained benchmark runs;
- detect cycles and require explicit reason + bounded loop for intentional cyclic workflows.

## Recommended data structure

Use an adjacency-list DAG for task execution; the expected graph is small and relatively static. SQLite indexes dependencies and statuses. A heavyweight graph database or general-purpose graph runtime is unnecessary. Add topological ordering and cycle detection only.

## Product graph boundary

Research in P05 supports candidate baseline structures such as import, definition/use, test/coverage and fixture relationships. Exact permitted artifacts must be checked against official rules. Product graph should be:
- built from pinned baseline source and permitted baseline test execution/metadata;
- provenance-tagged with base commit and tool versions;
- static and reproducible at build time;
- loaded as local immutable data at runtime;
- updated only by deterministic patch-to-node impact analysis;
- free of patch-to-failing-test memorization or hidden-answer lookup tables.

The product graph design is owned by the algorithm workstream, not the agent-control DAG.

## Failure propagation

A failed prerequisite blocks dependents, but does not corrupt the whole DAG. The orchestrator creates a child remediation task or marks downstream work blocked. A7 can block merge; only A1 can resolve or accept a documented risk.
