# Preferred Architecture for Phase 2 — G-Lite Conservative Hybrid

## Recommendation

Implement G as a staged experiment, but the first build should be **G-Lite**: Architecture A comparator + D's union of permitted coverage/import/fixture and static element evidence + E's categorical fallback + F's independent scheduler. Add a richer C-style name graph only after the simpler layers work and the legality/resource gates are clear.

## Product dataflow

1. **Build-time:** inspect only the pinned baseline; generate permitted coverage/import/fixture maps; parse Python source and build source-span/AST element indexes. Optionally create a static name-definition/use graph if confirmed compliant. Store compact IDs, deterministic adjacency and reverse postings. Generate manifest with source commit, interpreter, parser version and checksums.
2. **Runtime:** parse each diff; normalize file paths; map changed spans to baseline elements; query evidence maps; union test postings; apply uncertainty fallback; validate IDs; schedule across selected workers; emit one exact JSON line per commit.
3. **Safety:** unknown syntax, missing maps, dynamic features, unresolved new/deleted symbols, global import/config effects and parser failure widen selection. No probabilistic threshold initially.
4. **Scheduling:** compare k=1..8 using same selected test set, deterministic LPT/greedy alternatives, and measured whole-container CPU. Do not assume eight is best.
5. **Observability:** stderr-only structured logs may be used if permitted by runtime; stdout remains machine-readable submission output only.

## What crosses from development to product

**Cross only if required and compliant:** compact static maps, source element index, test postings, selection/scheduling algorithms, deterministic validator.  
**Stay development-only:** GPT/Claude/Kimi, subagents, Claude Code/Hermes/DeepSeek/Grok harnesses, MCP, skills, research retrieval, vector databases, project memory, Git worktrees and experiment orchestration.

## Activation gates

- Gate 0: reproduce official scorer and environment.
- Gate 1: A baseline emits valid output and establishes score.
- Gate 2: D evidence union improves score or gives measurable safety without invalidating constraints.
- Gate 3: E fallback preserves safety under edge-case tests.
- Gate 4: F worker sweep improves whole-run score.
- Gate 5: C/G graph complexity beats simpler alternatives on held-out commits and stays within resource limits.

## Decision if evidence disagrees

Prefer simpler A/D/E/F composition if it has better reproducible score than full G. Remove graph detail, not correctness guardrails. If any candidate misses a failing test on held-out sample, inspect it; widen or revert. Do not assume zero sample misses certifies unseen safety.

## Strongest argument against this recommendation

The combined selector may be unnecessarily elaborate for a 30-commit sample and could add enough CPU/build/maintenance cost that a simpler conservative selector scores better. Additionally, a static-only name graph may not gain the NameRTS paper's benefits without runtime accessed-name metadata. This argument is strong; only official-scorer ablations should resolve it.
