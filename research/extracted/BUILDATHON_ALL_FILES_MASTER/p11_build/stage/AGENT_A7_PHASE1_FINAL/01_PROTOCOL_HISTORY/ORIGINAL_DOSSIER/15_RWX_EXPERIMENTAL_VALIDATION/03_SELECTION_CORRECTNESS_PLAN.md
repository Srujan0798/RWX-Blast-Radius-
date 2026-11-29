# 03 — TEST-SELECTION CORRECTNESS PLAN (VALIDATION STAGE C)

PROTOCOL: P09 | STAGE: C — Test-selection correctness | OWNER: AG-6 (selector M2–M9) with AG-4 gate
STATUS: PLANNED. This is the most important correctness stage: a missed failing test
costs 300 s for the WHOLE commit — one miss can erase the advantage of an entire day
of optimization (miss economics: 300 s = 8.15 full-suite commits at 36.817 s, P07).

---

## 1. Ground truth policy (anti-fabrication, hard boundary)

- ONLY permissible ground truth: (a) official sample answers.json shipped with the kit
  (30 commits, 73 failing-test slots, 12 zero-fail commits — VERIFIED FACT from S009);
  (b) failure labels we GENERATE ourselves at build time by running the full labeled
  suite on patches WE construct (mutation/structural corpus, E-04/E-14 lineage) —
  recorded with provenance; (c) any failing-set information the official practice
  channel explicitly publishes in Phase 2.
- PROHIBITED: inventing labels; inferring labels from test names; using the 30-sample
  failing sets to build any patch→test lookup (compliance rule S009/README "no answers
  worked out ahead of time"); treating our replay as official evaluator output.

## 2. Definitions (per P09 §6)

| Symbol | Definition | Source |
| --- | --- | --- |
| A — Selected test set | numbers our program emits for commit c | our stdout |
| B — Ground-truth failing tests | numbers in answers["commits"][c]["failing"] (or generated corpus label) | official/sample or provenance-tracked |
| C — Missed failing tests | B \ A | computed |
| D — Unnecessary selected tests | A \ (relevant set) where relevant = failing ∪ (structurally implicated — see §4 note) | computed |
| E — Per-commit selection correctness | per-commit table of A, B, C, D, cost, penalty | ledger row |
| F — Aggregate correctness | Σ over commits: miss count, penalty, cost, aggregate score | ledger row |

A test counts as FAILING iff pytest reports failure, error or timeout, or its file
cannot be imported; one failing subtest fails the whole test (S009). The `skipped`
test cannot fail.

## 3. Metrics — with their official status made explicit

| Metric | Formula | Role | HARD RULE |
| --- | --- | --- | --- |
| Miss count | Σ_c | B_c \ A_c ≠ 0 | PRIMARY safety metric; acceptance for promotion is misses = 0 |
| Official miss penalty | 300 s × commits-with-≥1-miss | PRIMARY score term | always reported separately from classification metrics |
| Per-commit cost | max worker load + 2 s × W | PRIMARY cost metric | ms arithmetic |
| Aggregate score | Σ costs + penalty (+ CPU) | THE judge | lower is better; the ONLY comparison currency |
| Precision | \|A ∩ relevant\| / \|A\| | diagnostic only | NEVER substitutes for score |
| Recall | \|A ∩ B\| / \|B\| = per-commit safety fraction | diagnostic only | 0.99 recall can still be catastrophic: one missed test = +300 s |
| False positives | selected-but-not-relevant tests | diagnostic only | drives ablation (Stage F), not acceptance |
| False negatives | missed failing tests | diagnostic alias of C | same 300 s asymmetry applies |
| Selection ratio | \|A\| / 1,620 | efficiency diagnostic | reported alongside duration-weighted ratio |

Note on "relevant": for diagnosis we use relevant = B ∪ (tests statically/coverage-
implicated by the patch per the architecture's own analysis). Precision against that
denominator measures over-selection; precision against B alone would punish harmless
supersets that are officially free of penalty except through cost. Both variants are
reported (P⁺ and P⁰) to avoid metric gaming.

## 4. Replay protocol (E-35; the Stage C backbone)

1. Load kit archive; mount sample commits + tests.json (DEV-only answers.json readable
   by the HARNESS, never by the selector).
2. For each architecture variant (P07 candidates + P08 stack + backup): run container
   under official flags; capture stdout.
3. Validate output (Stage B validator) — invalid output → correctness row fails
   automatically regardless of selection quality.
4. Compute per-commit table E/F and metrics §3; write ledger rows with reproduction
   commands.
5. Repeat 3× (score = median) to neutralize CPU-side noise in the +CPU total; simulated
   plane is deterministic (ms arithmetic) and must be identical across repeats.

## 5. Required outputs per run (P09 §6 mandate — all 8)

miss count; missed commit list (ids); false-positive count (P⁰/P⁺ bases); candidate
selection count; selection ratio; official miss penalty (s); per-commit cost table;
aggregate score (s). Ledger schema fields map 1:1 (14_).

## 6. Expected-value predictions registered BEFORE replay (falsifiable, not claims)

| Architecture (P07/P08 naming) | Prediction to test | Refuted if |
| --- | --- | --- |
| SENTINEL (conservative file/coverage) | misses = 0 on replay; simulated ≈ file-oracle band (P07 est. 256.5 s/30 commits ±) | any miss → SENTINEL unsafe as fallback floor |
| SCRYER (AST symbol) | misses = 0; savings > SENTINEL | miss > 0 → symbol layer demoted |
| NAMER (name-graph) | misses = 0; skipping ≥ 30% duration-weighted (E-02 band) | miss > 0 → NAMER restricted/demoted |
| BULWARK (coverage+graph hybrid, safety-first) | misses = 0; best cost/safety joint | miss > 0 → hybrid unsafe |
| LANCE (selective hybrid variant) | misses = 0; cost < BULWARK | miss > 0 → LANCE demoted to BULWARK (D-042 ladder) |
| AEGIS (uncertainty tiers overlay) | misses = 0; zero incremental misses vs base | any tier boundary leak → tighten tiers |
| INTEGRAL (P08 primary full stack) | misses = 0; aggregate < every individual candidate | miss > 0 → GATE 4 fail; fallback to backup |
| SENTINEL+PIVOT (P08 backup) | misses = 0; score between SENTINEL and INTEGRAL | miss > 0 → backup invalid → escalate |

All numbers above are P07/P08 hypotheses carried forward; Stage C exists to attack
them. None is claimed as achieved.

## 7. Stage C ledger (all PLANNED)

| ID | Hypothesis | Input | Procedure | Metrics | Acceptance | Failure condition | Compliance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-35 | Replay harness produces per-commit correctness tables for any variant | kit archive + variant container | §4 protocol | tables A–F | tables complete for 30/30 commits | missing table → harness bug | answers.json never mounted into selector |
| E-36 | Official-penalty decomposition is exact and separate | replay outputs | compute miss penalty vs cost split per commit | penalty, cost, aggregate | penalty equals 300 × miss-commits exactly | any mismatch → scorer bug (links E-21) | ms arithmetic only |
| E-37 | Precision/recall are reported WITHOUT replacing score | replay outputs | compute P⁰/P⁺/recall/FP | classification metrics | reported as diagnostics only | metric used as acceptance in place of score → protocol violation | — |
| E-38 | Selection-ratio/cost curve characterizes each variant | replay outputs | sweep variant × commit; ratio vs cost | ratio, duration-weighted ratio, cost | curve monotone per variant | non-monotone anomaly → analysis bug | — |
| E-39 | Cross-architecture correctness league under official score | all variants | E-35 over all; rank by aggregate | aggregate scores | ranking table with misses=0 required for ANY promotion | misses > 0 for a variant → variant blocked from promotion (15_ §5) | same dataset/scorer for all |
| E-40 | Replay is reproducible | any variant | double-run byte-diff | digest pair | identical bytes ×2 | diff → determinism bug (links E-94) | reproduction command in every row |

## 8. Stage C outputs feed

- GATE 3/GATE 4 evidence (12_): "no known missed failing tests in evaluated cases".
- Stage E league table (E-51..E-57) primary input.
- Stage F ablation denominators (selection sizes, costs).
- 15_ decision rules: the promotion/demotion ladder is driven by miss count first,
  aggregate second.

STATUS: Stage C PLANNED. Zero replays executed to date; all predictions are registered
hypotheses awaiting attack.
