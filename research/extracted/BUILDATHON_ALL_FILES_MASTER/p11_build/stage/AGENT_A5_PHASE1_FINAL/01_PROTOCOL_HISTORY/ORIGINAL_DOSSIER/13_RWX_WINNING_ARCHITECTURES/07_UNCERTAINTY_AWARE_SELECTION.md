# 07 — ARCHITECTURE E: AEGIS (UNCERTAINTY-AWARE CONSERVATIVE SELECTION)

P07 FILE 07 | AGENT A1 | 2026-11-21 | Family E (first list §4-E; refined §8 — "a particularly
important research direction"). Requirement honored: no invented probabilities; any probabilistic
element carries a calibration methodology; empirical confidence is explicitly distinguished from
formal safety guarantees.

---

## 1. The uncertainty inventory (refined §8 evidence classes, each mapped to a response)

| Evidence class | Example on sqlglot | Uncertainty channel | Response |
| --- | --- | --- | --- |
| Known direct dependency | test covers the changed function | none material | T1 include |
| Known indirect dependency | test imports changed module; graph reachability | propagation soundness | T2 include |
| Potential dynamic dependency | getattr registry, plugin hook, monkeypatch | invisible binding | L3 trigger → superset; T3 include |
| Incomplete static relations | coverage escape (~23% class-level, DeFlaker R011) | behavioral record blind spot | L2/L2b backstop |
| Shared state | module-level caches (sqlglot has several) | cross-module flow | never-prune rule (05 §5) |
| Reflection / dynamic dispatch | exp class registry | string-keyed lookup | string-literal edges (05 §4) |
| Import-time behavior | module body side effects | any module-level change | module+importers whole-file rule |
| Unknown changes | comment-only "harmless" patches (official warning), new files, binary files | classification itself fails | R-rules + gate (§5) |

## 2. Tier definitions (deterministic membership — a test's tier is computed, not estimated)

- **T1 — strong direct evidence**: t's coverage record intersects a changed function's line range;
  or t's file IS changed; or t directly imports a changed module (top-level import binding).
- **T2 — indirect dependency evidence**: name-graph reachability within Visible[t]; or coverage of a
  changed module at file granularity without function intersection; or fixture-closure membership.
- **T3 — weak/uncertain relations**: cross-module name collision paths; string-literal-only edges;
  trigger-registry hits; negative-evidence elements (05 §2) touched by the patch.
- **T4 — no evidence**: no layer produced any relation to the change.

## 3. Decision policy (protocol §4-E tiers, concretized)

1. Include T1 ∪ T2 ∪ T3. Exclusions only where the rule itself is exclusion-safe: T3 has no
   exclusion; T4 is the only excluded class.
2. The tier union's total extra duration is dominated by T3 — and T3 tests are typically ms-scale;
   on kit data the entire suite's median is 3 ms — so **inclusion is nearly free where it matters**
   (insurance economics: 300 s vs fractions of a second).
3. If S = ∅ after tiers: **AEGIS gate** (§5) decides empty plan vs minimal defensive plan.
4. If the patch trips a structural-risk rule (top-level structure change, config file, conftest,
   non-parseable source): conservative expansion per R-rules (importers whole-file or full suite).
5. Never emit a test number that is skipped/unknown/duplicated (output validity, file 13).

## 4. The import-failure insurance rule (P07 addition; feeds BULWARK/LANCE)

Official semantics: a test fails if its file cannot be imported; then EVERY test in that file fails
simultaneously. Therefore any patch that can break a test file's import chain must select those test
files WHOLE (intra-file refinement would be unsound there). Soundness rule implemented cheaply:

- `ast.parse` every changed .py file at runtime (≈ms; a syntax error → module import fails → ALL
  importing test files selected whole + the changed file's own tests whole).
- Diff the build-time top-level symbol table (names/arity/classes/__all__) of changed files: any
  structural delta (def/class added/removed/renamed at module top level, import list change) →
  structural-change flag → whole-file importers (L2b).
- Body-only patches (parse OK + no structural delta) are import-safe by construction → intra-file
  refinement is sound for the import-failure class. (Residual: import-time side effects of body code
  — covered by T2/module-level rules, and by the labeled-run evidence.)

## 5. Calibrated no-impact gate (the ONLY probabilistic element; methodology per H-07/E-08)

- Empty plan costs 0 and is the right answer for a change that breaks nothing; a wrong empty plan
  costs 300. Empty is better iff P(miss | all-layers-empty) < C_def/300 (C_def = defensive plan cost).
- The design uses **θ0 = 6.15%** = (12.3% break-even for a full-suite defensive plan) ÷ 2 safety
  factor. P̂ is measured on a synthetic patch corpus + sample replay (dev-time ONLY), reported with
  Wilson intervals, n ≥ 100, stratified by diff-shape × duration-class (H-09); recalibrated at the
  final build (E-10). If the corpus is thin or the interval is wide, the gate is DISABLED and the
  defensive floor applies — a documented downgrade, not a silent assumption.
- **Classification boundary honored**: the gate fires on "all analysis layers empty", never on a
  patch-category label. There is no `kind → tests` table anywhere (D-039; 12 §3).

## 6. Empirical confidence vs formal guarantee (required distinction)

The only formal statement available is the Rothermel–Harrold class: selecting every test that
*exercises* modified code is safe under (a) deterministic tests, (b) a behaviorally complete
coverage relation, (c) failures manifest when faulty code is exercised. Python violates (b) in
general (dynamic binding, import-time execution), so **every selection rule in this dossier is
empirical risk reduction** — the formal guarantee is approximated by layered over-approximation
(L1 behavioral ∪ L2 structural ∪ L2b topological ∪ L3 dynamic), plus the corpus backstop (E-14:
a mutation-injection suite where ANY miss is a hard fail). We claim calibrated confidence with
measured intervals — never certainty — and the architecture's fallback ladder (tiers → structural
rules → full suite) is the guarantee-shaped envelope around that confidence.

## 7. Cost of missing one failure vs running more tests (kit arithmetic)

One miss = 300 s = 8.15 full-suite commits (36.82 s) = 23.8 optimizer-file commits (12.61 s). The
marginal cost of including a typical T3 candidate is ≤ its duration (median 3 ms). The only
expensive insurance is whole heavy files (12.6–31.1 s) — reserved for structural-risk patches where
the miss probability is structurally elevated (import cascade, registry rename). This asymmetry,
not any probability estimate, is what drives the tier thresholds.

## 8. Self-challenge and rejection conditions

Strongest counterargument: tier *membership* looks objective but the tier BOUNDARIES are judgment
calls; a boundary drawn wrong (e.g., "top-level import binding" missed for a conditional import)
is a silent T4 misclassification → miss. Mitigation: conditional/dynamic import statements are
themselves trigger-registry entries at build time (they cannot be T4 by construction). Second:
the gate θ0 is calibrated on OUR synthetic corpus — final-batch change kinds may sit outside its
support (R-008/R-032) → recalibration at final build + conservative θ + disable-on-thin-evidence.
Rejection conditions: gate disabled if calibration corpus is insufficient; tier policy collapses to
BULWARK-union if E-14 shows any tier-boundary miss. Phase 2 validation: E-05 (triggers), E-08
(gate calibration), E-14, E-17.
