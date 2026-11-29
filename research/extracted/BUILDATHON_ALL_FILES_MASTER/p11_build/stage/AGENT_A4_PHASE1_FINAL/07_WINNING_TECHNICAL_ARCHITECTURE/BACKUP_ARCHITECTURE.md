# BACKUP ARCHITECTURE — "SENTINEL + PIVOT" (CONSERVATIVE, SHIPPING-FIRST)

**Status: design-approved; per the P10 final verdict the backup is SHIPPING-FIRST** — deployed
before any graph/precision code is trusted (original decision D-016), and it becomes the final
submission if any gate fails (**last-green policy**, original D-052). The P11 ADR-003 switch
triggers below keep the same policy in P11 language.

## Design

1. **Selection.** The three officially enumerated maps only (coverage, imports, fixtures) at
   FILE granularity; content-hash union + conservative expansion rungs (each rung quoting its
   cost); no name graph, no function refinement, no empty-plan gate.
2. **Scheduler.** PIVOT exactly as PRIMARY (fee-aware W sweep; exact W≤2; bounded local search
   W≥3) — the scheduler is architecture-independent and kit-verified.
3. **Safety.** Fail-safe emitter for every enumerated commit; directory-enumeration contract
   guards (COR-05/06).
4. **CPU.** Single process, stdlib + unidiff, zero subprocesses.

## Expected performance envelope (HYPOTHESIS)

- Misses: 0 by construction (union + expansion; insurance rules inherited from the wall).
- Score anchor: file-granularity oracle ≈ 256.5 s/30 → ~342 s/40 [KIT] — SENTINEL sits above
  the oracle (union over-approximates) but far below the 1,473 s select-all floor; practice
  frontier 131.5 s shows where precision must eventually come from.

## Switch/escalation policy (ADR-003, aligned with D-016/D-052)

| Event | Action |
| --- | --- |
| Phase 2 start | SENTINEL+PIVOT ships first (banks a safe, legal, competitive score) |
| PRIMARY gates (G3/E-12/E-14/CPU) all green | promote corrected INTEGRAL as the entered submission |
| Any gate red at freeze | revert to SENTINEL+PIVOT (last-green) |
| Audit doubt on non-enumerated artifacts (UQ-23) | COR-08 drop-ladder → three-enumerated-maps posture = SENTINEL |

## Honest positioning

The backup likely concedes the intra-file precision dividend (~216 s/40 [KIT]) but is safe by
construction, legally bulletproof (three enumerated maps), and always submittable. The P10
council's structural conclusion stands: a simpler competitor CAN outperform an elaborate one —
one miss or one invalid run erases every sophistication dividend.
