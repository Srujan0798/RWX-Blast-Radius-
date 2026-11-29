# Adversarial Attack C — Graph Engineering Failures

1. **Missing Nodes/Edges:** New files/symbols added in a patch do not exist in `eb11aec` graphs (`HIGH-CONFIDENCE RISK`).
2. **Wrong Edge Direction:** Confusing `A imports B` with `A is imported by B` reverses blast radius (`THEORETICAL FAILURE` -> must unit-test directionality).
3. **Overly Broad Edges:** Merging `collection_cov` with `test_body_cov` for normal edits pulls in `~80%+` of tests (`EkstaP` `83.27%` fanout problem in [NameRTS](https://arxiv.org/html/2605.25356v1)).
4. **Incomplete Transitive Closure / Early Stopping:** Capping BFS at 1 hop misses `test -> helper -> target` (`THEORETICAL FAILURE`).
5. **Cycles & Re-export Chains:** Circular imports (`sqlglot.expressions <-> sqlglot.parser`) hang naive DFS without `visited` bitsets (`THEORETICAL FAILURE`).
6. **Simplification Recommendation:** Do **not** build a unified 6-layer merged graph object at runtime. Keep **3 flat, independent index tables** (`cov_bitsets`, `reverse_import_bitsets`, `name_bitsets`) combined only via bitwise OR (`|`) in `M5`. Simpler, faster, zero schema coupling.
