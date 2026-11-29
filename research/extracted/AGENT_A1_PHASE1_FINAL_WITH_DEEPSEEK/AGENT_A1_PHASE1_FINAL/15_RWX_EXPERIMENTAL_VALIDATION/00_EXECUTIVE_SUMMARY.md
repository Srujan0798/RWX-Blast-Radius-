# P09 — Experimental Validation Architecture

**Agent:** A1 — Independent Competition Selector & Strategic Analyst  
**Target:** RWX — Blast Radius  
**Status:** Experiment design only; all experiments are `PLANNED` until executed in Phase 2.

## Mission result

This dossier defines how Phase 2 will prove or reject the integrated RWX architecture. It does not claim to have run the starter kit, reproduced the baseline, measured runtime, or validated any selector.

The validation system has five independent evidence dimensions:

1. **Contract correctness:** accepted input, exactly one valid JSON output line per commit, and all packaging constraints.
2. **Failure safety:** all sample-ground-truth failing tests are selected, with the official per-commit miss indicator and 300-second penalty reported separately.
3. **Score:** exact simulated cost plus selector CPU time, evaluated with the official scorer and repeated-run rule.
4. **Generalization:** held-out sample commits and structural change scenarios, with no patch-answer lookup embedded in the product.
5. **Operational reliability:** build, runtime, memory, filesystem, process, network, stdout and reproducibility limits.

## Authoritative scoring model

For commit `i`, convert every test duration to integer milliseconds using the published rule `round(seconds * 1000)`. Let `S_i` be selected tests, `F_i` be the sample answer's failing tests, `k_i` the number of non-empty workers after empty workers are dropped, and `L_ij` the millisecond load of worker `j`.

`C_i = 0` when `k_i = 0`; otherwise `C_i = max_j(L_ij) / 1000 + 2*k_i`.  
`miss_i = 1` iff `F_i` is not a subset of `S_i`.  
`SIMULATED = Σ_i C_i + 300*Σ_i miss_i`.  
`TOTAL = SIMULATED + selector CPU seconds` (user + system CPU for every process in the container).

The image must produce three valid runs. The score is the middle total, rounded to one decimal using the official half-up expression. Build time is not charged. The official scorer document is the source of truth. [SCORING.md](https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1).

## Critical measurement nuance

The sample `answers` object provides failing-test IDs for the 30 practice commits. It does **not** establish the full semantic set of every affected or useful test. Therefore:

- Measure failure recall, missed failing-test IDs, missed commits and official penalty exactly.
- Report `selected_nonfailing_count = |S_i \ F_i|` as a score-cost diagnostic only.
- Do not call every selected non-failing test semantically irrelevant; that label is not supplied by the scorer.
- Keep answers outside the product repository, Docker build context, generated metadata and runtime filesystem. They are evaluation-only labels.

## Phase 2 experiment order

P0: clean starter inspection, baseline reproduction, scorer verification, I/O contract, output validity, sample failure recall and runtime compliance.  
P1: controlled architecture comparison, safety/fallback, worker-count sweep, CPU/memory profiling and generalization.  
P2: ablations, graph pruning, bitsets, incremental parsing and compact serialization.  
P3: advanced predictors or platform work only if time remains and they beat the simpler candidate.

## Candidate order to validate (not benchmark-validated)

- Primary hypothesis: staged G-Lite, beginning with A+E+F (permitted baseline maps, conservative selection/fallback and virtual worker scheduling). AST/name graph are gated features.
- Backup: A+E+F only.
- Every extension must pass the same scorer and held-out tests. Any unexplained miss, compliance issue, or worse total median rejects or disables the extension.

## Status

All experiment plans in this directory are `PLANNED`. No official starter was executed during P09. No scores, misses, CPU, wall time or memory values have been invented.
