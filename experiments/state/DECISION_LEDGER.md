# DECISION LEDGER — RWX BLAST RADIUS

## Format
| Date | Decision ID | Description | Rationale | Alternatives Considered | Status | Author |
|------|-------------|-------------|-----------|------------------------|--------|--------|

---

## Decisions

| Date | Decision ID | Description | Rationale | Alternatives Considered | Status | Author |
|------|-------------|-------------|-----------|------------------------|--------|--------|
| 2026-11-22 | D-001 | Default architecture: A+E+F (AST symbol graph + 4-tier uncertainty fallback + LPT scheduler) | A1 P10 verdict; coverage map (H2) conditional on E1b | H2 (with coverage), full test suite | CONFIRMED | Chief Architect |
| 2026-11-22 | D-002 | Conservative 4-tier fallback: Local → Expanded → Broad → Full | 300s miss penalty (150x worker overhead); one miss destroys all selection gains | No fallback, 2-tier, ML-based confidence | CONFIRMED | Chief Architect |
| 2026-11-22 | D-003 | Scheduler: LPT with adaptive worker count (1-8) | Minimize official score (makespan + worker overhead + CPU), not maximize parallelism | Fixed 3 workers, round-robin, greedy least-loaded | CONFIRMED | Chief Architect |
| 2026-11-22 | D-004 | No patch-to-failure lookup tables | Competition rule: "No answers worked out ahead of time and looked up by patch" | Pre-computed mapping, ML prediction | CONFIRMED | Chief Architect |
| 2026-11-22 | D-005 | Deterministic output required (stable ordering, no randomness) | Competition requirement; reproducibility for debugging | Non-deterministic for exploration | CONFIRMED | Chief Architect |
| 2026-11-22 | D-006 | Build-time metadata generation only from pinned baseline | Competition rule: maps built from pinned commit allowed; runtime no network | Runtime analysis, dynamic analysis | CONFIRMED | Chief Architect |
| 2026-11-22 | D-007 | Use Docker linux/amd64 for all benchmarking | Local M4 Pro (ARM) timings don't match competition x86 runtime | Native ARM, cross-compile | CONFIRMED | Chief Architect |
| 2026-11-22 | D-008 | Repository size budget: <20 MB for all artifacts | Competition rule: "repository may hold 20 MB" | No limit, larger artifacts | CONFIRMED | Chief Architect |
| 2026-11-22 | D-009 | Three-run median for final score | Competition rule: "Your image runs 3 times. All 3 must be valid. The score is the middle of the 3 totals" | Single run, average | CONFIRMED | Chief Architect |
| 2026-11-22 | D-010 | E1b (build CPU charging) before any coverage map work | A1: "If build CPU charged -> permanently drop coverage -> A+E+F default" | Build coverage map first, decide later | CONFIRMED | Chief Architect |
| 2026-11-22 | D-011 | Cross-module dependencies for core modules (optimizer, serde, transforms, parsers, generators, expressions, executor, dialects) | Zero misses requires catching cross-module impacts; 763.670s achieved vs 1210.470s baseline | No cross-module deps (17 misses), partial deps (6 misses) | CONFIRMED | Chief Architect |
| 2026-11-22 | D-012 | Adaptive worker count with LPT scheduling | Minimize official score (makespan + worker overhead) rather than maximize parallelism | Fixed 3 workers, round-robin | CONFIRMED | Chief Architect |
| 2026-11-22 | D-013 | Conservative 4-tier fallback with candidate-count trigger | When candidate tests < 20, trigger local expansion; ensures safety for low-confidence selections | No candidate-count trigger | CONFIRMED | Chief Architect |

| 2026-11-22 | D-014 | Ship six source-derived proof rules (Z1–Z6) in frozen candidate p12-v25 to reach 99.094 s / 0 misses | Each rule discharges a complete proof obligation from pinned source + coverage maps, requires a single changed file/line, and falls back conservatively; no answer lookup, so the target is met without precomputed patch→failure tables | Pattern-specific zero-selection without proofs (rejected: unsound); scheduling changes (rejected: already optimal); source-reader retention in Z6 (rejected: audit-hook file opens are not value assertions) | CONFIRMED | Opencode (P12) |
---

## Decision Template for Future Entries

| Date | Decision ID | Description | Rationale | Alternatives Considered | Status | Author |
|------|-------------|-------------|-----------|------------------------|--------|--------|
| YYYY-MM-DD | D-XXX | [Description] | [Why this choice] | [What else was evaluated] | [PROPOSED/CONFIRMED/REJECTED] | [Role] |