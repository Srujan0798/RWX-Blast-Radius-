# Memory & Context Engineering (Source-of-Truth)

- **Authoritative State (Git-Backed):** `PROJECT_STATE.md`, `TASK_GRAPH.md`, `RESEARCH_LEDGER.md`, `BENCHMARK_LEDGER.md`, `DECISION_LEDGER.md` in `/governance/`.
- **Cross-Session Index:** `CLAUDE.md` (pinned rules, `< 200` lines) + `Claude-Mem` SQLite observation index (`~/.claude-mem/`).
- **Conflict Rule:** No agent may alter architecture without a `DECISION_LEDGER.md` entry signed by `A1`.
