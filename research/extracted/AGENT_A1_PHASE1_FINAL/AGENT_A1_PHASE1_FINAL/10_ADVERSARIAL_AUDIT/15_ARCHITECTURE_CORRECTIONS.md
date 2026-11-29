# Required Architecture Corrections Before Phase 2 Coding

1. **COR-01 (Enclosing-Function Coverage):** Map modified/added hunk lines to their **enclosing function/method span** in `symbol_spans.json` and union coverage bitsets across the full function (closes unexecuted-branch & added-line misses).
2. **COR-02 (Disable Unsafe NameRTS Pruning):** Remove `sure-attr` pruning and exempt `SharedVariable` / module registries from `N=500` critical-name pruning.
3. **COR-03 (Flatten Graph Store):** Replace 6-graph abstraction with 3 flat indexes (`cov_bitsets`, `reverse_import_bitsets`, `name_bitsets`) + `fixture_map`.
4. **COR-04 (`sys.stdout` Isolation):** Redirect `sys.stdout` to `sys.stderr` during `M1`–`M8`; only `M9` writes to the original `stdout` file descriptor.
5. **COR-05 (Build-First Sequencing):** Implement & pass `make sample` with **Hybrid 1** (`T01->T03->T05->T11`) before spending any time on `T04` (NameRTS).
