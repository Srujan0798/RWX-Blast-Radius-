# P08 — Primary and Backup Architecture

## Primary: G-Lite staged conservative hybrid

**Core valid implementation:** A + E + F.

**Optional gated additions:** B (AST hunk/symbol mapping) and C-like name graph only if permission is clarified and Phase 2 ablation validates them.

### Retained
- Officially permitted coverage, import and fixture maps.
- Changed-path and hunk parser.
- Direct test-file matching.
- Reverse import closure.
- Fixture consumer lookup.
- Candidate union and deduplication.
- Categorical monotone fallback.
- Deterministic LPT worker sweep.
- Strict output validator.

### Simplified
- No generalized graph framework; use reverse indexes and compact adjacency lists.
- No probabilistic selector until calibrated against held-out data.
- No runtime model calls or real test-worker processes.
- No patch-specific persistent state.

### Optional additions
- AST interval index for old-line hunk mapping.
- Symbol definition/use graph.
- NameRTS-inspired bipartite graph.
- Context-aware pruning only in shadow/ablation mode.

### Promote optional layer only if
1. Official compliance boundary is clear.
2. Held-out validation includes unseen change classes.
3. No unexplained additional miss is introduced.
4. Total median score improves after CPU seconds are added.
5. Repository size, runtime, memory and rebuild remain within limits.

## Backup: A + E + F

Uses only explicit permitted map categories, categorical widening and LPT worker assignment. It is simplest, most auditable and avoids extended static metadata ambiguity. Retain as rollback throughout development.

## Why not D2 as primary

Selective corroboration/intersection or context pruning can lower selected tests but discard a relevant test when one evidence source is incomplete. Given the 300s per-missed-commit penalty, D2 is not primary. Test it only behind a flag, protect direct/map hits and reject it on any new held-out miss.

## Acceptance principle

Use the least complex candidate whose measured total median score and robustness dominate alternatives. If G-Lite additions do not improve score beyond A+E+F, ship the simpler backup.
