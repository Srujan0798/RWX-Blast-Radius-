# Failure & Recovery Architecture (`M7` & `M10`)

We strictly distinguish **Dependency Uncertainty** (normal static-analysis limits -> `M7` Tier 3/4 expansion) from **Internal Invariant Errors** (unexpected bug/corrupt state -> `M10` circuit breaker + `stderr` trace, never silent invalid JSON).

| Scenario | Detection Point | Classification | Deterministic Recovery Behavior |
| --- | --- | --- | --- |
| **Missing/corrupt `meta/*` artifact** | `M1` SHA-256 check | Internal/Env Error | Log to `stderr`; mark `degraded=True`; `M7` routes non-empty commits to Tier 4 (`all_tests`). |
| **Unparseable / binary patch** | `M2` diff parser | Dependency Uncertainty | Set `parse_ok=False`; `M7` escalates to Tier 4 (`all_tests`). |
| **Unresolved symbol / new file** | `M3` span lookup | Dependency Uncertainty | Tag `UNKNOWN`; `M7` escalates to Tier 3 (reverse-import + collection cov) or Tier 4. |
| **Unknown dynamic dependency** | `M3` (`importlib`/`__getattr__`) | Dependency Uncertainty | Flag `DYNAMIC_META`; `M7` escalates to Tier 3/4. |
| **Incomplete static analysis** | `M4` / `M5` | Dependency Uncertainty | Union available coverage bitsets + Tier 3 closure. |
| **Graph contains cycles** | `M4` / `M5` BFS | Normal Graph Property | `visited` bitmask prevents infinite loops; `O(V + E)` guaranteed. |
| **Ambiguous test mapping** | `M6` / `M7` | Dependency Uncertainty | Include superset of candidate tests (`amb-attr` conservative union). |
| **Scheduling (`M8`) failure** | `M8` / `M10` | Internal Error | Fallback to simple round-robin across `min(3, len(tests))` workers; log to `stderr`. |
| **JSON validation (`M9`) failure** | `M9` / `M10` | Internal Error | Reconstruct safe Tier-4 `all_tests` payload with `k=3`; if `tests.json` itself is unreadable, exit non-zero with `stderr` error (never emit corrupt JSON). |
