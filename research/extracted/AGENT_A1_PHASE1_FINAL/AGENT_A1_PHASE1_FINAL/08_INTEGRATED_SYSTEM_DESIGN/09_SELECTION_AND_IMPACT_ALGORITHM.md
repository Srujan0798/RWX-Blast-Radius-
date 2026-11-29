# Selection & Impact Algorithm (Resolving P07 Candidates)

## 1. Resolving P07 Candidates (A–J)
- **Retained:** `B` (Import closure for Tier 3), `C` (AST symbol spans for hunk-to-symbol mapping), `D` (Clean-room [NameRTS](https://arxiv.org/html/2605.25356v1) `co_names` + `Visible[t]`), `E` (Baseline test-body coverage bitsets), `F` (Fixture/`conftest.py` mapping), `G` (Cycle-safe BFS reachability), `H` (Context-aware pruning `non-attr`/`sure-attr`/`amb-attr` + `N=500` critical-name pruning), `I` (4-Tier Risk Fallback), `J` (Score-aware $k^*$ LPT+1-Swap).
- **Simplified:** `A` (File-level selection) is demoted from primary selector to Tier 3/4 safety fallback; Graph framework is replaced by integer bitsets.
- **Removed:** `ISSTA 2024` TCP ordering (irrelevant to all-selected-tests makespan) and standalone ML PTS (unsafe under `+300.0 s` penalty).

## 2. Direct Impact vs. Transitive Impact
- **Direct Impact (`D_mask`):**
  1. Any `TEST_FILE` edited in the patch -> all tests defined in that file (or matching edited test function span if cleanly isolated).
  2. Any test whose **test-body coverage bitset** covers a modified executable line `(file_id, line)`.
- **Transitive Impact (`T_mask`):**
  1. Map modified lines to `changed_sym_ids` via `symbol_spans`.
  2. Query clean-room NameRTS `Visible[t]` + context-pruned reverse `name_graph` (`non-attr` -> exact symbol; `sure-attr` -> receiver-compatible; `amb-attr` -> conservative expansion; skip names with degree `> 500` unless `Tier >= 3`).
  3. Propagate through `fixture_map` if any `conftest.py` or `setUp` symbol is touched.

## 3. Selection & Audit Flow
1. `raw_mask = D_mask | T_mask`.
2. `M7` inspects `UncertaintyFlags` (`parse_ok`, `COMMENT_DOCSTRING`, `DYNAMIC_META`, `UNKNOWN_FILE`, `CONFTEST_FIXTURE`).
3. Escalate `raw_mask` per Tier 0–4 rules; validate every set bit against `TestCatalog`.
4. Emit deterministic sorted `test_ids` + `SelectionReason` audit log to `stderr` (when debug flag enabled).
