# Final Red-Team Verdict

## A. Surviving Architecture
**Hardened Hybrid 1 (Immediate Shippable Core) -> Modified Hybrid 2 (Gated Upgrade):**
- **Layer A:** Pure-Python `sqlglot@eb11aec` enclosing-function test-body + collection coverage bitsets (`zlib` `< 2 MB`), reverse-import closure (`Visible[t]`), `fixture_map`, `doc_reader_tests`, and (gated by `EXP-03`) clean-room MIT NameRTS without `sure-attr` or `SharedVariable` pruning.
- **Layer B:** Flat 3-index `GraphStore`, `M3` dynamic-hazard detector (`getattr`/`importlib`/`conftest`), hardened `M7` 4-Tier Guard, $k^* \in [1..8]$ Graham LPT scheduler (`k=0 -> []`), `M9` stdout-isolated JSONL serializer, `M10` per-commit circuit breaker.

## B. Required Corrections
`COR-01` through `COR-05` in `15_ARCHITECTURE_CORRECTIONS.md` are **mandatory** before Phase 2 merge to `main`.

## C. Prohibited or Rejected Design Elements
- `SPECIFICATION VIOLATION`: Patch-to-failure lookup tables; copying Apache-2.0 `ZJU-CTAG/NameRTS` code; bundling dev harness in `<20 MB` repo.
- `REJECTED (Excessive Risk)`: `sure-attr` NameRTS pruning; `N=500` pruning on `SharedVariable`s; standalone AST (`5/10` safety); TCP ordering (`ISSTA 2024`); ML PTS (`Meta 2019`).
- `REJECTED (Complexity/Cost)`: 6-graph coupled framework; NetworkX/SQLite; runtime multiprocessing across commits; `graphify`/`hermes` sprint overhead.
