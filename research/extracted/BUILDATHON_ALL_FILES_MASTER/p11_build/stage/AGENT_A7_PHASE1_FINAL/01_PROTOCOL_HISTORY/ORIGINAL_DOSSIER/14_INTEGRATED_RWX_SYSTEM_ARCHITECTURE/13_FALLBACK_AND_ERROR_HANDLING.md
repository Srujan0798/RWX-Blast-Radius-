# 13 — FALLBACK AND ERROR-HANDLING ARCHITECTURE

P08 FILE 13 | AGENT A1 | 2026-11-21 | Protocol §12: predictable failure; internal errors distinguished
from analytic uncertainty; safe fallback behaviour; no concealed errors. Design invariant: **a valid
output always exists and is always emitted** — every failure lands on a legal plan (the starter's
full-suite split is the universal floor).

## 1. Failure matrix (protocol §12 itemised)

| # | Failure | Class | Detected by | Response | Output |
| --- | --- | --- | --- | --- | --- |
| F1 | Artifact missing/corrupt | INTERNAL | M1 integrity check | defensive_mode=True (AD-12) | full-suite plans, all commits |
| F2 | tests.json malformed/missing | INTERNAL | M1 schema check | batch fail-safe | full-suite plans |
| F3 | Patch unparseable/binary/unfamiliar | UNCERTAINTY | M2 parse_ok=False | M7 R-rule | SUITE for that commit |
| F4 | Symbol unresolvable (new/renamed, no record) | UNCERTAINTY | M4 unknown id | orphan rule | module tests + importers |
| F5 | Dependency unknown (dynamic import site) | UNCERTAINTY | A7 trigger | tiered expansion | MODULE/DIR/SUITE |
| F6 | Static analysis incomplete (no evidence at all) | UNCERTAINTY | M5 empty layers | gate / defensive floor | EMPTY (calibrated) or importers-or-SUITE |
| F7 | Cycle in import/name graph | STRUCTURAL (benign) | build-time SCC log; runtime visited-masks | closure is cycle-safe | normal |
| F8 | Test mapping ambiguous (multi-layer conflict) | UNCERTAINTY | M5 audit | union (all layers win) | superset |
| F9 | Scheduling failure (impossible: pure arithmetic) | INTERNAL (defensive) | M10 assert | fail-safe SUITE plan | SUITE |
| F10 | JSON validation failure (pre-write) | INTERNAL | M9/M10 validation | regenerate via fail-safe | SUITE plan line |
| F11 | Unexpected exception anywhere in M2..M9 | INTERNAL | M10 guard | per-commit catch + stderr trace | SUITE for that commit; batch continues |
| F12 | Startup crash before any output | INTERNAL | container | (residual risk; mitigated by simplicity: no subprocesses, stdlib-only) | invalid run — accepted residual, minimized by design |

## 2. Internal error vs analytic uncertainty (protocol §12 required distinction)

- **INTERNAL** (our bug or corrupted environment): never hidden — stderr trace + fail-safe legal plan;
  M10 counts them per batch; a nonzero count in replay = gate failure (g3). Repairs happen at dev
  time, never by runtime guessing.
- **UNCERTAINTY** (the world is genuinely unknown to static analysis): routed through M7's ordered
  rules with audit reasons; uncertainty produces CONSERVATISM (supersets), never silence. Every
  FinalPlan carries a machine-checkable `reason` (07_ M7 acceptance).

## 3. Fallback ladder (composition, in escalation order)

```
normal (INTEGRAL layers)
→ module-granularity L2 / no-L1b (measured demotions)
→ SENTINEL-equivalent (L1+L2b+L1f+R-rules)
→ defensive floor (importers-or-SUITE; gate disabled)
→ full-suite plans for affected commits (per-commit fail-safe)
→ full-suite plans for ALL commits (defensive mode: artifact integrity)
```
Each rung is a config/artifact change, not a code path rewrite; the ladder is exercised in tests
(chaos fixtures per F-class).

## 4. Error-containment rules

1. stdout purity: all diagnostics → stderr; M9 writes once, buffered.
2. No exception crosses a commit boundary; no exception escapes run_batch.
3. Every emitted line passes the 10-rule official validity checklist pre-write (M9/M10).
4. Determinism of fallbacks: SUITE plans are computed by the same deterministic M8 path.
5. Fail-safe counts are part of the run's stderr telemetry for E-16/E-19 analysis.
