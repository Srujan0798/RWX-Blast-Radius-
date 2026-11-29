# P08 Executive Architecture — RWX: Blast Radius

**Protocol:** P08 (Integrated RWX System Architecture & Engineering Blueprint, v1.0)  
**Target Track:** [RWX — Blast Radius](https://www.joinbuilders.org/buildathon/tracks/blast-radius) (`VERIFIED` exclusive selection)  
**Pinned Target Repo:** [`tobymao/sqlglot`](https://github.com/tobymao/sqlglot) @ `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` (`VERIFIED`)  
**Status:** Phase 1 Architecture Consolidation — **NOT YET BENCHMARK-VALIDATED** (`EXP-01`..`EXP-05` pending in Phase 2)

## 1. Evidence Classification Legend
- **`VERIFIED`**: Established by official Builders Buildathon documentation, leaderboard snapshots, or inspected source code/papers.
- **`RESEARCH-SUPPORTED`**: Grounded in peer-reviewed or published academic work with documented applicability limits.
- **`ARCHITECTURAL DECISION`**: Engineering choice locked by P08 from P01–P07 evidence and competition constraints.
- **`HYPOTHESIS`**: Proposed optimization requiring Phase 2 `make sample` / ablation validation.
- **`UNRESOLVED`**: Missing specification (`SCORING.md`, `tests.json` exact keys, `blast-radius-sample.tar.gz`) deferred to Phase 2 inspection.
- **`REJECTED`**: Option explicitly excluded for safety, scoring, licensing, or resource-limit reasons.

## 2. Consolidated Two-Layer System
1. **Layer A — Build-Time Intelligence & Metadata Generation (Offline / `docker build`):**
   - Precomputes static AST symbol spans, module/import closures (`Visible[t]`), clean-room [NameRTS](https://arxiv.org/html/2605.25356v1) `co_names` name-dependency graphs, `pytest` fixture graphs, and per-test baseline line coverage bitsets on pinned `sqlglot@eb11aec`.
   - Serializes compact, read-only artifacts (`< 5 MB`) into the container image (`ARCHITECTURAL DECISION`).
2. **Layer B — Deterministic Runtime Engine (Online / `docker run`, 0-network, 2 CPUs, 4 GB RAM):**
   - Executes a 10-module acyclic pipeline (`M1`–`M10`) per commit patch: validates inputs (`M1`), parses unified diffs (`M2`), classifies edit semantics (`M3`), queries precomputed graphs (`M4`), propagates direct and transitive impact (`M5`), selects and deduplicates tests (`M6`), enforces a 4-Tier Uncertainty Guard (`M7`) against the `+300.0 s` miss penalty, schedules $k^*$ workers via Graham LPT + 1-Swap (`M8`), emits strict 1-line JSONL to `stdout` (`M9`), and isolates internal errors via `M10`.

## 3. Primary & Backup Architectures
- **Primary (`ARCHITECTURAL DECISION`, P07 score `8.85/10`):** **Hybrid 2** — Test-Body Coverage + Clean-Room NameRTS (`Visible[t]` + context pruning) + 4-Tier Uncertainty Guard + $k^*$ LPT+1-Swap.
- **Backup (`ARCHITECTURAL DECISION`, P07 score `8.55/10`):** **Hybrid 1** — Test-Body Coverage + Import/Fixture Closure + 4-Tier Uncertainty Guard + $k^*$ LPT+1-Swap (activated if `EXP-02` already beats `< 155 s` cleanly with zero misses or if NameRTS complexity risks sprint time).
