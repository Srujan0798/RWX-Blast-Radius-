# Primary & Backup Architecture Implementation Sequence

Incorporates P10 Red-Team Corrections (`COR-01`..`COR-05`): **build Hardened Hybrid 1 first, then gate Modified Hybrid 2 on `EXP-03`**.

1. **Step 1 (`T01`):** Run `STARTER_INSPECTION_PLAN.md` & `BASELINE_REPRODUCTION.md` (`EXP-A01`).
2. **Step 2 (`T02`):** Implement `src/blast_radius/contracts.py` (frozen DTOs, `M1–M10` interfaces, `COR-04` `sys.stdout` isolation).
3. **Step 3 (Parallel `T03`, `T05`, `T08`, `T09`):**
   - `build_meta/coverage_tracer.py` + `fixture_map` (`COR-01` enclosing-function + `collection_cov` bitsets, `doc_reader_tests`, `zlib < 2 MB`).
   - `validator.py` (`M1`), `patch_parser.py` (`M2`), `change_intel.py` (`M3`).
   - `scheduler.py` (`M8` $k^* \in [1..8]$ LPT+1-Swap, `k=0 -> []`) & `serializer.py` (`M9`).
4. **Step 4 (`T07` + `T10` + `T11`):** Flat 3-index `graph_store.py` (`COR-03`), `impact.py`, `selector.py`, hardened `fallback.py` (`M7` 4-Tier Guard), `controller.py` (`M10`).
5. **Step 5 (`EXP-02`):** Benchmark **Hardened Hybrid 1** on `make sample` (`3x` middle).
6. **Step 6 (`T04` + `EXP-03`):** Implement clean-room MIT NameRTS (`COR-02`: no `sure-attr` pruning, exempt `SharedVariable` from `N=500`). Promote **Hybrid 2** **only if** `missed_commit == 0` AND score improves `>= 3.0 s` over Hybrid 1.
7. **Step 7 (`T14–T16`):** `linux/amd64` Docker parity, `Gate 1–7` audit, and hourly submission (`<= 1/hr`) before `2026-11-22T21:30+05:30`.
