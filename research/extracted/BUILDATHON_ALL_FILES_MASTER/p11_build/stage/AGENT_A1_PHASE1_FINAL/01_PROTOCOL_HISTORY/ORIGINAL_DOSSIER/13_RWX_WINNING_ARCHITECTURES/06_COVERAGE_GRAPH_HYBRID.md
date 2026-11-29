# 06 — ARCHITECTURE D: BULWARK & LANCE (COVERAGE + GRAPH HYBRIDS, TWO DISTINCT DESIGNS)

P07 FILE 06 | AGENT A1 | 2026-11-21 | Family D (first list §4-D; refined §7 — "Develop at least two
distinct hybrid designs. One should prioritize safety. The other should investigate higher selectivity
while maintaining a defensible safety strategy."). BULWARK = the safety design; LANCE = the selectivity
design. Both consume the same evidence layers; they differ in the COMBINATION RULE, which is the
actual design decision.

---

## 1. The evidence layers (shared substrate)

| Layer | Evidence | Knowledge source | Authority |
| --- | --- | --- | --- |
| L1 | coverage-hash union: tests whose recorded per-test file sets contain any content-changed file | build-time labeled coverage run (H-01) | **behavioral baseline — authoritative** |
| L1b | function-range refinement INSIDE files L1 already selected (H-05) | same run, function-range table | refinement, never shrinks below file |
| L2 | name-graph reachability from changed elements (NAMER, file 05) | pin AST+bytecode + labeled AN[t] | completeness backstop (coverage escape) |
| L2b | static import backstop: transitive importers of changed modules; whole-file for structurally-changed modules | pin import graph (H-03) | completeness backstop + import-failure insurance |
| L1f | fixture map: tests bound to changed fixtures/conftest | build-time fixture closure | correctness on fixture-kind changes |
| L3 | trigger registry: dynamic-import sites, getattr registries, shared-var writers, eval/exec, module `__getattr__` | build-time audit (H-06) | ambiguity → superset |
| R | structural risk rules: config/setup/pyproject → full suite; docs/assets → no-impact analysis; unparseable → full suite | patch-content analysis | unconditional |

Layer authority answer (refined §7 questions): **coverage is authoritative** (it records actual
behavior), **import dependencies EXPAND coverage matches** (they repair escape), **symbol/name
relationships improve precision only inside already-safe regions** (L1b/LANCE), **incomplete coverage
is handled by L2/L2b/L3, not by hope**, **propagation is directional** (changed → used-by, reverse
Def/Use edges; never the forward "what does the changed code use" direction, which would select
everything sqlglot's parser touches), **transitive expansion is bounded by import-scoped Visible
sets**, and **unknown dependencies are identified by a negative-evidence audit at build time**
(elements with zero coverage and zero test-side names are listed; patches touching them route through
L3/L2b conservatively).

## 2. Information combination ORDER (refined §7: "Explain the order in which information is combined")

```
1  parse patch            → changed files (+ parse check; unparseable → R full-suite)
2  classify files         → source / test / fixture / config / docs / non-Python
3  changed elements       → bytecode+AST checksum diff (NAMER §3)  [structural-change flag]
4  L1                     → coverage-hash union hits
5  L1b                    → refine inside L1-selected files (function ranges ∩ hunks)
6  L2                     → name-graph reachability (if any changed elements)
7  L2b                    → importers; whole-file if structural-change flag
8  L1f                    → fixture closure (conftest changes → dependent files)
9  L3                     → trigger hits → tiered expansion (module/dir/suite)
10 R                      → unconditional rules
11 UNION all + dedupe     → candidate set S
12 AEGIS gate (file 07)   → empty plan iff calibrated; else minimal defensive floor
13 PIVOT                  → exact worker assignment → emit
```

Duplicate relationships and over-expansion: L1 ∩ L2 overlap is expected to be large (a test that
covers a changed file usually also references its names) — that duplication is CHEAP (set union) and
is measured, not assumed, in E-18 ablation; the danger is not duplication but *compounding* expansion:
L2 reachability on a hub name (e.g. `Parser.parse_tokenizer`) can fan out to hundreds of tests. Two
containments: (a) Visible[t] import scoping, (b) the expansion is duration-weighted monitored in E-12
— if the L2 marginal cost exceeds a measured budget (L2 adds >30% of the stack's per-commit cost for
<5% additional union), L2 narrows to module-level granularity.

## 3. BULWARK (safety-first hybrid) — exact semantics

S_BULWARK = L1 ∪ L1b-union-closed ∪ L2 ∪ L2b ∪ L1f ∪ L3-expansion ∪ R-mandated.

- L1b in BULWARK is **advisory-precision only**: it may reduce WITHIN-file granularity never below
  the file; in practice BULWARK keeps file membership intact and lets PIVOT pack the durations.
- Safety property (empirical, not formal): every layer is monotone in evidence; the union is a
  superset of each single-source safe set; on the sample replay target is misses=0 (E-18).
- Cost: the largest false-positive layer dominates; expected per-commit cost between file-oracle
  (8.55 s avg) and moderate inflation — E-13/E-18 measure.
- When BULWARK is right: default posture; zero-miss ambition; audit-friendly story ("we unioned every
  sanctioned evidence source").

## 4. LANCE (selectivity hybrid) — exact semantics

A test t is included iff ANY of:
1. **Direct behavioral signal**: t covers a changed function (L1 ∩ function-range ∩ hunk), or
2. **Two independent signals**: any two of {L1 file hit, L2 reachability, L2b import hit, L1f fixture
   hit}, or
3. **Orphan rule**: the changed element has NO test evidence anywhere → include its module's tests ∪
   transitive importers (whole-file),
4. **Self/structural/self-test rules**: changed test file → whole file; structural module change →
   whole importing test files; config → full suite (R).

- Independence definition (defensible, not probabilistic): the two signals must come from different
  evidence FAMILIES (behavioral coverage vs structural graph vs import topology vs fixture binding) —
  correlated duplicates within one family don't count.
- Safety posture: LANCE is **empirical risk reduction with an explicit guarantee-shaped rule set**, not
  a formal guarantee. It is admissible ONLY behind E-14 (misses=0 on the mutation corpus) and E-17
  (zero misses on the unseen-kind stress set); any corpus miss demotes LANCE to BULWARK permanently
  for the submission (16 §8 switch conditions).
- Expected value: on the sample set, LANCE saves most of the 13 optimizer-file commits' inflation
  (12.61 → ~2–4 s each); estimated saving vs BULWARK ≈ 100–150 s per 40-commit batch (TECHNICAL
  INFERENCE; E-13 measures).

## 5. Does the combination add safety or precision beyond each method alone? (refined §7 final question)

Safety: yes — measurably in kind, not in numbers we may claim: coverage alone misses escape; graph
alone misses behavior not reflected in names (import-time state); imports alone are file-coarse and
blind to function-level relevance; the union closes each other's holes, and the trigger registry
converts the residual unknown into supersets. Precision: only L1b/LANCE add precision; pure union
adds none. The honest summary: **the hybrid's value is safety-composition; its precision is rented
from refinement stages that must individually prove soundness in Phase 2.**

## 6. Self-challenge and rejection conditions

BULWARK counterargument: union-of-evidence can be *worse than useless* if one layer is junk — a
miscalibrated fixture map could select half the suite; every layer must earn union membership with a
measured false-positive budget (E-18 per-layer ablation). LANCE counterargument: two-independent-
signals is exactly the rule that fails on correlated blind spots — dynamic dispatch defeats BOTH the
coverage record (escape) and the name graph (invisible binding) simultaneously; the corpus (E-14) is
the only thing standing between LANCE and a 300 s miss, so LANCE's admissibility is corpus-gated,
never intuition-gated. Rejection conditions: any E-14/E-17 miss for LANCE (→ BULWARK); L2 marginal
cost breach for both (→ module-granularity L2); artifact budget breach (→ drop AN[t] to per-file
aggregates). Phase 2 validation: E-13 (bounds), E-14 (safety), E-17 (stress), E-18 (ablation ladder).
