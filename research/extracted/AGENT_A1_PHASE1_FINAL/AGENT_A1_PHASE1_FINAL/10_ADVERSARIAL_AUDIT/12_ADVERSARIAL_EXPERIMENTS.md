# Adversarial Experiment Catalogue (All Status: `PLANNED`)

| Exp ID | Category | Attack Objective | Input Characteristics | Expected Vulnerability | Detection | Compliance | Attack Success Condition | Required Correction |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **ADV-EXP-A** | Static Blind Spot | Break `M3` on multiline/decorator diff | Hunk editing decorator above `def` | Hunk span misses `def` body | `pytest` | Compliant | `selected == []` | Map hunk to enclosing `eb11aec` AST span |
| **ADV-EXP-B** | Graph Failure | Break `N=500` pruning | Edit to `sqlglot` `TRANSFORMS` dict | `N=500` drops edges | `pytest` | Compliant | `MISSED_TEST_COUNT > 0` | Exempt `SharedVariable` from pruning |
| **ADV-EXP-C** | Coverage Failure | Break line coverage on new branch | Patch edits `else:` branch never hit on `eb11aec` | Line coverage bitset is `0` | `pytest` | Compliant | `MISSED_TEST_COUNT > 0` | Union enclosing function coverage |
| **ADV-EXP-D** | Dynamic Python | Break `co_names` via `getattr` | Patch edits target of `getattr(obj, k)` | Static graph misses edge | `pytest` | Compliant | `MISSED_TEST_COUNT > 0` | `M3` flags `getattr` -> Tier 3/4 |
| **ADV-EXP-E** | Multi-File/Rename | Break path lookup on cross-module rename | `rename from` + edit in another file | New path unindexed | `pytest` | Compliant | `MISSED_TEST_COUNT > 0` | Query old path + Tier 3/4 |
| **ADV-EXP-F** | Selection Safety | Break Tier 1 comment guard | Edit docstring read by `__doc__` test | Tier 1 returns `[]` | `pytest` | Compliant | `MISSED_TEST_COUNT > 0` | Run `doc_reader_tests` on Tier 1 |
| **ADV-EXP-G** | Worker Imbalance | Break `M8` `k*` on skewed durations | `[120s, 1s, 1s, 1s]` | `k=8` or `1-Swap` fails | `pytest` | Compliant | `L_max+2k` > optimal | Verify `k*` sweep `[1..8]` |
| **ADV-EXP-H** | CPU/Memory Stress | Exceed `4 GB` RAM or `3m` runtime | `500` large patches | JSON dict bloat / slow BFS | `linux/amd64` | Compliant | `RSS > 1 GB` or `time > 30s` | Compact `zlib` bitsets |
| **ADV-EXP-I** | Malformed Patch | Crash `M2` on binary/corrupt diff | `GIT binary patch` + bad `@@` | Unhandled exception | `pytest` | Compliant | Crash or invalid JSON | `parse_ok=False` -> Tier 4 |
| **ADV-EXP-J** | Output Contract | Corrupt `stdout` JSONL | `print()` inside helper | Non-JSON line on `stdout` | Schema check | Compliant | `json.loads` fails | Redirect `sys.stdout` to `stderr` |
| **ADV-EXP-K** | Reproducibility | Trigger non-deterministic order | `PYTHONHASHSEED=random` | Differing worker order | 5x diff | Compliant | `sha256` mismatch | Pin `PYTHONHASHSEED=0` + sort |
| **ADV-EXP-L** | Unseen Generalization | Break on new `sqlglot` dialect | Added dialect file + `__init__` edit | Unindexed new module | `eb11aec` test | Compliant | `MISSED_TEST_COUNT > 0` | Tier 3/4 on new `sqlglot/` file |
