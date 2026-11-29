# 07 — COMPETITOR APPROACH CLASSIFICATION

P03 FILE 07 | AGENT A1 | 2026-11-21 | Sources: S022 README evidence; board scores S018 | Classes: PUBLICLY DOCUMENTED / INFERRED / UNKNOWN as marked

The categories are investigation buckets from the protocol, not claims that any specific team uses a label. Evidence base: 236-repo census + 14 READMEs read (archived in snapshots/competitor_repos/).

## Category map

| Cat | Approach | Documented? | Inferable? | Score evidence | Potential | Needs validation |
| --- | --- | --- | --- | --- | --- | --- |
| A | Simple file-based selection | Yes — starter `selector.py` ships file-matching on patch paths | — | Tail teams (400–1,100 s band plausible) | Low (better than nothing; ~600–1,100 s) | no |
| B | Test-file ↔ import mapping | Yes — most READMEs carry static import graphs of `sqlglot/` + `tests/`; all note lazy dialect loading makes static graphs insufficient alone | — | component of the 165–216 s cluster | Medium as component | yes (lazy-import attribution) |
| C | Coverage-driven selection | **Dominant documented paradigm** — line coverage per test at the pinned commit (16/236 descriptions say "coverage"; READMEs show it in nearly every serious entry) | — | 165–190 s band achieved by public teams | High (necessary but not sufficient) | build-time map quality |
| D | AST-based analysis | Yes — old/new syntax-tree equality to detect no-op edits (comments/docstrings/formatting); statement-level mapping | — | component everywhere in top-200 | High for no-op detection | AST-equivalence edge cases |
| E | Symbol-level impact analysis | Yes — identifier→tests maps ("tests that ran a statement mentioning it"), class instantiation maps, def-use for constants, dialect-class users | — | component of 164–216 cluster | High | name-shadowing precision |
| F | Dependency graphs | Partially — static import graphs + fixture-open graphs; dynamic lazy-import graphs recorded per test | — | component | Medium | freshness at unseen commits |
| G | Program slicing | Not explicitly named by any read README; operand/receiver narrowing is slicing-adjacent (slice of observed values at a comparison) | Yes — the documented operand-type narrowing is a bounded form of dynamic slicing | shrapnel's relations mode (local 115.9) | High (leadership zone) | recall of unobserved operands |
| H | Dynamic test execution (at decision time) | Yes — runtime probes: run candidate groups against the patched tree, drop passing ones; guarded by cost/benefit and time budgets | — | Undertaker/Kieran/crypto-kidz/2696 (164–216) | High but CPU-priced | CPU accounting; timeout risk |
| I | Historical test-impact information | Limited — the only "history" available is the pinned-commit suite (maps) and the organizer-recorded test seconds; no failure history exists to learn from | — | universal in maps | Structural, already exploited | no |
| J | Hybrid static+dynamic | Yes — the dominant top-200 architecture: static maps propose, probes verify | — | 164–216 documented; leaders presumed (UNKNOWN) | Very high | probe CPU budget |
| K | Runtime-aware test selection | Partially — per-test CPU measured and scaled to recorded seconds (Anthony Teti); decision CPU budgets (~2.4 s/commit) | — | component | Medium | environment parity |
| L | Parallel worker optimization | Yes — try worker counts 1–8, LPT makespan packing, integer-ms scoring, lower-bound pruning, spare-capacity top-ups | — | component everywhere | Medium (2 s/worker arithmetic bounds gains) | packing on heavy tests |

## Which approaches are where on the board (INFERRED from documented configs + scores)

- **400–1,100 s band**: file-based selection (A) or coarse maps without no-op detection; includes some run-everything-variants (shrapnel's container full-suite: 1,104.5 s).
- **165–216 s band (documented)**: B+C+D+E(+H probe) with 1–8 worker search — Undertaker 164.5, Anthony Teti 175.5, Kieran 197, crypto-kidz 205, Argus 205, 2696 216. This is the "complete public architecture" zone.
- **131.5–144.9 s (top 4, UNKNOWN)**: same family with higher precision and lower waste is the only inference consistent with the scoring function; no public document explains these scores. Do not assume exotic ML: nothing in the rules or the data supply (30 sample commits, no failure history) supports learned selection; the winners plausibly out-engineer, not out-model, the field (HYPOTHESIS, marked).
- **Above baseline (6 teams)**: selection WITH misses — penalties dominate; tail max 4,594.3 s.

## Strong theoretical potential (for Phase 2 experiments)

1. **No-op/no-break detection** (D+E): 12/30 sample commits break nothing; a perfect detector pays 0 on those. Largest single lever after miss avoidance.
2. **Operand-bounded comparison narrowing** (G): documented headroom 166→116 s locally (shrapnel), the only public evidence of sub-130 territory.
3. **Probe-verified pruning** (H+J): converts recall risk into measured risk; must be CPU-budgeted.
4. **Zero-CPU decision path** (K): every selector CPU-second is a score-second; stdlib-only, memory-loaded maps, no subprocess spawns in the decision path.

## Unknown / requires validation

- Leader architectures (top 4): UNKNOWN.
- Whether shrapnel's 113.9 s local result container-scores and generalizes to unseen commits: UNKNOWN (their own table flags it "not the default", "not yet run" against held-out mutants).
- Whether any team exploits worker-count>8 timing artifacts, scorer rounding, or CPU measurement boundaries: no public evidence found; treated as HYPOTHESIS for red-team only (file 11).
- Rejection causes (2–5/h): not documented publicly.
