# 06 — Architecture Comparison Protocol and Ablation Studies (Stages E–F)
Agent CPX · P09 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Status:** specification. All rows are PLANNED. The candidate list is in `05_ARCHITECTURE_COMPARISON_MATRIX.csv`.

## 1. Fair-comparison protocol (Stage E)
**Held constant for every compared run:**

| Variable | Fixed value |
| --- | --- |
| input patch set | corpus snapshot id (S30, SYN-dev vN, SYN-held vN); the directory sha256 is recorded |
| test metadata | the same `tests.json` (sha16 `21257a93c58f4b06` for the sample) |
| scoring | ref_scorer at a git tag that passed Stage A conformance; score.py cross-check on ≥ 1 run per experiment |
| hardware | one native x86-64 host type for CPU (e.g. a GitHub-hosted `ubuntu-latest` x64 runner, recorded with `lscpu`); MacBook arm64 for correctness only |
| worker constraints | the official ones (≤ 8, 2 s each) |
| runtime restrictions | the Makefile `RUN_FLAGS` exactly (S-189) |
| repetitions | 5 runs per (architecture, corpus); median and max reported |
| shared modules | M1, M2, M8, M9, M10 are byte-identical across candidates, except where the row varies them |

**Independent variable:** exactly one per experiment (the architecture id, or one removed component).

**Architecture vs implementation:** each result row carries `change_type ∈ {architecture, implementation}`.
- An **implementation** optimisation (e.g. faster decode) must leave every selection byte-identical. This is checked by an output hash, so it may change only CPU.
- An **architecture** change alters the selections. It is scored on misses first, then cost.

## 2. Ablation matrix (Stage F)
**Base = F (CPX-P).** Each row removes one component (−X). The column "replacement" says what takes its place, so the system stays valid; otherwise the output would be invalid, not just worse.

| ID | Removed component | Replacement in the ablated build | Expected direction (HYPOTHESIS) | Measures | Removal criterion |
| --- | --- | --- | --- | --- | --- |
| AB-01 | AST analysis (M3 regions) | diff hunks → whole changed files → file users | cost ↑, misses = | misses, simulated, CPU, preprocessing | keep only if Δsimulated < −1% of base and Δmisses ≤ 0 |
| AB-02 | symbol-level (function) coverage | file-level coverage | cost ↑ | same | as above |
| AB-03 | name-dependency readers (R2) | `users(C)` / module users | cost ↑ on table edits | same, plus strata R2 | as above. This equals G1 for R2. |
| AB-04 | import graph (R4c/R6) | RUN_ALL on import edits | cost ↑ on import strata; misses = | same | keep if it saves cost at 0 misses |
| AB-05 | coverage graph | name + import only (≈ D) | misses ↑ expected | misses first | coverage stays unless D has ≤ misses **and** ≤ cost |
| AB-06 | fixture relationships (R3) | RUN_ALL on any non-.py change | cost ↑ (8/30 S30 commits are fixture-kind) | same | keep if cheaper at 0 misses |
| AB-07 | dependency propagation (def BFS, MRO) | `users(C)` | cost ↑ or misses ↑ | same | as AB-03 |
| AB-08 | context pruning (readers ∩ executed, hub cut-off) | no pruning (all readers) | cost ↑ | same | keep only with 0 new misses |
| AB-09 | uncertainty fallback (tiers + ladder) | precise selection always (= E) | cost ↓, misses ↑ (expected) | misses first | the fallback stays unless E has 0 held misses in **every** stratum |
| AB-10 | scheduling optimisation | fixed k = 3 LPT (starter packer) | cost ↑ | simulated only (selection-independent; see 07) | keep (measured in E-P9-3, see 07 §3) |
| AB-11 | T1 no-op proof | L1 for comment-only edits | cost ↑ on comment edits (3/30 S30) | misses, simulated | keep only if X-06 = 0 false `[]` |
| AB-12 | zero-ms fill / slack fill | none | misses ↑ possible, cost = | misses; cost must be identical | keep if cost-identical (by construction) |
| AB-13 | caching (lazy decode, memoized lookups) | eager decode, no memo | CPU ↑ only | CPU, output hash identical | implementation: keep if ΔCPU < 0 at an identical hash |
| AB-14 | precomputed metadata (maps) | compute at runtime from source (only static parts possible) | CPU ↑↑; coverage unavailable | CPU, misses | maps stay; this ablation also checks the DEGRADED_NO_MAPS path |

## 3. Measurements for every ablation
Each ablation records the following, in ledger columns (14):
- official score components: simulated, misses, penalty, and CPU;
- selection size;
- simulated test seconds;
- worker overhead;
- CPU user + sys;
- peak RSS;
- **preprocessing cost**: build-time minutes and map bytes, from Layer A logs.

## 4. Decision rule for expensive components (D-70)
A component **C** stays only if, on SYN-held (or SYN-dev for implementation-only changes), **either** removing it raises the miss count M, **or** both of these hold:

\[ M(\text{base}) \le M(\text{base}-C) \quad\text{and}\quad \Delta\text{total} = \text{total}(\text{base}) - \text{total}(\text{base}-C) < -\varepsilon \]

with \(\varepsilon\) = max(1 s per 60 commits, 2 × the run-to-run standard deviation of the total).

**Ties go to the simpler system.** The 1 s figure matches the final's tie band reasoning (D-12).

## 5. Interactions
Ablations are one-at-a-time. Two interaction checks are planned:
- **AB-03 × AB-07** (both graph parts removed = G1);
- **AB-09 × AB-11** (no tiers and no T1).

These cover the pairs where one component may hide the other's failures. A full factorial is not planned (2^14 runs; not justified).
