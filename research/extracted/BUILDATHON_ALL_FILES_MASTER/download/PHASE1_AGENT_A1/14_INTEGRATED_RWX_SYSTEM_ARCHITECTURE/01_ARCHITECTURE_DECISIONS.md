# 01 — ARCHITECTURE DECISION REGISTER (ADR)

P08 FILE 01 | AGENT A1 | 2026-11-21 | Protocol §13: formal record for orchestrator approval. Every ADR
carries: problem / options / selected / evidence / rejected / compliance / performance / unresolved /
reconsideration conditions. Classes: DECISION unless marked otherwise.

---

**AD-01 | Primary selection architecture = INTEGRAL (BULWARK-core layered union)**
Problem: which P07 candidate becomes the system we implement.
Options: SENTINEL / SCRYER / NAMER / BULWARK / LANCE / AEGIS / PIVOT / INTEGRAL (13_/02).
Selected: INTEGRAL with BULWARK core — layers L1 coverage-hash ∪ L1b function refinement (inside
selected files) ∪ L2 name-graph reachability ∪ L2b import backstop ∪ L1f fixtures ∪ L3 triggers ∪
R-rules → AEGIS tiers → PIVOT.
Evidence: 13_/11 scorecard (INTEGRAL-BULWARK 7.95 weighted, top); kit economics (intra-file gap ~216 s
per 40-commit batch, 13_/01 §6.2); miss asymmetry (300 s = 8.15 full-suite commits).
Rejected: SCRYER-standalone (safety 4/10 — dynamic-Python incompleteness), NAMER-standalone (same
class), LANCE-as-default (correlated-blind-spot exposure), SENTINEL-as-primary (forfeits ~216 s).
Compliance: all layers pin-derived + sanctioned build runs; no patch→tests tables (D-039).
Performance: build minutes (free); runtime lookups ≤ CPU cap.
Unresolved: L2 marginal value on sqlglot (UQ-21). Reconsider if: E-12 < 15% duration-weighted skipping
at 0 misses → L2 demoted to module granularity (D-036 hook 1).

**AD-02 | Backup architecture = SENTINEL + PIVOT**
Problem: what ships if INTEGRAL layers fail gates or the clock collapses (R-002).
Options: full-suite starter / SENTINEL+PIVOT / INTEGRAL-minus-L2.
Selected: SENTINEL+PIVOT — three sanctioned maps, union selection, conservative expansion, full-suite
fallback triggers, exact scheduler; deployable ~1–2 dev-days.
Evidence: 13_/16 §3; audit-trivial; file-oracle-scale economics (342 s/40 est., labeled estimate).
Rejected: starter-as-submission (baseline, no edge); INTEGRAL-minus-L2 as backup (still carries graph
code risk). Compliance: uses only the three enumerated map types. Performance: CPU ≪ 1 s/batch.
Reconsider if: E-13 shows INTEGRAL ≤ 1.2× file-oracle on replay with 0 misses — then the gap no
longer justifies a separate backup build-out.

**AD-03 | Runtime decomposition = 10 linear modules (M1..M10)**
Problem: how to structure the runtime for determinism, auditability, and independent implementation.
Options: monolith / 10 modules / plugin graph.
Selected: 10 modules, dependency chain M1→M2→M3→{M4,M5}→M6→M7→M8→M9, M10 guard wrapping M2..M9.
Evidence: P06 D-033 (no frameworks; guarded FSM + JSONL); single-writer ownership needs module
boundaries; P08 §4 mandates per-module contracts.
Rejected: monolith (audit-hostile, ownership conflicts); plugin graph (circular-dependency risk,
protocol forbids). Compliance: neutral. Performance: negligible call overhead at this scale.
Reconsider: never — boundary cost is trivial and the audit benefit is structural.

**AD-04 | Build/runtime split = 8 committed artifacts; runtime is lookup-only**
Problem: what analysis runs where.
Options: runtime analysis / build-time artifacts / hybrid-per-commit recompute.
Selected: Layer A produces A1..A8 (04_ §4); Layer B performs patch parse + checksum diff + index
lookups + small BFS + integer scheduling ONLY.
Evidence: CPU charged 1:1 (S005); build is free (S002); NameRTS runtime probes incompatible (D-027).
Rejected: any runtime test execution (charged + contract-risk, R-H3); per-commit graph recompute.
Compliance: artifacts are pin-derived (12 §3 boundary rulings D-039). Performance: the entire thesis
of 09_ (THRIFT). Unresolved: AN[t] capture cost (UQ-20).

**AD-05 | Artifact format = columnar compact binary with magic header + version + checksums**
Problem: serialization format for A1..A8.
Options: JSON / pickle / msgpack / custom columnar binary.
Selected: custom columnar binary (interned string table + int arrays + varint edge lists), magic
header, version field, row-count checksums; loader validates and falls back to defensive mode on
integrity failure.
Evidence: 09_ §4 (JSON fine at 3 MB but binary gives integrity + determinism); P06 D-020 whitelist
(no third-party runtime deps → msgpack rejected).
Rejected: JSON (bloat, no integrity semantics), pickle (opacity, version fragility).
Compliance: plain committed files (kit README). Performance: load ≤ 1.5 s target.
Unresolved: exact per-artifact encoding (T-07 task). Reconsider if: E-16 shows load > 3 s →
shrink AN[t] to file aggregates (D-038 ladder).

**AD-06 | Product dependency whitelist = Python stdlib + unidiff 1.0.1**
Problem: what the runtime image may import.
Options: full stack (astroid/LibCST/grimp) / stdlib-only / stdlib+unidiff.
Selected: stdlib + unidiff (MIT, pure-Python, zero-dep); parser A/B at T1 decides unidiff vs
hand-rolled (P06 council #1).
Evidence: D-020; license safety (C-4); CPU thrift.
Rejected: astroid (LGPL), LibCST (heavy), grimp (network of assumptions), pytest/coverage at runtime.
Compliance: build downloads limited to public registries. Performance: minimal import surface.

**AD-07 | Set representation = Python int bitsets + dict-of-int-lists**
Problem: how test sets, name sets, and indexes are represented.
Options: Python sets / dict-of-sets / bitset ints / numpy.
Selected: int bitsets (1,620 tests → 203-byte ints; union = one OR) + dict-of-int-lists for indexes;
numpy REJECTED (D-020).
Evidence: 08_ §2 analysis (query/memory/serialization costs).
Rejected: numpy/pandas (whitelist), object graphs (GC pressure).
Performance: union/dedupe in microseconds; iteration via bit tricks.

**AD-08 | Scheduling = exact per-W evaluation of deterministic LPT family; tie → fewer workers**
Problem: worker count and assignment policy.
Options: fixed W / adaptive sqrt rule / exact W=1..8 evaluation / bin packing / DP.
Selected: evaluate cost(W)=LPT(W)+2W for W=1..8 per commit; best-of-3 deterministic heuristics
(LPT; critical-first worst-fit; LPT+bounded swaps); tie → fewer W.
Evidence: kit anchors — full suite W*=4 (36.817 s vs 44.817 s at W=8); parser-file W*=1 (28.817 s
monster floor); optimizer-file W*=3 (13_/08 §4). Graham bound RESEARCH-SUPPORTED (S039).
Rejected: always-8 (arithmetically false), fixed-W (never optimal), exact DP (CPU-infeasible).
Performance: ms per commit. Unresolved: adversarial gap (E-15 upgrade trigger > 0.5 s).

**AD-09 | Empty-plan gate = calibrated θ0 = 6.15%, default OFF until E-08 passes**
Problem: when to emit `"workers": []`.
Options: never empty / always-empty-on-no-evidence / calibrated gate.
Selected: calibrated gate — empty iff every layer empty AND P̂(miss|all-empty) < 6.15%
(= 12.3% break-even ÷ 2), Wilson intervals, n ≥ 100 corpus, disable-on-thin-evidence.
Evidence: H-07 (break-even arithmetic from kit economics); 12-of-30 sample commits are zero-fail
(VERIFIED).
Rejected: kind-derived emptiness (PROHIBITED — answer-derived, D-039); never-empty (forfeits the
largest single lever).
Compliance: gate fires on analysis-emptiness, never on patch-kind labels.
Performance: negligible. Reconsider: E-08 failure → permanent defensive floor.

**AD-10 | LANCE selective variant = OFF by default, corpus-gated config flag**
Problem: whether the ≥2-independent-signals intersection ships.
Selected: OFF at submission unless E-14 AND E-17 are perfect; config flag `--lance-mode`.
Evidence: 13_/06 §4 (correlated blind spots); scorecard safety 7 vs 9.
Rejected: default-ON. Performance: n/a. Reconsider: two consecutive perfect corpus runs.

**AD-11 | Import-failure insurance rule = ON**
Problem: patches that break a test file's import make ALL its tests fail (official semantics) —
intra-file selection is unsound there.
Options: always whole-file / never / conditional soundness proof.
Selected: conditional — runtime `ast.parse` of changed files + top-level structural delta check
(A6) → structural/import-risk patches select whole importing test files; body-only patches are
import-safe by construction and allow intra-file refinement.
Evidence: official failure semantics (S005/S002); P07 original synthesis (T-21); 13_/07 §4.
Rejected: unconditional whole-file (forfeits intra-file precision ~216 s/40).
Compliance: neutral. Unresolved: residual import-time side effects (UQ-22).

**AD-12 | Fail-safe emission = exception → full-suite plan, never invalid output**
Problem: partial stdout (missing_commit) voids ALL 3 scoring runs.
Selected: M10 wraps M2..M9 per commit; any exception → full-suite plan for that commit; startup
artifact-integrity failure → full-suite plans for all commits (defensive mode).
Evidence: 02_SCORING_MATHEMATICS boundary table; 13_/13 §4.
Rejected: crash-and-see (catastrophic), silent wrong output (worse).
Performance: full-suite plan ≈ 36.8 s per affected commit — priced insurance, not a guess.

**AD-13 | Probed critical pruning (H-10) = optional OFF unless E-03 passes**
Selected: build-time probed run only (sanctioned); restore + assert clean diff; skip entirely if
build budget or replay gates fail. Evidence: NameRTS 69.90% vs 48.46% skipping (paper band, S035).
Rejected: runtime probes (contract). Unresolved: UQ-20.

**AD-14 | Batch-size assumption H-B1 is labeled, not assumed silent**
Selected: all ×40/×60-scaled estimates carry the HYPOTHESIS label; E-20 (one instrumented practice
submission) is the falsification path; relative economics are n-independent.
Evidence: 40×40.349 = 1613.96 ≈ 1614.1 (scripts/p07_math_check.py). Reconsider: E-20 outcome.
