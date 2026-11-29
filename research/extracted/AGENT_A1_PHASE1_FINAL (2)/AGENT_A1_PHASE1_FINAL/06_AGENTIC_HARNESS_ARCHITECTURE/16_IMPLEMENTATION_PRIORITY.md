# Implementation Priorities — P0 to P3

## P0 — Required for immediate reliability

1. **One primary coding harness** already installed/configured; do not change hosts during build unless the current one blocks essential work.
2. Canonical Git repo, protected integration branch, and separate worktrees for concurrent code owners.
3. Root `AGENTS.md` or host-equivalent with scope, commands, offline product boundary and no-lookup rules.
4. Task contracts, owner/reviewer fields, dependencies and explicit time/iteration budgets.
5. Deterministic test/build/scorer wrapper and run manifest.
6. Schema/lint/test acceptance hooks or wrapper scripts.
7. Single authoritative decision/project state and append-only execution log.
8. Least-privilege permission policy and explicit network boundary.

## P1 — High-value accelerators

1. Selective TDD/debugging/review skills (choose a compatible, non-duplicative subset).
2. Read-only codebase exploration subagent.
3. Static-analysis specialist and graph specialist on separate worktrees.
4. Independent adversarial review model for high-risk selection/fallback changes.
5. Lightweight project task DAG and SQLite index.
6. Benchmark summary automation and run comparison.
7. Baseline source map/coverage map derivation with provenance and official rule review.

## P2 — Optional, only if already available or measurably useful

1. Graphify code graph as a navigation aid; compare against AST/import-derived ground truth.
2. Hermes Agent for separate research/automation profile.
3. OTel collector/tracing UI, only if JSONL is insufficient.
4. Additional external reviewer model.
5. Skill memory/semantic retrieval over papers if source search becomes bottleneck.
6. Scripted headless CLI tasks if one host supports stable JSON output.

## P3 — Defer / reject for this competition window

- Installing a new general-purpose agent platform solely for experimentation.
- Making DeepSeek Harness preview a critical dependency.
- Running four harnesses as co-equal orchestrators.
- Building a bespoke multi-agent framework with a GUI.
- Vector database/knowledge graph memory service absent a retrieval bottleneck.
- All 30 skills loaded at once.
- Non-RWX design, video, marketing or presentation tools.
- Autonomous recursive loops with no iteration/time/cost cap.
- Remote MCP/network/API dependencies in final product runtime.

## Stop rule

Any infra task that does not produce a testable benefit in one bounded work session is paused. The team returns to official-scoring work. The harness must reduce time-to-accepted-code or regression risk; its size is not a success metric.
