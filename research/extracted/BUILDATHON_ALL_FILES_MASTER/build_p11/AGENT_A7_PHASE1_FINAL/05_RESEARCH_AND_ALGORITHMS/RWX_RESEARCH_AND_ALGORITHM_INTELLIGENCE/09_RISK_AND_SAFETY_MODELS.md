# 09 — RISK AND SAFETY MODELS (RESEARCH AREA G)

P05 FILE 09 | AGENT A1 | 2026-11-21 | All constants from the official kit SCORING.md (S005, verbatim-archived) and kit tests.json (1620 tests, 103.047 s, largest 28.817 s; 12/30 sample commits zero-break). Arithmetic code-verified: scripts/p05_math_check.py. Distinguishes FORMAL guarantees from STATISTICAL estimates throughout (protocol §9 requirement).

## 1. The scoring function as a risk model

Per commit c (verified rules [kit SCORING]):
- worker load = Σ round(seconds×1000) ms of assigned tests; cost_c = max_k load_k + 2000 ms × k_c (k_c = nonempty workers after empty-drop); empty plan → cost 0.
- miss_c = 1 iff ≥1 failing test of c is unselected; each miss adds 300 s (once per commit, regardless of how many failing tests were missed).
- run total = Σ_c cost_c + 300 × Σ_c miss_c + CPU_time(container, all processes, µs).
- submission = median of 3 runs; lower better.

Structural consequences:
1. **Per-commit penalty, not per-test**: one missed failing test costs the same 300 s as five. This makes per-commit miss PROBABILITY — not expected missed-test count — the quantity to minimize.
2. **Asymmetry**: 300 s vs 36.82 s (optimal full-suite plan cost at k=4) → one miss = 8.1× an optimally executed full-suite commit. [p05_math_check.py]
3. **Selection and assignment are separable**: membership affects both cost and miss risk; assignment affects only cost. (Ordering affects neither — file 11.)

## 2. Formal vs statistical safety

FORMAL guarantee (what can actually be proven): IF the dependency model is a true over-approximation of "tests whose outcome can change" for every modification the batch can contain, THEN misses = 0 (a.s.). In Python the antecedent is unprovable-in-strength for arbitrary patches because of the verified dynamic constructs (03 §1.3): import-time execution, dynamic imports, runtime name resolution, module __getattr__, mutable module dicts. What remains formally provable in OUR favor:
- union-closure of two over-approximations is an over-approximation (L1 ∪ L2 safe if each is);
- expanding never loses safety (monotonicity of selection);
- "new/never-observed tests always selected" (Ekstazi's rule [R006 FULL TEXT]) is a formal patch over the unobserved-run gap.

STATISTICAL estimates (everything else): P(miss | strategy) must be MEASURED on ground truth we generate ourselves:
- sample-set commits (30 commits with answers; development-only — never mounted at runtime [kit README]);
- build-time synthetic patches: mutation operators over the pin (mutmut/cosmic-ray classes [P04-verified tools]) + real diff-like edits; full-suite ground truth per patch (103 s per patch on 4 build CPUs — hundreds of patches fit the free build);
- measured quantity: fraction of patches where the strategy's selection misses ≥1 failing test = P̂(miss) per strategy per patch-class.

Every uncertainty threshold shipped in the product must carry: the patch-class histogram it was calibrated on, the sample size, and a re-calibration rule (re-run calibration at build time for the FINAL unseen batch — allowed: build runs the suite).

## 3. Expected-score decomposition and the over-selection break-even

Expected per-commit cost of strategy S vs always-full-suite F:
E[cost_S] = E[makespan_S + 2·k_S] + 300·P_S(miss); E[cost_F] = E[makespan_F + 2·k_F] (P_F = 0).

Strategy S beats F iff E[makespan_S + 2k_S] + 300·P_S(miss) < E[cost_F]. Two verified reference points:
- F (full suite, k=4): 36.82 s [p05_math_check.py].
- A patch whose selected workload T' = 10 s: k=1 plan costs 12 s → margin = 24.8 s; S beats F iff P_S(miss) < 24.8/300 = 8.3%.
- Empty plan (T'=0): margin = 36.82 s → beats F iff P(miss | no-impact verdict) < 12.3%.

Marginal over-selection rule (per test t of duration d, k workers): adding t costs ≈ d/k on the critical path (balanced regime); it is worth adding iff P(t prevents a miss) × 300 > d/k. Verified break-evens: d = 28.817 s, k=4 → 2.4%; d = 1 s, k=4 → 0.1%. Interpretation: **unless we have a specific reason to believe a dependency is spurious (measured, not guessed), over-selection is the rational default.** The dominant design error would be aggressive pruning to save worker seconds that cost 300 s when wrong.

## 4. Risk-aware selection strategies (protocol §9 list, mapped)

| Strategy | Mechanism | Safety class | Calibration requirement |
| --- | --- | --- | --- |
| Conservative static analysis | union of import + name graphs, no evidence pruning | Formal-over-approx (modulo enumerated constructs) | None (but measure precision) |
| Hybrid dependency propagation | L1 coverage ∪ L2 static ∪ L3 triggers | Statistical unless each layer over-approximates | P̂(miss) per layer union |
| Uncertainty-aware selection | attach ambiguity class to each changed element; ambiguity ⇒ expand | Statistical | P̂(miss | ambiguity class) |
| Change-impact confidence | confidence = min over evidence layers; threshold θ | Statistical | ROC over θ on synthetic patches |
| Conservative fallback | below-threshold commits escalate to directory / full-suite plan | Hybrid | Threshold from §3 margins |
| Safe over-approximation | expand to module-level closure on any unmodeled construct hit | Formal-ish (construct must be truly unmodeled) | Construct-detection audit at build |
| Empty-plan gate | plan [] only when all layers empty AND P̂ < θ0 | Statistical | θ0 = 12.3% bound (can tighten) |

Anti-patterns identified by the research (all with evidence): failure-history reruns (Ekstazi forcefailing [R006], pytest --lf [R021]) — banned pattern; regex file mapping (BabelRTS 76.6% safety [R012]); coverage-only selection (DeFlaker's ~23% escape [R011]); method-granularity dependency caching (Ekstazi's unsafety argument [R006]).

## 5. The no-probability-invention rule

P05 explicitly forbids inventing probability estimates. Therefore the product ships NO prior probabilities of test failure. All thresholds are (a) derived from measured P̂ on self-generated ground truth at build time, or (b) worst-case margins computed from the scoring arithmetic (§3). Where neither exists, the model defaults to EXPANSION (safe side). Formal guarantees are claimed ONLY for union-closure monotonicity and the always-select-new rule.

## 6. Calibration protocol (Phase 2 executable)

1. Build-time generator: sample N synthetic patches stratified by diff shape (single-file small edit; multi-file; new-file; test-file-only; conftest/fixture edit; dialect-module edit; optimizer edit; shared-module edit). [stratification justified by FineRTS change-kind evidence [R041 METADATA]]
2. Ground truth: run full suite per patch (≈103 s each; N×103 s ≪ 10-min build only for small N — schedule across builds or accept multi-build calibration; FINAL batch calibration may use the build of the final submission).
3. For each strategy/threshold: compute selection, check misses, record P̂ with Wilson intervals; pick thresholds meeting §3 margins with safety factor ≥2.
4. Log every calibration artifact into BENCHMARK_LEDGER with provenance (P04 audit-chain requirement [10_/08 §3]).

## 7. Conclusion list

1. Minimize per-commit miss probability, not missed-test count; inclusiveness dominates by 8.1×. [kit arithmetic]
2. Formal claims restricted to over-approximation union + always-select-new; everything else is measured. [CPython DOCS + synthesis]
3. Over-selection is nearly free (0.1–2.4% break-even at k=4); aggressive precision is the research-documented failure mode. [R006/R011/R012]
4. The empty-plan gate is the highest-leverage statistical decision (12.3% break-even at 40% zero-break sample rate) and MUST be calibrated, never assumed. [kit + arithmetic]
5. Every shipped threshold carries provenance: calibration set, size, interval, re-calibration rule. [protocol §9 + P04 audit chain]
