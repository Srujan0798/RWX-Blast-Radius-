# Validation Stage K — Adversarial Failure Injection Catalogue

Status: **`PLANNED`**. Every case below has a dedicated automated test; none is assumed handled until its test passes.

| ID | Adversarial Case | Failure Mechanism | Expected System Behavior & Fallback | Acceptance Test | Compliance |
| --- | --- | --- | --- | --- | --- |
| **ADV-01** | Malformed diff | Bad `@@` / truncated patch | `M2` sets `parse_ok=False`; `M7` Tier 4 (`all_tests`) | `test_adv_malformed_diff` | Valid JSONL |
| **ADV-02** | Empty commit | `0`-byte patch | `M7` Tier 0 -> `workers: []` | `test_adv_empty_commit` | `0` workers |
| **ADV-03** | File renamed across modules | Path not in `eb11aec` | `M2` captures old+new; `M7` Tier 3/4 | `test_adv_cross_rename` | Zero miss |
| **ADV-04** | Deleted function | Symbol removed in diff | `M5` queries dependents of old span | `test_adv_deleted_func` | Zero miss |
| **ADV-05** | Shared variable modified | Module-level constant edit | `NameRTS` `SharedVariable` + Tier 3 fallback | `test_adv_shared_var` | Zero miss |
| **ADV-06** | Import changed | Top-level import added/removed | `M3` `IMPORT_CHANGE` -> reverse-import closure | `test_adv_import_change` | Zero miss |
| **ADV-07** | Cyclic imports | `A <-> B` import loop | `visited` bitset terminates BFS in `O(V+E)` | `test_adv_cyclic_imports` | No hang |
| **ADV-08** | Unknown symbol | New function/class not in `meta` | `M3` `UNKNOWN` -> `M7` Tier 3/4 | `test_adv_unknown_symbol` | Zero miss |
| **ADV-09** | Missing coverage entry | Unexecuted/new line | `M5` falls back to NameRTS + Tier 3 closure | `test_adv_missing_cov` | Zero miss |
| **ADV-10** | Dynamically resolved attribute | `getattr(obj, name)` edit | `M3` `DYNAMIC_META` -> `M7` Tier 3/4 | `test_adv_dynamic_attr` | Zero miss |
| **ADV-11** | Unexpected test duration | `None`, `0`, or `-1.0` | `M8` substitutes median duration + `stderr` warn | `test_adv_bad_duration` | Valid partition |
| **ADV-12** | Extremely long-running test | Single test `> 100 s` | `M8` LPT places it first; `k*` avoids excess workers | `test_adv_long_test` | Optimal `L_max+2k` |
| **ADV-13** | All tests selected | Tier 4 fallback | `M8` schedules all tests across `k* <= 8` | `test_adv_all_tests` | `<=8` workers |
| **ADV-14** | No tests selected | Tier 0 / provable comment | `M9` emits `workers: []` | `test_adv_no_tests` | No empty sublists |
| **ADV-15** | Scheduling imbalance | Skewed durations | `M8` LPT + 1-Swap balances load | `test_adv_skewed_lpt` | `L_max` minimized |
| **ADV-16** | Eight-worker boundary | `|T| = 8`, `9`, `1000` | `len(workers) <= 8` strictly enforced | `test_adv_eight_workers` | `<=8` invariant |
| **ADV-17** | Output serialization failure | Injected bad ID in `M9` | `M10` catches, logs `stderr`, emits Tier-4 fallback | `test_adv_serial_fail` | Zero corrupt JSON |
| **ADV-18** | Missing precomputed artifact | Deleted `name_graph.json` | `M1` sets `degraded=True`; `M7` Tier 4 | `test_adv_missing_meta` | Graceful fallback |
| **ADV-19** | Memory pressure | `4 GB` cgroup limit | Bitsets stay `< 250 MB` RSS | `test_adv_mem_limit` | Exit `0`, no OOM |
| **ADV-20** | Runtime timeout | Tight batch deadline | Single-process `< 5 s` batch vs `3m`/`4.5m` cap | `test_adv_timeout_budget` | Well under limit |
