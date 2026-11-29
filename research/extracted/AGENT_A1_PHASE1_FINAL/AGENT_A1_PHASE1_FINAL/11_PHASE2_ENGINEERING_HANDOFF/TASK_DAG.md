# Final Phase 2 Task Execution DAG

**Critical Path:** `T01 -> T02 -> T03 -> T07 -> T10 -> T11 -> T12 (EXP-02) -> T14 -> T15 -> T16`  
**Parallelizable Tracks (after `T02`):** `{T03, T05, T08, T09}` run concurrently in separate worktrees; `T04` (NameRTS) runs only after `T03/T11` ship Hybrid 1 (`COR-05`).

| ID | Title | Responsibility | Inputs | Outputs | Deps | Tier | Skills | Acceptance & Validation | Risk | Priority |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **T01** | Starter & Schema Lock | `A6` | `blast-radius-sample.tar.gz`, `SCORING.md` | Locked schema + `EXP-A01` | None | Med | `superpowers` | Reproduces `1,614.1 s` (`make sample`) | High | **P0** |
| **T02** | Module Contracts | `A1` | `T01` schema | `contracts.py` (`COR-04`) | T01 | High | `superpowers` | Zero circular imports (`mypy`/test) | Med | **P0** |
| **T03** | Layer A Cov & Fixtures | `A2` | `sqlglot@eb11aec` | `cov_bitsets.bin`, `fixture_map.json` | T02 | Spec | `tdd-workflows` | Build `<6m`, `<2 MB`, `COR-01` verified | High | **P0** |
| **T05** | Input & Patch Parser | `A4` | Sample patches | `validator.py`, `patch_parser.py` | T02 | Med | `tdd-workflows` | `Stage B` `B-IN-*` & `ADV-01..03` pass | Low | **P0** |
| **T06** | Change Intelligence | `A4` | `ChangeSet` | `change_intel.py` | T05 | Med | `tdd-workflows` | `EditKind` & `DYNAMIC_META` flags pass | Med | **P0** |
| **T08** | $k^*$ LPT Scheduler | `A5` | Durations | `scheduler.py` | T02 | Med | `tdd-workflows` | `<=8` workers, `k=0->[]`, `EXP-G08` | Low | **P1** |
| **T09** | JSONL Serializer | `A5` | Assignments | `serializer.py` | T02 | Med | `ponytail` | `Stage B` `B-OUT-*` & `<=2 MB` pass | Low | **P0** |
| **T07** | Flat 3-Index Store & Impact | `A3` | Artifacts + `M3` | `graph_store.py`, `impact.py` (`COR-03`) | T03, T06 | Spec | `tdd-workflows` | Cycle-safe, `<5 ms/commit`, parity test | Med | **P0** |
| **T10** | Selector & 4-Tier Guard | `A4/A1` | `ImpactEvidence` | `selector.py`, `fallback.py` | T06, T07 | High | `superpowers` | `0` misses on `Stage C/K` | High | **P0** |
| **T11** | Controller & Hybrid 1 | `A1/A5` | `M1–M9` | `controller.py`, `__main__.py` | T08, T09, T10 | High | `superpowers` | End-to-end `make sample` (`EXP-02`) | Med | **P0** |
| **T04** | Clean-Room NameRTS | `A3` | `sqlglot@eb11aec` | `namerts_builder.py` (`COR-02`) | T11 | Spec | `tdd-workflows` | MIT clean-room; no `SharedVar` prune | High | **P1** |
| **T12** | Ablation & Promotion | `A7/A1` | Hybrid 1 vs 2 | `EXP-02..05` ledger | T11, (T04) | High | `gstack` | `0` misses; `>=3.0 s` gain for Hybrid 2 | Med | **P1** |
| **T14** | `linux/amd64` Docker | `A6` | Locked repo | Built image (`<=20 MB` repo) | T12 | Med | `superpowers` | Gate 1 & `5x` determinism (`EXP-J01`) | Med | **P0** |
| **T15** | Adversarial Sign-Off | `A7` | Built image | Audit pass | T14 | High | `gstack` | Gates 1–7 pass (`0` misses) | High | **P0** |
| **T16** | Final Submission | `A1/User` | Verified repo | Live leaderboard | T15 | High | — | `<=1 sub/hr` before `21:30 IST` | Low | **P0** |
