# Nine-Part Architecture Mapping to RWX — Blast Radius

| Component | RWX Engineering Responsibility | Implementation Mechanism | Verification Gate (Phase 2) |
| --- | --- | --- | --- |
| **1. Council of Kangs** | Unseen-commit edge-case discovery & pruning safety audits | GPT, Claude, Kimi/DeepSeek independently propose `sqlglot` failure modes; resolve via `make sample` | 0 missed commits on 30 sample + 30 synthetic patches |
| **2. Hierarchical Orchestration** | Prevent duplicate edits & isolate experiments | Senior tier owns `DECISION_LEDGER`; Specialists own AST/Coverage/LPT; Execution runs git worktrees | Clean worktree merges; zero conflicting edits |
| **3. Research Integration** | Replace heuristics with proven Python RTS & packing | Implement NameRTS (`arXiv:2605.25356`), Ekstazi fallback, and Graham LPT (`SIAM 1969`) | Simulated CI seconds `< 145 s` with `0` misses |
| **4. 30-Skill Inventory** | Enforce TDD, minimal diffs, token & log compression | Activate/Adapt 10 verified engineering skills; reject 20 UI/video/marketing skills | Measurable token/context reduction; zero skill conflicts |
| **5. Harness & Loop** | Automate `PLAN->DELEGATE->EXECUTE->TEST->OBSERVE->REVIEW->IMPROVE` | Claude Code + Headroom + Graphify (interactive); DeepSeek Harness (batch sweeps) | Every loop logs `BENCHMARK_LEDGER` delta |
| **6. Graph Engineering** | Model `sqlglot` dependencies & agent DAGs | Precomputed `<5 MB` import, coverage, fixture, and NameRTS symbol graphs | Graph load `< 0.2 s`, runtime CPU `< 1.0 s` |
| **7. Dual-Layer Integration** | Enforce offline, zero-LLM, rule-compliant container | Strip all AI/MCP/network deps from `Dockerfile`; commit deterministic maps & selector | Clean `--network none --user nobody` container run |
| **8. Memory & State** | Single source of truth across 7 agents & models | Git-backed ledgers + `Claude-Mem` SQLite observation index | Zero stale-state overwrites across sessions |
| **9. Deterministic Control** | Gate merges on objective `make sample` benchmarks | Architect merges only commits with `misses == 0` and improved simulated seconds | Automated pre-merge `check` + `make sample` gate |
