# Seven-Agent Responsibility Matrix

| Agent | Tier | Primary RWX Ownership | Parallelizable? | Conflict Prevention |
| --- | --- | --- | --- | --- |
| **A1 — Strategic Architect** | Senior | Scope, `PROJECT_STATE`, merge gates, final commit lock | Orchestrates | Sole merge authority to `main` |
| **A2 — Research & Algorithm Lead** | Senior | NameRTS, Ekstazi fallback, LPT/MULTIFIT math | Yes (research) | Writes to `RESEARCH_LEDGER` only |
| **A3 — Adversarial Reviewer** | Senior | Council critique, synthetic unseen-commit traps, rule compliance | Yes (review) | Read-only on worker branches |
| **A4 — Graph & Coverage Engineer** | Specialist | `eb11aec` coverage, import, fixture & NameRTS symbol maps | Yes (worktree) | Owns `/maps/` build scripts |
| **A5 — Static Analysis & Selector Eng.** | Specialist | Patch diff parser, AST symbol extractor, conservative fallback | Yes (worktree) | Owns `/selector/` |
| **A6 — Scheduler & Perf Engineer** | Specialist | Optimal `k*` LPT/MULTIFIT packer, CPU & memory profiling | Yes (worktree) | Owns `/scheduler/` |
| **A7 — Benchmark & Docker Ops** | Execution | `linux/amd64` Dockerfiles, `make sample`, `nobody`/RO-disk tests | Sequential on scorer | Owns `BENCHMARK_LEDGER` |
