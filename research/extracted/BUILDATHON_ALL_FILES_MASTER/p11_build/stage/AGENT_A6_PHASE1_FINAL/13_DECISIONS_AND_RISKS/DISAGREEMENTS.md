# DISAGREEMENTS REGISTER (P11 LAYER)

The authoritative council register (Stage A → Stage B, **XD-01..XD-12**: 7 resolved, 4
unresolved with paths, 1 hardened; no majority voting) is preserved at
`01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/16_RWX_ADVERSARIAL_AND_RED_TEAM/14_COUNCIL_DISAGREEMENT_REGISTER.md`.
This P11 layer carries the items that affect Phase 2 execution directly; DA-* ids are P11-layer
labels mapping into the original XD-* rows.

| ID | Disagreement | Position 1 | Position 2 | Resolution at P11 |
| --- | --- | --- | --- | --- |
| DA-1 (XD-02) | Scheduler exactness | "LPT solves assignment exactly" (P07 claim) | Counterexample + kit-data gaps ≤ 2,000 ms/commit | **RESOLVED — claim corrected** (COR-02: exact W≤2 bitset; bounded search W≥3) |
| DA-2 (XD-03) | Empty-plan gate calibration | θ0 = 6.15% (P07 lineage) | θ0 must derive from actual defensive-plan cost | **RESOLVED — derivation corrected** (band 0.33–1.67%; gate OFF by default; COR-03) |
| DA-3 (XD-04) | Import layer redundancy | redundant with coverage | complements that fail in different directions; insurance substrate | **RESOLVED — keep both; measure marginals (E-58/E-130); no removal before measurement** |
| DA-4 (XD-05) | Non-enumerated artifacts (A5/A6/A7) legality | safe under broad reading | biggest residual DQ unknown (UQ-23) | **UNRESOLVED (deliberately)** — COR-08 drop-ladder pre-committed; ship-with-audit unless doubt at final build |
| DA-5 (XD-06) | Single process absolutism | CPU math says single process | 2 CPUs could parallelize parsing wall | **RESOLVED — single process** (parallelism saves wall only; revisit only if E-79 shows wall breach) |
| DA-6 (XD-01) | Name-graph complexity (L2) | only path to the ~216 s/40 intra-file gap | precision theater until yield measured; sqlglot string-registry adversarial | **UNRESOLVED (measured decision)** — module tier ON; function tier OFF until E-12 ≥15% AND E-14 zero misses |
| DA-7 (DA-prize) | Prize amount | directive: $20,000 winner-take-all | track page: $5,000 (team count 164→225 over time) | **CONTRADICTION RETAINED** (S001 vs S070); no engineering impact |
| DA-8 | Wall-clock/network/time-limit notes vs live text | treat Phase 1 notes as hard | not in early live extraction | **RESOLVED** — kit confirms 3 min/4.5 min, 2 CPU/4 GB, no run network (constraints C8–C11) |
| DA-9 | Governance for architecture changes | council vote efficient | no simple-majority voting (P10 rule) | **RESOLVED** — P10 governance stands; orchestrator adjudicates in reserve (COR-10) |
| DA-10 | ML role | some learned component will help | 30 commits cannot support learning | **RESOLVED** — ADR-006 rejected ML-first; P3 experiment only |

Governance quote (original register): "an argument supported by an official rule or
reproducible arithmetic outranks consensus." Unresolved items carry monitoring tasks (XD-01 →
E-12/E-14; XD-05 → COR-08 ladder; XD-prize → no action).
