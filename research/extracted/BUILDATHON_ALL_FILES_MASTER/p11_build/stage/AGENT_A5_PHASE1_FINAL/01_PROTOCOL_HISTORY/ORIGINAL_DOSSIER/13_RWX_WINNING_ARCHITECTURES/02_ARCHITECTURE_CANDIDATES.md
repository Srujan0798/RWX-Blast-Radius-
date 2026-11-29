# 02 — ARCHITECTURE CANDIDATES (PORTFOLIO OVERVIEW)

P07 FILE 02 | AGENT A1 | 2026-11-21
Protocol requirements satisfied: ≥7 distinct hypotheses (§4 first list / §11 refined); "avoid merely
renaming variations of the same design" (§11); per-candidate: name, core concept, pipeline, data
structures, inputs/outputs, algorithms, precomputed artifacts, runtime computation, CPU/memory cost,
selection efficiency, safety, generalization, compliance, complexity (§11 refined) — the full 16-field
records live in the per-family files (03–10); this file is the comparative map and the differentiation proof.

---

## 1. Differentiation axes

Two candidates are "the same design renamed" iff they share ALL of:

1. **Knowledge source** — what baseline information they consult (coverage / imports / fixtures /
   AST symbols / name graph / checksums / tiers / durations).
2. **Decision mechanism** — how evidence becomes a selection (union / reverse lookup / reachability /
   intersection+expansion / tier policy / exact optimization).
3. **Refinement granularity** — the finest unit they can include or exclude (file / symbol / name /
   element / tier).

The seven candidates occupy seven distinct points:

| ID | Candidate | Knowledge source | Decision mechanism | Finest granularity | P05 linkage | Per-family file |
| --- | --- | --- | --- | --- | --- | --- |
| A | SENTINEL | 3 permitted maps (coverage, imports, fixtures) | union + conservative expansion | file | H-01 partial, H-03 partial | 03 |
| B | SCRYER | AST symbol tables (defs/refs/imports/inheritance/decorators) + runtime re-parse | changed-symbol reverse lookup | symbol | H-02 AST-variant, H-04 | 04 |
| C | NAMER | bipartite name graph + bytecode checksums + per-test name sets | reachability over Def/Use graph | name/element | H-02, H-04, H-10 | 05 |
| D1 | BULWARK | ALL layers unioned (L1∪L1b∪L2∪L2b∪L3) | evidence union, directional closure | file→function | H-01..H-06 composed | 06 |
| D2 | LANCE | same layers, gated | ≥2-signal intersection + orphan expansion | function | H-05 variant | 06 |
| E | AEGIS | evidence tiers T1–T4 + calibrated gate | deterministic tier policy | tier | H-06/H-07 formalized | 07 |
| F | PIVOT | exact durations | per-commit exact worker-count search + best-of-heuristics | test | H-08 | 08 |

INTEGRAL (file 10) is not an eighth point on the same axes: it is the composition layer that runs
A–F as switchable stages with ablation flags, sharing one artifact store and one emitter.

## 2. Per-candidate capsules

**A — SENTINEL (Conservative Baseline Selector).** Core: changed-file extraction → union of
(coverage reverse hits ∪ import-closure hits ∪ fixture-map hits ∪ self-changed test files);
non-Python / config / conftest / unparseable patches → broad expansion or full suite. Safety: every
evidence source over-approximates; the union cannot shrink below any single source's safe set.
Precision: file-level; pays heavy-file inflation (optimizer-file commit = 12.6 s vs oracle 2.0 s).
Role in the portfolio: minimum viable comparator (protocol §4 first list), permanent fallback mode,
and the L1/L2b layers inside INTEGRAL. Main risk: none novel; main weakness: intra-file gap (~216 s/40).

**B — SCRYER (AST Symbol-Impact Selector).** Core: PATCH → changed files → re-parse changed files →
changed symbols (defs touched by hunks) → reverse symbol→tests index (build-time, from coverage+AST
join) → affected tests; uncertain constructs (getattr, dynamic dispatch, registries, monkeypatching)
→ file-level expansion. Safety: sound only when the changed-symbol set is complete and the reverse
index covers all binding paths — Python violates both, so SCRYER is a *refinement* stage, never a
standalone selector. Precision: symbol; catches renames/moves that file-hash L1 over-selects.
Main risk: silent incompleteness (dynamic binding); rejection condition: any E-17 miss attributable
to symbol-level pruning.

**C — NAMER (NameRTS-Inspired Name-Graph Selector).** Core: bipartite graph code-elements ↔ names
(Def/Use edges), changed-element detection via bytecode checksums (comment-insensitive), selection =
reachability from changed elements through names to per-test name sets, scoped by import-visible sets
(Visible[t]) to damp name collisions; P07 additions: string-literal registry edges for sqlglot's
name-keyed dispatch; NO runtime probes (paper's critical-function pruning is build-time only, H-10/E-03).
Safety: NameRTS-class static core = paper's ablation band (44.42–48.46% test-file skipping, SafeR
99.6% on their corpus — RESEARCH RESULT, not ours). Precision: name-level; main risk: name-collision
inflation and shared-state pruning unsafety (paper's two failure classes) → trigger registry (L3).

**D1 — BULWARK (Safety-First Hybrid).** Core: union of ALL evidence layers; coverage is the
authoritative behavioral baseline, graph and imports are completeness backstops (DeFlaker-class
coverage escape ~23% at class granularity justifies the backstop), triggers convert ambiguity into
supersets. Safety: maximal; precision: bounded by heaviest layer's false positives. This is the
default INTEGRAL core.

**D2 — LANCE (Selective Hybrid).** Core: include a test only on ≥2 independent evidence signals or
one direct coverage-of-changed-lines signal; orphan rule (changed symbol with zero evidence → module
+ importers); no-evidence-at-all → L1; never empty except through the AEGIS gate. Safety: NOT a formal
guarantee — it is an empirical risk posture; admissible only behind E-14 (mutation-corpus misses=0)
and E-17 (unseen-kind stress). Precision: highest of the portfolio. Main risk: correlated evidence
blindness (both signals missing the same dynamic path).

**E — AEGIS (Uncertainty-Aware Tiered Selector).** Core: classify evidence per test into T1 (direct:
coverage of changed function / direct import of changed module) / T2 (indirect: graph reachability
inside import scope, coverage of changed module) / T3 (weak: cross-module name collision, string-literal
only, fixture-adjacent) / T4 (none). Policy: T1∪T2∪T3 always included (their total duration is tiny vs
300 s); T4 excluded; empty overall → calibrated gate (θ0=6.15%, H-07) decides empty plan vs minimal
defensive plan; structurally-risky patches (top-level structure change, config, conftest, non-parseable)
→ conservative expansion. AEGIS is the *policy vocabulary* the other candidates plug into.

**F — PIVOT (Score-Aware Worker Scheduler).** Core: independent of selection; given S with exact
durations, evaluate cost(W) = LPT(W) + 2W for W=1..8, plus 2 alternate deterministic heuristics and a
bounded local-improvement pass; emit argmin with tie → fewer workers; empty S → empty plan. Verified
on kit data: full-suite optimum W=4 (36.82 s vs 44.82 s at W=8); single-file selections opt W=1..3.
Cost: microseconds; zero CPU risk. PIVOT is a mandatory layer of every serious configuration, and is
scored standalone in file 11 per protocol §9 (first list).

**— INTEGRAL (Incremental Hybrid Intelligence, file 10).** Pipeline: read tests.json once → per
commit: parse patch → changed files → changed elements (checksums) → L1 hash-union → L1b function
refinement (inside selected files only) → L2 reachability → L2b orphan backstop → L3 triggers →
AEGIS gate → PIVOT → emit JSON line. Build-time artifacts (all from the pin + build-time suite run):
coverage reverse map, import graph, fixture map, symbol tables, name graph + checksums, per-test
name sets, trigger registry, calibration record. Targets: runtime CPU ≤ 10 s/batch (hard 20 s),
memory ≤ 200 MB, artifact store ≤ 10 MB (budget 20 MB), deterministic output.

## 3. Portfolio-level decisions

- All seven are Architecture HYPOTHESES; none is adopted as final until the E-11..E-20 gates pass (file 14).
- PIVOT and AEGIS are orthogonal layers, not competing selectors: the scorecard (file 11) scores PIVOT
  standalone to satisfy protocol §9 (first list) but the recommendation always composes it.
- The two hybrids (BULWARK/LANCE) are the two "distinct hybrid designs" required by refined §7 — one
  safety-prioritizing (union), one selectivity-investigating (gated intersection).
- Mapping to the first P07 list's architectures: A→SENTINEL, B→SCRYER, C→NAMER, D→BULWARK+LANCE,
  E→AEGIS, F→PIVOT, G (incremental hybrid)→INTEGRAL. No architecture from either list is dropped.
