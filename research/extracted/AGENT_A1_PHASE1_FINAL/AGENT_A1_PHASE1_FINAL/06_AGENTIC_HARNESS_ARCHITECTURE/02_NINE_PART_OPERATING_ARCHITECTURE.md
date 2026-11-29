# Nine-Part Operating Architecture (9-Layer Synthesis)

1. **Layer 1 — Command & Decision Authority:** Central Chief Architect (`A1`) owning `PROJECT_STATE.md`, `DECISION_LEDGER.md`, and `main` branch merges.
2. **Layer 2 — Multi-Model Intelligence Council (Mode 1):** GPT, Claude, and DeepSeek/Grok reason independently on high-stakes `sqlglot` edge cases; disagreements resolve via `make sample` experiments, never majority vote.
3. **Layer 3 — Hierarchical Agent Runtime (Mode 2):** 4-tier hierarchy (Chief Architect -> Senior Specialists -> Execution Workers -> Verification Agents) in isolated git worktrees.
4. **Layer 4 — Skill, Tool & Plugin Registry (Mode 4):** Dynamic activation of 10 audited engineering skills; 20 irrelevant skills blocked.
5. **Layer 5 — Harness & Execution Environment (Mode 5):** Claude Code + Headroom + Graphify (interactive), DeepSeek Harness (batch).
6. **Layer 6 — Memory & Project State (Foundation 8):** Git-backed Markdown/CSV ledgers + `Claude-Mem` SQLite index.
7. **Layer 7 — Task Graph & Event Orchestration (Mode 6 + Foundation 9):** Lightweight `TASK_GRAPH.md` DAG; cycle-free dependencies; max 3 retries before escalation.
8. **Layer 8 — Evaluation & Observability:** Every iteration logs `BENCHMARK_LEDGER.md` (misses, simulated CI s, CPU s, peak RAM).
9. **Layer 9 — Product Engineering & Integration (Mode 7):** Strictly offline, deterministic `eb11aec` maps + Python/Rust selector + LPT scheduler inside `linux/amd64` Docker.
