# Decision Ledger

| ID | Protocol | Decision | Evidence Class | Rationale |
| --- | --- | --- | --- | --- |
| DEC-001 | P01 | Keep all 3 candidate tracks open through P02–P10 | VERIFIED FACT | P01 governance prohibits assuming prior RWX preference before independent verification. |
| DEC-002 | P01 | Assign provisional `AGENT_01` (Systems Architecture & Track Evaluation Lead) | ASSUMPTION | Prompt left `[INSERT AGENT ID AND SPECIALIZATION]` blank; ready to re-tag if Central Orchestrator specifies `01–07`. |
| DEC-003 | P02 | Mark `SCORING.md`, `rules.md`, `protocol.md`, and starter archives as `UNRESOLVED` | VERIFIED FACT | Cloud sandbox could not fetch `?inline=1` doc URLs; rules prohibit inventing inaccessible contents. |
| DEC-004 | P02 | Preserve P01 archive and create `AGENT_01_PHASE1_P02.zip` checkpoint | VERIFIED FACT | P02 deliverable rules require preserving earlier P01 research intact. |
| DEC-005 | P02-v2 | Lock exclusive target to RWX — Blast Radius per Central Orchestrator directive | VERIFIED FACT | P02 v2.0 declares selection final; focus all intelligence on RWX. |
| DEC-006 | P03 | Target <140 s with strict 0-miss recall rather than chasing aggressive <135 s pruning | VERIFIED | Top 5 moved to 136.1–151.5 s at 15:02 IST, but unseen final commits carry 300 s miss penalty and 1.0 s tie grouping. |
| DEC-007 | P04 | Activate/Adapt 10 engineering skills; reject 20 UI/video/marketing/bloat skills | PUBLICLY AVAILABLE | Prevents harness bloat and keeps focus on AST/graph/verification tasks. |
| DEC-008 | P04 | Precompute eb11aec coverage/import/fixture/NameRTS maps once and commit (<5 MB) | VERIFIED FACT | Avoids 10m Docker build timeouts while staying 100% compliant with SRC-02. |
| DEC-009 | P05 | Clean-room implement NameRTS + coverage floor + Graham k* LPT in MIT code | VERIFIED FACT | ZJU-CTAG/NameRTS is Apache-2.0; clean-room implementation avoids relicensing conflict and adapts to test-ID granularity. |
| DEC-010 | P05 | Reject TCP (ISSTA 2024) and standalone ML PTS (Meta 2019) as primary selectors | VERIFIED FACT | TCP optimizes ordering (irrelevant to RWX) and ML PTS lacks 100% safety under 300s miss penalty. |
| DEC-011 | P06 | Adopt Claude Code + Headroom + Graphify (P0/P1) + DeepSeek Harness/Grok Build; defer custom platform & Hermes install | OFFICIALLY DOCUMENTED | Minimizes setup overhead (<75 min total) for ~28.5h remaining sprint while keeping strict Dev/Product separation. |
| DEC-012 | P07 | Select Arch G (Hybrid Test-Body Coverage + NameRTS + 4-Tier Uncertainty + k* LPT) as primary candidate, with Arch D+F+E as low-complexity fallback | ARCHITECTURE HYPOTHESIS | Balances zero-miss safety under 300s penalty with sub-file precision and optimal worker count. |
| DEC-013 | P07-v1 | Lock Hybrid 2 (score 8.85/10) as primary and Hybrid 1 (8.55/10) as low-complexity backup under Section 12 weights | ARCHITECTURE HYPOTHESIS | Separates k* LPT scheduling from selection and enforces 4-tier zero-miss safety. |
| DEC-014 | P08 | Separate Layer A (Build-Time `eb11aec` Precomputation) from Layer B (10-Module Acyclic Runtime) | ARCHITECTURAL DECISION | Moves ~95% CPU out of runtime `cpu_s` while staying 100% compliant with zero patch-to-failure tables. |
| DEC-015 | P08 | Use Python `int` bitsets + CSR adjacency lists instead of NetworkX/SQLite | ARCHITECTURAL DECISION | Guarantees `<150 ms` startup, `<100 MB` RAM, and `O(1)` bitwise union with zero external runtime deps. |
| DEC-016 | P08 | Lock pure-Python `sqlglot@eb11aec` for Layer A AST/bytecode inspection | VERIFIED | Official track spec warns `sqlglot[c]` (`mypyc`) disables dialect subclassing; keeps AST/bytecode consistent. |
| DEC-017 | P08 | Enforce M10 per-commit circuit breaker + M7 4-Tier Uncertainty Guard | ARCHITECTURAL DECISION | +300.0 s miss penalty makes Tier-4 fallback strictly dominant over risky pruning or unhandled exceptions. |
| DEC-018 | P09 | Require `missed_commit == 0` as hard veto gate ahead of precision/CPU optimizations | VERIFIED | +300.0 s miss penalty exceeds 2x the #1 leaderboard score (`136.1 s`). |
| DEC-019 | P09 | Gate Hybrid 2 over Hybrid 1 on `>= 3.0 s` net score gain in `EXP-E06` with `0` misses | ARCHITECTURAL DECISION | Prevents unnecessary NameRTS complexity if Hybrid 1 already clears target safely. |
| DEC-020 | P09 | Enforce `linux/amd64` 2CPU/4GB container for all official score & `cpu_s` measurements | VERIFIED | M4 Pro ARM64 timings do not reflect competition x86 bare-metal execution. |
| DEC-021 | P10 | MODIFY & SIMPLIFY PRIMARY: build Hardened Hybrid 1 first; gate Modified Hybrid 2 on EXP-03 (`0` misses, `>=3.0 s` gain) | HIGH-CONFIDENCE RISK | NameRTS 0.4% miss rate + ~26h sprint budget makes Hybrid 1 safer initial ship target. |
| DEC-022 | P10 | Apply COR-01..COR-05: enclosing-function coverage, disable sure-attr/SharedVar pruning, 3 flat indexes, stdout isolation | HIGH-CONFIDENCE RISK | Directly closes unexecuted-branch, shared-dict, and stdout-leakage failure modes. |
