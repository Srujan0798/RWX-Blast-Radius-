# FALLBACK LADDER — UNCERTAINTY AND SAFETY POLICY (COMPONENT J)

The ladder operationalizes the P10 verdict's safety wall. It converts the verified 300 s miss
asymmetry into deterministic policy under the official legality rules.

## The safety wall (inside every level)

1. **Coverage layer L1** (build-time, permitted pinned-commit map).
2. **Import reverse closure L2b** — changed module's importers' tests included (hole-filler;
   complements coverage; XD-04).
3. **Fixture closure L1f** — conftest/fixture reach.
4. **Import-failure insurance** — a test file whose imports can break is selected **whole**.
5. **config→SUITE rule** — configuration changes select the suite-level tests.
6. **R-rules** — rename-as-delete+add closure (incl. module-path strings); new-file
   parent-package chain; delete closure asserted (COR-04).
7. **Fail-safe emitter** — a legal plan for EVERY commit enumerated from `/data/commits`
   (COR-05: parse-fail → safe plan; `missing_commit` voids runs).

## Levels (one-way escalation per commit; every rung quotes its price — COR-09)

| Level | Contents | Enters when | Expected cost profile [H] |
| --- | --- | --- | --- |
| Wall+L1b | wall ∪ function refinement inside selected files (checksum + name evidence; never file-removing) | high-confidence code change on familiar kinds | smallest |
| Wall+L2 | wall ∪ name-graph at MODULE granularity | any dynamic-feature ambiguity; unknown binding | moderate |
| Wall+file | wall + file-level broadening | unknown kinds; stale-map risk; new files | broad |
| Select-all | all non-skipped tests at fee-aware best W (36.817 s/commit on the full suite [KIT]) | unparseable patch; internal error; M violation; calibration doubt | verified miss-free floor |

## The empty-plan gate (AEGIS, corrected per COR-03)

- Empty plans (cost 0) are legal and valuable — **12/30 sample commits break nothing** [KIT].
- Gate default-OFF; ON only after re-deriving θ0 from the actual defensive-plan cost class
  (corrected break-even band **0.33–1.67%**, not the 6.15% derived from the full-suite
  constant); never an unconditional empty plan; comment-kind changes are NOT promised harmless
  [official]; every empty plan must pass the evidence rules, not a kind shortcut.

## Expected-value arithmetic (why the ladder pays)

- Adding a hedge test with duration t inside slack below the current makespan costs **0**
  (lever L5) while reducing miss probability → always take when risk-ranked.
- Adding a test that raises the makespan costs t; worth it when
  ΔP(miss-averted) × 300,000 ms > t. With suite-scale numbers: one miss = 8.15× a full-suite
  commit; hedging dominates for any plausible ΔP.

## Auditability

Every commit's final level, trigger list, and plan cost class go to run telemetry (stderr).
Trigger-rate table is a standing review item; an escalation-rate spike means upstream
components are failing too often (red-team review item).
