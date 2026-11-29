# 04 — GRAPH ENGINEERING FAILURES (ADVERSARIAL ATTACK C)

P10 FILE 04 | RED-TEAM LANE RT-AG1 (Strategic Architect) | 2026-11-21
Protocol P10 §6. Objective: break the proposed dependency graphs — nodes, edges, directions,
closures, cycles, ownership, staleness, and the propagation algorithm; test each graph type's
conceptual behavior; find where merging graphs increases error; recommend simpler
representations wherever safer or faster. Baseline being attacked: P08 10_/08_ (6 structures,
DS-1..DS-11, columnar binary, no graph framework).

---

## 1. Structural failure catalogue

| ID | Failure | Mechanism in OUR design | Consequence | Guard / correction |
| --- | --- | --- | --- | --- |
| GF-01 | Missing nodes | files/tests absent from pin (added at runtime by a patch) have no node | silent zero-selection for that file | trigger tier: new-file rule widens to parent package chain (COR-04) |
| GF-02 | Missing edges | conditional/function-level imports, string imports, wildcard re-imports | under-selection if relied on ALONE | import edges are a superset heuristic; L1 coverage union backstops; E-125 battery |
| GF-03 | Wrong edge direction | impact propagation must traverse REVERSE edges (consumers of changed); a forward closure selects what the changed module needs, not what needs the changed module | either over- or under-selection depending on where the inversion happens | direction asserted in A3 build (dependents index) + unit fixture asserting a known diamond graph; E-128 |
| GF-04 | Overly broad edges | package `__init__` re-export hubs drag whole packages; wildcard imports | over-selection (cost only) | accept over-selection; measure inflation at E-58 ablation (marginal value of import layer) |
| GF-05 | Incomplete transitive closure | per-commit incremental closure stops early; depth cutoffs | FN channel | precompute FULL reverse closure at build for the pin; runtime does set intersection only — no runtime traversal on the hot path (already specified; asserted here as REQUIRED) |
| GF-06 | Cycles | circular imports break naive DFS/ordering | hang or partial closure | cycle-safe fixed-point closure (already specified, ADV-07); E-103 |
| GF-07 | Re-export chains | `a.f` → `b.f` → `c.f` chains | FN if chain unresolved | re-export resolution at build; unresolved chain → file closure of both endpoints |
| GF-08 | Multiple aliases / duplicate symbols (same name defined in N modules) | name-graph collision | over-selection (all owners) if widened, FN if wrongly narrowed | widen to all Visible owners (safe); strict Visible scoping; ambiguity → module tier |
| GF-09 | Ambiguous ownership | tests importing `parse` from two modules | same as GF-08 | same |
| GF-10 | Shared fixtures crossing modules | conftest chains span directories; autouse fixtures globally | FN if closure incomplete | A4 conftest directory closure + fixture-request strings; E-127 |
| GF-11 | Stale metadata | artifacts built at a different pin than the mounted patches assume | systematic corruption | integrity check at M1 load (hash of pin files inside artifact header); mismatch → defensive mode (ADV-18) |
| GF-12 | Cross-module references via strings | module paths in strings (config, dynamic import) | FN | string-literal module-path registry (P07 §4); partial coverage documented |
| GF-13 | Graph initialization overhead | loading 8 artifacts + building in-memory indexes costs CPU at runtime | charged 1:1 | serialization format budgeted (columnar binary, ≤ ~11 MB, startup ≤ 1.5 s ALLOCATION); measured E-79; fallback: lazy-load per-commit working set |

## 2. Per-graph-type conceptual behavior test (protocol requirement)

| Graph | What it must never do | Conceptual test (folded into E-125..E-128 batteries) |
| --- | --- | --- |
| File graph (coverage reverse) | omit a test that executed a file at the labeled run | replay per-test covered-file sets vs instrumentation raw log |
| Import graph | miss a transitive importer; direction inversion | diamond + cycle + re-export fixtures with asserted closure |
| Symbol graph (A2 view) | attach a name to the wrong module in the presence of duplicates | duplicate-symbol fixture; ambiguity → module tier assertion |
| Name graph (A5) | claim a name edge that crosses Visible scope; prune an essential edge | scope-violation fixtures; pruning only via corpus-gated flags |
| Coverage graph | treat import-only presence as execution | import-only fixture (test imports module without executing function) — assert NOT counted as coverage evidence |
| Fixture graph | miss conftest-inherited fixtures | nested-conftest fixture |
| Combined union (M6) | subtract anything; lose per-layer provenance in the audit trail | provenance assertion: every selected test carries ≥1 layer reason; union monotonicity property test |

## 3. Where merging graphs INCREASES error (protocol §6 required finding)

- M1: **Union of evidence is safe; union of STRUCTURES is fragile.** Merging graphs into one
  super-graph makes a single edge-type bug (direction, scoping, staleness) globally infect
  selection, destroys per-layer audit provenance, and couples unrelated failure modes.
  M5/M6 must keep per-layer indexes and union ONLY at selection time (current design —
  REAFFIRMED as a hard requirement).
- M2: **Intersection is where graphs kill.** Any design where layer B prunes layer A's
  selection (LANCE) inherits B's false negatives as misses. LANCE stays OFF unless E-14/E-17
  are perfect (already gated); this attack adds: even gated, intersection must never apply
  to safety-critical layers (L2b insurance, config-SUITE, R-rules) — write it as an
  invariant.
- M3: **Merging coverage with import edges as a single "dependency strength" metric**
  conflates execution evidence with structural adjacency (05_ §4) — rejected; keep separate.

## 4. Propagation algorithm failure modes (protocol five questions)

| Question | Verdict |
| --- | --- |
| 1. Stop too early? | Only if runtime traversal is used (GF-05). Build-time full closure + runtime intersection cannot stop early. REQUIRED: no runtime graph traversal. |
| 2. Expand too far? | Over-expansion = whole-suite selection = 36.8 s/commit economics collapse. Guard: expansion is bounded by construction (closure of the pin is finite); the risk is not runtime blowup but habitually-broad edges (GF-04) — measured, not feared. |
| 3. Prune an essential relationship? | Only via intersection (M2 above) or context gates. No runtime pruning in the design; build-time pruning is corpus-gated. |
| 4. Computationally expensive? | Precomputed closures make runtime O(|S|) set ops; the expensive path (B3/B5) is uncharged. Risk migrates to BUILD wall-clock (10 min) — measured at E-11/E-79 lineage. |
| 5. Excessive memory? | Columnar binary + bitsets budgeted ≤ ~11 MB on disk, ≤ 200 MB RSS ALLOCATED; measured E-79/E-85; defensive shedding order specified (E-68) — never shed safety layers. |

## 5. Simpler-representation recommendations (protocol §6 required)

| Proposed complexity | Verdict | Reason |
| --- | --- | --- |
| Single merged dependency super-graph | REJECT | M1 above |
| Runtime incremental closure per commit | REJECT → precomputed full closure | GF-05; CPU charged |
| Graph framework/library (networkx etc.) | REJECT (already D-0xx data freeze) | CPU + audit surface; plain dicts/arrays suffice |
| Six separate graph structures | CONDITIONAL KEEP with ablation duty | each structure must earn keep at E-58/E-69 removal rules; symbol graph already demoted to A2 view in P08 — no second system |
| Depth-limited approximation of closure | REJECT | unsound direction (FN); full closure is free at build |
| String-literal registry edges | KEEP | cheap, sound-direction (over-approx), attacks FN-04/12/13 |

Lane verdict: the graph architecture survives in its P08 form because its two hardest
properties (no runtime traversal; per-layer union with provenance) were already design
requirements. This lane converts them from implementation habits into asserted invariants
with conceptual tests, and rejects all merge/intersect/depth-cutoff simplifications that
would trade safety for elegance.

STATUS: RT-AG1 independent review COMPLETE.
