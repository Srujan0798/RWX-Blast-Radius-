# 15 — EXPERIMENTAL DECISION RULES

PROTOCOL: P09 | OWNER: AG-4 gate (enforcement) + orchestrator (architecture calls)
STATUS: PLANNED (rules themselves are binding once Phase 2 begins).

---

## 1. Evidence hierarchy for decisions

1. Official score computed by the certified scorer on official-envelope runs (the
   ONLY currency for architecture comparisons).
2. Miss/safety matrix evidence (E-49, E-88, E-89) — veto power over any score gain.
3. Contract battery results — veto power over everything (invalid run = voided).
4. CPU/wall/memory measurements in the official envelope (never local-only).
5. Diagnostic metrics (precision/recall/selection ratio) — information only.
6. Architectural judgment — NOT evidence; may propose, never confirm.

## 2. Success criteria (what "works" means)

- EXPERIMENT SUCCESS: acceptance threshold met on the specified corpus, with
  reproduction command recorded. One success ≠ architecture success.
- ARCHITECTURE SUCCESS (promotion-eligible): ALL of — contract batteries green;
  misses = 0 on sample replay + mutation/dynamic corpora; aggregate score strictly
  below every competitor variant under E-50 fairness; CPU ≤ 10 s target; wall within
  deadline with ≥ 20% margin; determinism drill green; generalization folds clean.
- SUBMISSION SUCCESS: Gates 1–6 green on the exact submitted commit; score beats the
  sealed backup's score on the practice board; reproducible rebuild (G7).

## 3. Failure criteria (what "does not work" means)

- Any invalid output in any battery → contract failure → P0 blocker.
- Any miss on an evaluated corpus cell → safety failure for that configuration.
- Aggregate score worse than or equal to the comparator under fairness → value
  failure (component or architecture).
- CPU > 20 s or wall margin < 20% or RSS > budget → performance failure → downgrade
  ladder.
- Nondeterminism of the plan (not stderr) across runs → determinism failure.
- Overfit audit hit → compliance failure → rebuild before any submission.

## 4. Promotion and demotion ladder (wired to D-042)

| Situation | Action |
| --- | --- |
| INTEGRAL passes G1–G6 and beats backup on practice board | INTEGRAL becomes the final submission (replace sealed backup) |
| INTEGRAL fails a gate | last green configuration ships (g7 policy); backup SENTINEL+PIVOT stays sealed as the floor |
| LANCE misses outside designated classes | LANCE → BULWARK union (safety-first) |
| Any hybrid miss | hybrid → module-granularity L2 → SENTINEL-equivalent → defensive floor → per-commit SUITE → all-commits SUITE (defensive mode) |
| Component Δscore ≤ its cost (ablation) | component removed; DECISIONS entry records it |
| Ties on aggregate score | earlier submission wins officially → ship the earlier-sealed green config (D-016 earliness) |

## 5. Architecture rejection rules (hard, P09 §1 question 10)

An architecture (or component) is REJECTED — not merely demoted — when ANY of:
1. It produces > 0 misses on evaluated corpora after its designated fallbacks ran
   (its safety story is empirically dead).
2. It requires information the official rules prohibit (patch→failure lookups,
   practice-board mining) — immediate rejection regardless of performance.
3. It cannot fit the runtime envelope (CPU/wall/memory) after downgrade attempts.
4. It is non-deterministic at the plan level and the cause cannot be removed.
5. Its measured value over the best simpler alternative is ≤ 0 under fairness across
   both corpora (sample + generated), i.e., complexity bought nothing.
6. It violates the compliance boundary in 08_/06 or P08 §14 in any audited point.
Rejections are recorded as DECISIONS entries with the rejecting experiment cited —
mirroring the P07 candidate fields (each architecture's "conditions to reject" from
13_/16 are now armed with concrete experiment IDs).

## 6. Experiment-level stop rules

1. STOP-RULE-SAFETY: any miss in a corpus cell → halt promotion work; fix or demote;
   re-run the full cell, not just the failed patch.
2. STOP-RULE-CONTRACT: any invalid output → freeze all benchmarking until E-29/E-30
   are re-green (measurements during a contract bug are untrustworthy).
3. STOP-RULE-CLOCK: an experiment exceeding 2× its timebox without a decision
   outcome is retired to the ledger with status BLOCKED and a recorded loss (clock
   discipline, R-002/R-034).
4. STOP-RULE-EVIDENCE: no ledger row, no claim — a number not in the ledger does not
   exist for decision purposes.

## 7. Decision rights

- AG-4 (gate): enforces acceptance thresholds and stop rules on every advance; can
  block merges and promotions unilaterally.
- AG-2 (DAG): sequence and timebox decisions.
- Orchestrator: architecture promotion/rejection calls, on the recorded evidence
  only, logged in DECISIONS.md.
- No agent may re-run a failed experiment "quietly": re-runs are new ledger rows
  referencing the failed row.
