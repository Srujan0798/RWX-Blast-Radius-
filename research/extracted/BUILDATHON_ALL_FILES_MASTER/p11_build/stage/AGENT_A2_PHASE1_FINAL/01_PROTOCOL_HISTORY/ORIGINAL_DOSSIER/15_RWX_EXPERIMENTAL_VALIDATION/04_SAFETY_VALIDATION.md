# 04 — SAFETY VALIDATION (VALIDATION STAGE D)

PROTOCOL: P09 | STAGE: D — Safety of every proposed selection technique | OWNER: AG-3 (provenance/calibration) + AG-4 gate
STATUS: PLANNED. Safety is the property that the selected set contains every test that
fails. We distinguish four evidence classes and NEVER upgrade a technique beyond what
its experiments support: (1) STATIC SAFETY ARGUMENT — formal reasoning under stated
assumptions; (2) EMPIRICAL SAFETY EVIDENCE — zero misses on defined corpora; (3)
STATISTICAL CONFIDENCE — interval estimates from corpus sampling (e.g., Wilson on
P(miss | empty plan), E-08 lineage); (4) UNTESTED ASSUMPTION — explicitly labeled,
never load-bearing.

---

## 1. Techniques under evaluation (P09 §7 candidate list → P07/P08 naming)

| # | Technique | Architecture/artifact | Safety mechanism claim | Claimed class today |
| --- | --- | --- | --- | --- |
| 1 | File-level dependency selection | SENTINEL L1 | changed file → its tests is behaviorally complete IF tests only observe their own file | empirical (replay) + static argument weak (assumption often false) |
| 2 | Import-map analysis | L1 extension + import graph (A3) | import closure catches module-level coupling | static argument + empirical |
| 3 | AST-based symbol selection | SCRYER (A2/A4) | symbol-level dependency catches intra-file granularity | static argument partial (Python dynamics limit completeness) |
| 4 | NameRTS-inspired propagation | NAMER L2 (A5) | Def/Use name graph + reachability | empirical vs paper bands; NOT portable as claimed safety (S035: sqlglot not in paper's projects) |
| 5 | Coverage-based selection | BULWARK L1 (A1) | observed execution coverage at pin | empirical; static argument impossible (coverage is behavioral) |
| 6 | Fixture-aware expansion | fixture map (A4) | fixture dependencies pull in setup-owned tests | static + empirical |
| 7 | Hybrid graph analysis | LANCE/BULWARK unions | union of evidence sources covers gaps of each | empirical only (unions are not proofs) |
| 8 | Conservative fallback | AEGIS tiers + import-failure insurance + per-commit SUITE | uncertainty widens selection; unknown → SUITE | design guarantee (fallback completeness), verified by E-48 |
| 9 | Uncertainty-aware selection | AEGIS tier boundaries | unknown-relation → expand rather than drop | design guarantee + empirical fire-rate check |

## 2. What each technique must establish (per P09 §7)

For EACH technique, the Stage D experiments must measure:
(a) dependencies DISCOVERED (per category, with counts on the pin);
(b) dependencies MISSED (found by mutation corpus + dynamic battery, never guessed);
(c) effect of dynamic Python features on completeness (§3 battery);
(d) transitive relationship capture (2-hop, 3-hop chains planted synthetically);
(e) cross-module relationship preservation (cross-module mutation classes);
(f) uncertain-relation handling (does the tier actually EXPAND, with logged reasons).

## 3. Dynamic-feature battery (E-49 — the completeness attacker)

The 11 behaviors in P09 §7, each as a synthetic patch class with full-suite ground
truth generated at build time (free compute, D-044):

| Feature | Attack construction | Failure mode it exposes | Required selection response |
| --- | --- | --- | --- |
| Dynamic imports (importlib, __import__) | patch switches module by string | import graph blind to target | name-string registry edges (NAMER) or tier trigger |
| Inheritance | method moved/overridden in base class | subclass tests break without direct refs | class-closure edges; MRO-aware expansion |
| Shared variables | module-level constant changed | all importers of the constant affected | global/name-use edges; conservative expansion |
| Decorators | behavior-wrapping decorator edited | all decorated call sites affected | decorator→ decorated-set closure |
| Reflection / getattr strings | attribute accessed by string name | static analysis blind | string-literal registry (P07 C design) + trigger tier |
| Monkey patching | test/runtime replaces attribute | dependency invisible to static graph | conftest/patching trigger → widen to module tier |
| Import-time side effects | module body executes logic | import alone breaks behavior | import-edge sufficiency check; import-failure insurance |
| Global state | global mutated across modules | order/state-dependent failures | cross-module write edges; widen if ambiguous |
| Incomplete call graphs | C-extension / C-level dispatch | call edges missing | conservative floor for unknown callee kinds |
| Dynamic dispatch | virtual/duck-typed calls | receiver type unresolved | type-inference closure + uncertainty tier |
| getattr/string dispatch incl. sqlglot dialect registry | dialect/registry name strings | registry keys invisible to AST | registry-string edge extraction (build-time audit A6) |

Acceptance for EVERY technique against EVERY battery class: misses = 0 OR the class is
documented as requiring a broader tier whose fire-rate is measured (E-05 lineage) and
the fallback is exercised. A technique with an unhandled battery class is NOT safe and
cannot serve above the tier that covers the class.

## 4. Miss-cost asymmetry analysis (decision-theoretic framing)

For each technique t: expected score delta = savings(t) − 300 s × P(miss | t) ×
E[misses | miss] − CPU(t). With one sample commit showing 37 failing tests on a single
commit (VERIFIED FACT), a "usually safe" technique that drops a high-fanout commit can
lose more than a full day of savings in one commit. Experiments therefore report, per
technique: savings distribution AND per-class miss exposure — never averages alone
(sample mix assumption R-032: the final batch may sit outside the 30-commit support).

## 5. Evidence-class discipline (P09 §7 mandate)

- No technique may be called "formally safe" unless its static argument is written
  down, with assumptions, and survives the battery classes it claims.
- Empirical safety is corpus-relative: "misses = 0 on corpus X" is the ONLY permitted
  phrasing; "is safe" alone is prohibited in ledger rows.
- Statistical confidence (Wilson intervals on corpus miss rates) is permitted ONLY as
  corpus-relative statements; it is NOT a guarantee and never widens acceptance beyond
  misses = 0 on evaluated cases.
- Untested assumptions are logged in 18_/21_ (P07/P08 unresolved registers) and get an
  experiment ID or a demotion.

## 6. Stage D ledger (all PLANNED)

| ID | Technique | Hypothesis | Input | Procedure | Metrics | Acceptance | Failure condition | Compliance |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-41 | File-level selection | file→tests map is complete for non-crossing changes | L1 map + battery | replay battery classes | per-class misses | 0 misses on non-crossing classes | any miss on that class → map incomplete → widen | map built from pin run only (allowed artifact) |
| E-42 | Import-map | import closure covers module coupling | A3 import graph | battery + planted 2/3-hop chains | chain-capture rate, misses | 0 misses; 100% chain capture on planted cases | missed chain → closure bug | artifact compliance per D-044 |
| E-43 | AST symbol selection | symbol graph catches intra-file granularity | A2/A4 | battery + symbol-level mutations | per-class misses | 0 misses on static-reachable classes | miss → symbol extraction gap | AST analysis of pin sources only |
| E-44 | Name-graph propagation | name reachability covers def/use coupling | A5 name graph | battery + E-12 replay | skipping %, misses, collision stats | 0 misses; ≥ 30% duration-weighted skipping (E-12 band) | < 15% skipping or any miss → layer demoted per 13_/16 §8 trigger | no paper-metric transplanting (S035 discipline) |
| E-45 | Coverage-based selection | coverage map is behaviorally complete for observed behavior | A1 coverage map | replay + capture-semantics audit | per-test record completeness | every non-skipped test has non-empty record; 0 misses on replay | capture bug → fix before ANY layer uses A1 (E-11 gate) | coverage.py at pin, build-time only |
| E-46 | Fixture-aware expansion | fixture closure catches setup-coupled failures | fixture map | fixture-change battery classes | per-class misses | 0 misses on fixture classes | miss → closure incomplete | fixture map from pin conftest analysis |
| E-47 | Hybrid graph (unions) | union of evidence sources has no union-of-gaps | L1+L2+L1f+L3 stacks | full battery + corpus replay | per-class misses per union variant | 0 misses for BULWARK union; LANCE misses only on designated classes | miss on safety-first union → union is not a safety argument → demote | union built from allowed artifacts only |
| E-48 | Conservative fallback | uncertainty ALWAYS widens, never drops | M7 rules + tiers | force-uncertainty injections (F1–F11 chaos) | widening events, audit reasons, misses | 0 silent drops; every widening logged; 0 misses | any silent drop → GATE 4 fail | internal error ≠ uncertainty split per D-048 |
| E-49 | Dynamic-feature battery (meta-experiment) | the 11-feature corpus separates safe from unsafe techniques | synthetic corpus n ≥ 100 with generated labels | run ALL techniques on ALL classes; full-suite truth per patch | miss matrix technique × class | matrix complete; every non-zero cell has a tier/fallback response | unhandled non-zero cell → technique restricted | labels generated by us at build time with provenance; no official labels touched |

## 7. Outputs feeding later stages

- Safety matrix (technique × class, misses) → Stage E promotion eligibility; Stage F
  ablation guards (a component whose removal creates a non-zero matrix cell is
  NOT removable); GATE 4 evidence; 15_ reject rules (§5.1: any misses > 0 on evaluated
  corpora blocks promotion).

STATUS: Stage D PLANNED. All claims in §1 "claimed class today" column are
pre-experimental classifications and are expected to be revised by the battery.
