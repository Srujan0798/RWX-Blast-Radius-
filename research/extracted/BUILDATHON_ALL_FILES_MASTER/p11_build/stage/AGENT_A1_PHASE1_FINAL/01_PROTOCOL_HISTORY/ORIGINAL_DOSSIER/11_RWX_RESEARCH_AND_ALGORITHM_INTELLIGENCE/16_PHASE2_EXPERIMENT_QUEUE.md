# 16 — PHASE 2 EXPERIMENT QUEUE

P05 FILE 16 | AGENT A1 | 2026-11-21 | Ordering principle: artifacts first (everything depends on E-01/E-02), safety next (miss prevention before precision), economics last (scheduling after selection stabilizes). Timeboxes respect the compressed Phase-1→Phase-2 window under D-021 margin policy (final entry ≥2 h before the earlier cutoff reading; no new work inside the last 3 h). Every experiment has an objective pass/fail condition — a hypothesis without a gate does not ship.

## Queue

| ID | Experiment | Tests hypothesis | Depends on | Method (condensed) | Timebox | PASS | FAIL action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-00 | Pin reproduction harness | infrastructure | — | Docker build from kit Makefile flags; verify tests.json/commit counts vs kit; local scorer = kit score.py logic | 0.5 d | build reproduces kit sample numbers exactly | fix harness before anything else |
| E-01 | Baseline coverage/hash map (L1) | H-01 | E-00 | one coverage.py run (dynamic_context=test_function, branch) at pin → per-test file-hash sets + reverse index; replay sample commits | 1 d | misses=0 on observed-run replay; savings recorded; artifact <20 MB | diagnose capture semantics (context assignment, parallel combine) before proceeding |
| E-02 | Name-graph static core (L2) | H-02 | E-00 | bytecode co_names + tree-sitter extraction → Def/Use graph + propagation; replay | 1.5 d | ≥30% duration-weighted skipping at 0 misses (non-trigger classes) | measure per-stage loss; compare vs EkstaP-band (7.42%) and BabelRTS-band (28.36%) references |
| E-02b | Static backstop for uncovered tests (L2b) | H-03 | E-02 | reverse module→test index; synthetic new-test patches | 0.5 d | index covers 100% of uncovered-test subset; 0 misses | widen closure; re-test |
| E-03 | Build-time probed run (optional CF pruning) | H-10 | E-02 | probe top expansion names; one probed suite run in build; restore sources | 0.5 d | build <10 min AND 0 misses AND ≥10pp skipping gain vs E-02 | drop to E-02 configuration (no CF pruning) — documented |
| E-04 | Calibration corpus (synthetic patches) | H-09 | E-00 | mutation-tool-class + realistic-diff generator; full-suite ground truth per patch; stratify diff-shape × duration-class | 1 d (spread across builds) | n≥100 patches with ground truth + provenance ledger rows | reduce scope to sample set + top-3 diff classes; record limitation |
| E-05 | Trigger registry + tiered expansion (L3) | H-06 | E-02 | build audit for dynamic constructs; tier rules; replay dynamic-construct synthetic patches | 0.5 d | 0 misses on trigger-class patches; fire rate recorded | tighten/loosen tiers by measured fire rate |
| E-06 | Function-range refinement (L1b) | H-05 | E-01 | function-range table over coverage; refine inside selected files only | 0.5 d | ≥2 s median duration saving AND union misses=0 | reject refinement (keep file-level) |
| E-07 | Adaptive worker allocation | H-08 | E-01 | k=1..8 search + LPT per commit; compare vs fixed-k baselines on replay | 0.5 d | per-commit cost ≤ LPT bound; kit-number optimum k=4 reproduced; small patches k=1 | n/a (deterministic arithmetic — failure means harness bug) |
| E-08 | No-impact gate calibration | H-07 | E-04, E-05 | P̂(miss | all-empty) on corpus; Wilson intervals; θ0 = 12.3%/2 | 0.5 d | P̂ < θ0 (n≥100); gate fires at expected rate on sample replay | disable empty-plan gate (fall back to minimal defensive plan) |
| E-09 | End-to-end selection stack + local-scorer sweep | all | E-01..E-08 | full stack on sample commits + synthetic corpus; ablate layers (L1 / +L2 / +L3 / +gate) | 1 d | monotone layering improves score without misses; final config beats full-suite baseline by ≥50% simulated seconds on replay | adopt best safe config; log every ablation to BENCHMARK_LEDGER |
| E-10 | Final-build calibration refresh | H-07/H-09 | E-09 | re-run calibration at the FINAL submission build (final batch may differ) | 0.25 d | thresholds refreshed with provenance | keep prior thresholds + margin note |

## Scheduling notes (aligned to the event clock)

- E-00/E-01/E-07 are on the critical path; E-03/E-06/E-10 are optional-value branches that can be dropped without harming the core stack.
- Experiments run inside the official build/runtime container flags only (amd64 via Docker on the M4 Pro; no local-timing claims per R-004/RES-08 — only scorer/practice feedback validates absolute numbers).
- Every PASS artifact lands in BENCHMARK_LEDGER with RULE_PROVENANCE entries (P04 pipeline); every FAIL is a documented negative result with numbers — both are deliverables.
- Submission-budget alignment (R-005): replay experiments are local; only hypothesis-level validation consumes the 1/hour submission budget; E-09's stack is the first candidate submission.

## Gate discipline

No experiment may proceed past a FAIL without either (a) a fixed harness, or (b) a documented downgrade decision in DECISIONS. The queue is a lattice, not a pipeline: E-02b/E-05/E-06 can proceed in parallel once E-02 passes.
