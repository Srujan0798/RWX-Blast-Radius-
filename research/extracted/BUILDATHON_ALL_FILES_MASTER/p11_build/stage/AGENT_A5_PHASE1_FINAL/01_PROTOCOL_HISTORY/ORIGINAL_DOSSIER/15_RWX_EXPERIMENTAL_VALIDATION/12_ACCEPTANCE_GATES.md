# 12 — FINAL ACCEPTANCE GATES (VALIDATION STAGE L)

PROTOCOL: P09 | STAGE: L — Formal gates for Phase 2 | OWNER: AG-4 (gate on every advance)
STATUS: PLANNED. Seven gates, each with explicit, measurable acceptance criteria, the
experiment evidence that feeds it, the P08 task-DAG tasks it binds, and the behavior
on failure (never waived — R-034: gate failures fall back to the last green
configuration).

---

## GATE 1 — Environment

| Criterion | Measurement | Evidence | Bound tasks |
| --- | --- | --- | --- |
| Container builds successfully | `make build` succeeds on x86 CI with digest-pinned base | E-25, E-99 | T-20 |
| Runtime user/permissions correct | runs as 65534:65534 (nobody), HOME=/tmp; artifacts readable by nobody (mode audit) | E-25, E-31/R-08 | T-20 |
| No prohibited network dependency at run | --network none run succeeds; strace-level no-connect check | E-25 | T-20 |
| Repository limits satisfied | repo ≤ 20 MB; no submodules/LFS; MIT license + attribution present | E-82 | T-24 |

FAIL → environment fix before ANY other work (P0).

## GATE 2 — Contract

| Criterion | Measurement | Evidence | Bound tasks |
| --- | --- | --- | --- |
| Exact input contract honored | I-01..I-09 battery green | E-27 | T-21 |
| Exact output contract honored | O-01..O-11 battery green | E-29 | T-21 |
| Correct serialization under stress | byte-identity + UTF-8 purity | E-34, E-94, ADV-17 | T-21 |
| No invalid worker assignments | validator green incl. ≤ 8 non-empty, dedup | E-29, ADV-16 | T-21 |

FAIL → no submission of any kind; contract bugs are run-killers.

## GATE 3 — Correctness

| Criterion | Measurement | Evidence | Bound tasks |
| --- | --- | --- | --- |
| Official fixtures pass where supplied | kit `make sample`: 0 misses, simulated = 1,210.47 s band, format ok | E-22, E-23 | T-08, T-13 |
| Sample evaluation behaves as expected | replay tables complete for 30/30 commits | E-35..E-38 | T-13..T-18 |
| No unsupported assumptions hidden | assumption register: every UNTESTED ASSUMPTION either tested or non-load-bearing | E-21..E-26 closure + 21_ register | T-13 |

FAIL → fix interpretation before architecture comparisons (measurement trust).

## GATE 4 — Safety

| Criterion | Measurement | Evidence | Bound tasks |
| --- | --- | --- | --- |
| No known missed failing tests in evaluated cases | miss matrix (architecture × corpus) all zeros for the submitted configuration | E-39, E-49, E-88, E-89 | T-14..T-18 |
| Uncertainty handled conservatively | chaos injections produce widening + audit reasons, 0 silent drops | E-48, E-90, ADV-08 | T-15 |
| Fallback logic validated | degradation ladder produces legal plans | E-31, E-90, ADV-18 | T-15 |

FAIL → demote per D-042 ladder (LANCE→BULWARK→SENTINEL-equivalent→SUITE floor); the
safe-but-slower configuration ships instead. NEVER waived for score.

## GATE 5 — Performance

| Criterion | Measurement | Evidence | Bound tasks |
| --- | --- | --- | --- |
| CPU cost measured and within budget | container CPU ≤ 10 s target / 20 s hard cap per batch (median of 3) | E-80 | T-18 |
| Memory within limit | peak RSS ≤ 200 MB budget, 4 GB cap never approached | E-81 | T-18 |
| Runtime within official deadline | wall ≤ 3.6 min (practice) / ≤ 4.5 min final test with ≥ 20% margin | E-83, E-92 | T-18 |
| Simulated score improves over baseline | aggregate < 1,614.1-band baseline on replay under E-50 fairness | E-51, E-57a | T-16..T-18 |

FAIL → THRIFT downgrade ladder (artifact reduction); if still failing → backup stack.

## GATE 6 — Generalization

| Criterion | Measurement | Evidence | Bound tasks |
| --- | --- | --- | --- |
| Structural holdout scenarios pass | leave-one-category-out: 0 misses per fold | E-86, E-87 | T-14..T-17 |
| No dependence on prohibited lookup tables | overfit audit 3/3 clean | E-91 | all |
| Multiple change types handled | C1–C12 corpus: no category forces SUITE on > 20% of commits | E-88, E-89 | T-14..T-17 |

FAIL → structural defense added for the failing category; thresholds never tuned on
the failing fold.

## GATE 7 — Final submission

| Criterion | Measurement | Evidence | Bound tasks |
| --- | --- | --- | --- |
| Final repository passes official conformance checks | `make check` + full battery on the submitted commit | E-29, E-32 | T-24 |
| MIT license and required attribution correct | repo audit | E-82, E-97 | T-24 |
| Public repository available | push verified; Dockerfile at top level | E-99 | T-24 |
| Final submission uses the selected implementation | submitted commit hash = gated configuration's hash (not a newer ungated revision) | E-94 evidence for that hash | T-24 |
| Reproducible build after cutoff | fresh rebuild from pinned sources reproduces behavior (official final-rebuild rule) | E-99 | T-24 |

FAIL → submit last green configuration (g7) or backup stack; equal-score ties rank by
earlier submission (D-016 earliness policy) — so the sealed backup is submitted EARLY,
and INTEGRAL replaces it only after passing G1–G6.

## Gate wiring summary

G1(T-20) → G2(T-21) → G3(T-13..T-18 evidence) → G4(safety corpus) → G5(performance)
→ G6(generalization) → G7(T-24). Gates are sequential dependencies on the critical
path; a red gate freezes promotion and triggers the documented fallback — never a
waiver, never a silent retry.
