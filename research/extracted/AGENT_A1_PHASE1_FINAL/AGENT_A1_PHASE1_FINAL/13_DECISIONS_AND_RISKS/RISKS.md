# Risk Register

| ID | Risk | Track / Scope | Severity | Mitigation |
| --- | --- | --- | --- | --- |
| RSK-001 | Provisional Agent ID (`AGENT_01`) may differ from Central Orchestrator's intended slot | P01 Governance | Low | Modularize `00_AGENT_PROFILE/` so ID and specialization swap cleanly without re-running P01. |
| RSK-002 | ARM64 (M4 Pro) vs `linux/amd64` performance & memory divergence | All Tracks | High | Enforce `--platform linux/amd64` Docker builds and treat official scorer as authoritative. |
| RSK-003 | Premature track lock-in bias | P01–P10 Council | High | Require independent hypotheses and PoW gates across all 3 candidates before P11. |
| RSK-004 | Inaccessible `rules.md` / `protocol.md` / `SCORING.md` in cloud sandbox | P02 Completeness | High | Download archives locally on M4 Pro before P07/P09 implementation. |
| RSK-005 | MIT License + current student email verification required | All Tracks | Medium | Confirm team student eligibility and add `LICENSE` (MIT) to repo root. |
| RSK-006 | Comment-only or dynamic-dispatch patches in unseen final commits | Blast Radius | High | Avoid aggressive pruning on docstring/comment/metaclass/init edits until Phase 2 audit. |
| RSK-007 | Leading score dropped to 136.1 s (91.57% below baseline) by 15:02 IST | Competitive | High | Focus on fine-grained symbol graph + dynamic k* LPT packing + zero-miss unseen-edit safety. |
| RSK-008 | Harness/skill setup overhead eating into ~30h remaining sprint | P04 | Medium | Cap tooling setup to <=1h; prioritize make sample proof-of-work. |
| RSK-009 | NameRTS skips comments in bytecode checksums, risking misses on comment-reading tests | Blast Radius | High | Add explicit source/docstring-reader test detector in Phase 2. |
| RSK-010 | Over-orchestration or multi-agent sync overhead slowing Phase 2 coding | P06 | Medium | Enforce P0-first bootstrap and <=3 retries before A1 escalation. |
| RSK-011 | Over-complex NameRTS + 4-map integration could burn sprint hours if simpler Coverage+AST+LPT already hits <155s | P07 | High | Gate complexity behind EXP-02 -> EXP-03 ablation in Phase 2. |
| RSK-012 | `tests.json` schema or `SCORING.md` `cpu_s` weighting differs from assumptions | P08 Runtime | High | Isolate `M1` & `M8` behind `contracts.py`; resolve in `T01` before `T02–T11`. |
| RSK-013 | Layer A per-test coverage exceeds `10m` Docker build limit | P08 Build-Time | Medium | Benchmark in `T03`; use `sys.monitoring` (Py 3.12+) or precomputed committed `<5 MB` artifacts (`DEC-008`). |
| RSK-014 | File renames or new unindexed symbols in unseen commits miss NameRTS edges | P08 Selection | High | `M3` flags renames/new files as elevated uncertainty for `M7` Tier 3/4 expansion. |
| RSK-015 | Overfitting `M7` heuristics to `~30` sample commits | P09 Generalization | High | Enforce LOCO + offline `eb11aec` synthetic mutation holdout (`Stage I`) with zero patch lookup tables. |
| RSK-016 | P2/P3 optimizations delaying P0 baseline & contract validation | P09 Schedule | Medium | Strict `P0 -> P1 -> P2 -> P3` execution queue in `13_EXPERIMENT_PRIORITY_QUEUE.md`. |
| RSK-017 | Unexecuted-branch & added-line miss under line-only coverage | P10 Coverage | High | Mitigated by COR-01 (enclosing-function coverage union) + Tier 3 fallback. |
| RSK-018 | `SharedVariable` (`TRANSFORMS`) pruned by NameRTS `N=500` filter | P10 NameRTS | High | Mitigated by COR-02 (exempt `SharedVariable` & module dicts from pruning). |
