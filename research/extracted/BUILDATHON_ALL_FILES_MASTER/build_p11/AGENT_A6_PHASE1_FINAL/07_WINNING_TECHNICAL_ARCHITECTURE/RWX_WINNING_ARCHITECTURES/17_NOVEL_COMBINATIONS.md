# 17 — NOVEL COMBINATION INVESTIGATION

P07 FILE 17 | AGENT A1 | 2026-11-21 | Protocol first list §11: "Do not stop at the seven individual
architectures… For each combination determine whether it introduces genuine value or merely duplicates
information. Investigate opportunities for simplification. The best solution may be smaller than the
most complex one."

---

## 1. Combination register (the seven from the protocol, evaluated)

| # | Combination | Verdict | Analysis |
| --- | --- | --- | --- |
| 1 | AST + NameRTS-style graph | GENUINE (narrow) | AST symbol tables give SCRYER the changed-symbol set; the name graph gives the binding web. But P07 folds both into ONE extraction pass (bytecode+AST cross-checked, 05 §3) — keeping two separate AST stacks would duplicate ~70% of the machinery. Value = cross-check integrity, not two systems. |
| 2 | Coverage + static dependency propagation | GENUINE (the core) | The two are complements by construction: coverage records behavior, propagation repairs escape (23% class-level, R011). This IS BULWARK. No duplication risk: L1 ∩ L2 overlap is expected and cheap (set union); E-18 measures it. |
| 3 | Import graph + symbol graph | PARTIAL | Import topology is already a coarse projection of symbol bindings; a separate symbol-import stack duplicates it. Design answer: one artifact (A3) feeds L2b, one artifact (A5) feeds L2; they share element ids. Verdict: merge storage, keep semantics distinct (topology vs binding). |
| 4 | Dependency graph + uncertainty-aware fallback | GENUINE | Tiers T1–T3 are exactly "graph evidence classified by strength"; the fallback ladder converts graph blindness into supersets. Without AEGIS, the graph is unsound; without the graph, AEGIS has nothing to tier. |
| 5 | Hybrid selection + score-aware worker scheduling | GENUINE and MANDATORY | Selection quality changes the duration SHAPE (removes giants from small commits); PIVOT adapts automatically (W* falls as precision rises). Any selector without PIVOT concedes 8 s/commit on full-suite-shaped loads (VERIFIED 36.8 vs 44.8). |
| 6 | Incremental analysis + cached baseline metadata | GENUINE (the INTEGRAL thesis) | Nearly all intelligence precomputed; runtime does lookups + a small walk. The alternative (recompute at runtime) is both CPU-charged and contract-risky. |
| 7 | Multiple confidence tiers + conservative expansion | GENUINE | Tiers make conservatism *graded* instead of binary; expansion triggers are the tier boundaries' enforcement. AEGIS without L3 has no floor under unknown kinds; L3 without tiers would over-fire. |

## 2. Combinations examined and REJECTED (the negative results, documented not silent)

| Rejected combination | Reason |
| --- | --- |
| Coverage ∩ graph INTERSECTION as default | intersection can drop behavioral evidence; LANCE keeps it only behind corpus gates |
| Name graph + program-slicing closure (Weiser/HRB lineage) | slicing adds data-dependence precision the name over-approximation already subsumes at this scale; slice maintenance cost is pure liability here |
| Dynamic dependency capture (Ekstazi-style hashing) RUNTIME adaptation | contract forbids runtime test execution/history; the pattern survives only as build-time A1 hashing (H-01) |
| Test-prioritization × selection | score-invariant (order within workers irrelevant — makespan + fee only); rejected since P05 R-H1 |
| ML/predictive patch→tests model | banned-adjacent (kind→tests adjacency), non-generalizing, audit-hostile — R-H2 stands |

## 3. Simplification opportunities (protocol: the best solution may be smaller)

1. **One extraction pass** builds A2/A3/A5/A6/A7 together (single AST+bytecode walk) — five artifacts,
   one code path, one integrity check.
2. **L1b may be a view, not a layer**: in BULWARK core it adds evidence-backed tests inside already-
   selected files; if E-06/E-18 show zero marginal value, it disappears without touching anything else.
3. **The gate may be a constant**: if calibration is thin, θ0 stays unset → defensive floor; AEGIS shrinks
   to four R-rules.
4. **PIVOT best-of-3 may collapse to LPT-only** if E-15 shows the alternates never win on kit-shaped
   loads (expected: durations are so skewed that LPT is effectively optimal).
5. **The monster-test rule is a lookup, not logic**: d_max floors are computed, never special-cased.
6. **True minimum viable stack** = A1 + A3 + A6(file hashes) + PIVOT: three artifacts + arithmetic —
   that is SENTINEL+PIVOT, and it must exist BEFORE anything else (16 §6 sequence).

## 4. Composition graph (which combinations are load-bearing in INTEGRAL)

```
L1 ──┐
L1b ─┤
L2 ──┼── UNION ── AEGIS gate ── PIVOT ── EMIT     (load-bearing: L1∪L2b, gate, PIVOT)
L2b ─┤                                            (advisory: L1b)
L1f ─┤
L3 ──┘
```

Load-bearing = removing it changes safety economics (L1, L2b, gate, PIVOT). Advisory = pure value
play (L1b, L2's marginal reachability, L3 unless a trigger class fires). This is the ablation ladder's
prior ordering, to be confirmed by E-18, not assumed.
