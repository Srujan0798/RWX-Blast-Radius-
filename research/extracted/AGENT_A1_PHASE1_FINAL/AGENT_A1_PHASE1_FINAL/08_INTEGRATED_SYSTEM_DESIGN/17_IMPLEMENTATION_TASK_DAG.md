# Phase 2 Implementation Task DAG

## 1. Critical Path & Parallelism
- **Critical Path:** `T01` (Sample/Schema Lock) -> `T02` (Contracts) -> `T03` (Layer A Coverage/Fixtures) -> `T07` (M4/M5 Impact) -> `T10` (M7 Guard + Integration) -> `T12` (`EXP-01..05` Ablation) -> `T14` (`linux/amd64` Docker Parity) -> `T16` (Submission).
- **Parallelizable Workstreams:** Once `T02` locks `contracts.py`, `{T03, T04}` (Layer A), `{T05, T06}` (`M1–M3`), and `{T08, T09}` (`M8–M9`) execute in parallel git worktrees.
- **High-Risk Tasks:** `T03` (build-time `eb11aec` coverage `< 10m`), `T04` (clean-room NameRTS recall), `T10` (`M7` zero-miss tuning).

## 2. Task Graph (`T01`–`T16`)

| Task ID | Module | Owner | Deps | Model Tier | Skill | Input | Output | Acceptance Criteria | Validation | Integration Dep |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **T01** | Phase 2 Bootstrap | A6 | None | Medium | `superpowers` | `blast-radius-sample.tar.gz`, `SCORING.md` | Verified schema & `make sample` | Exact `tests.json` & scoring rules locked | Run starter baseline (`1614.1 s`) | Blocks all |
| **T02** | `contracts.py` | A1 | T01 | High | `superpowers` | T01 schemas | Frozen DTOs & signatures | Zero circular imports | `mypy` / unit import test | Unlocks parallel tracks |
| **T03** | Layer A Cov/Fix | A2 | T02 | Specialist | `tdd-workflows` | `sqlglot@eb11aec` | `cov_bitsets.bin`, `fixture_map.json` | Build `< 6m`, bitsets round-trip | 100% pass on `eb11aec` | Feeds `T07` |
| **T04** | Layer A NameRTS | A3 | T02 | Specialist | `graphify` | `sqlglot@eb11aec` | `name_graph.json`, `import_graph.json`, `symbol_spans.json` | Clean-room MIT; `< 3 MB` | Unit test `Visible[t]` & pruning | Feeds `T07` |
| **T05** | `M1` & `M2` | A4 | T02 | Medium | `tdd-workflows` | Sample patches | `validator.py`, `patch_parser.py` | Handles renames/binary/malformed | `test_patch_parser.py` | Feeds `T06` |
| **T06** | `M3` | A4 | T02, T05 | Medium | `tdd-workflows` | `ChangeSet` | `change_intel.py` | Exact `EditKind` & comment check | Unit tests on synthetic diffs | Feeds `T07`, `T10` |
| **T07** | `M4` & `M5` | A3 | T03, T04, T06 | Specialist | `graphify` | Artifacts + `M3` | `graph_store.py`, `impact.py` | Cycle-safe, `< 5 ms/commit` | Parity vs brute-force BFS | Feeds `T10` |
| **T08** | `M8` Scheduler | A5 | T02 | Medium | `tdd-workflows` | Durations | `scheduler.py` | `k*` LPT+1-Swap, `k=0 -> []` | Property tests (`<=8`, partition) | Feeds `T11` |
| **T09** | `M9` Serializer | A5 | T02 | Medium | `ponytail` | Assignments | `serializer.py` | `<=2 MB` stdout, 0 `stdout` logs | Schema fuzz test | Feeds `T11` |
| **T10** | `M6` & `M7` Guard | A4/A1 | T06, T07 | High | `superpowers` | `ImpactEvidence` | `selector.py`, `fallback.py` | 4-Tier Guard enforced | Adversarial miss tests (`A7`) | Feeds `T11` |
| **T11** | `M10` & CLI | A1/A5 | T08, T09, T10 | High | `superpowers` | All modules | `controller.py`, `__main__.py` | End-to-end sample pass | `test_end_to_end_sample.py` | Feeds `T12` |
| **T12** | `EXP-01..05` | A7/A1 | T11 | High | `gstack` | `make sample` | Ablation scorecard | `0` misses; beat Hybrid 1 | Official sample scorer | Gates Primary vs Backup |
| **T13** | Hybrid 1/2 Lock | A1 | T12 | High | `superpowers` | `EXP-01..05` | Locked config | Best safe score selected | Re-run sample 3x | Feeds `T14` |
| **T14** | `linux/amd64` Docker | A6 | T13 | Medium | `superpowers` | Repo + `meta` | Built image `< 20 MB` repo | 0-net, RO disk, `/tmp<=64M` pass | `docker run` sandbox test | Feeds `T15` |
| **T15** | Adversarial Audit | A7 | T14 | High | `gstack` | Built image | Sign-off report | Zero compliance/miss defects | Synthetic unseen-edit stress | Feeds `T16` |
| **T16** | Submit & Track | A1/User | T15 | High | — | Verified repo | Leaderboard score | `<= 1 sub/hr` before `21:30 IST` | Live leaderboard check | Terminal |
