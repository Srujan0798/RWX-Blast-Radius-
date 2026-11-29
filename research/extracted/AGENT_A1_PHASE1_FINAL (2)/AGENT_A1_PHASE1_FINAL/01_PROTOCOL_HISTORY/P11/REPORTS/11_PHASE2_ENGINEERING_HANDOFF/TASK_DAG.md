# Phase 2 implementation task DAG

Full machine-readable task records are in `TASK_DAG.csv`. P0 is essential; P1 offers competitive advantage; P2 optimizes; P3 is optional. IDs are stable references for handoffs and experiment records.

```mermaid
graph TD
  T001[T001: Starter inventory] --> T002[T002: Contract freeze]
  T002 --> T003[T003: Baseline reproduction]
  T003 --> T004[T004: Input/output validator]
  T003 --> T005[T005: Allowed metadata loader]
  T004 --> T006[T006: Patch parser]
  T005 --> T007[T007: Separate evidence indexes]
  T006 --> T008[T008: Conservative impact policy]
  T007 --> T008
  T008 --> T009[T009: Uncertainty fallback]
  T004 --> T010[T010: Serializer/validator]
  T009 --> T011[T011: Candidate correctness on samples]
  T010 --> T011
  T011 --> T012[T012: Scheduler k sweep]
  T012 --> T013[T013: Official total-score profiling]
  T013 --> T014[T014: Generalization/adversarial suite]
  T014 --> T015[T015: Compliance/license gate]
  T015 --> T016[T016: Optional feature ablation]
  T016 --> T017[T017: Final optimization]
  T017 --> T018[T018: Clean-room release]
```

**Critical path:** T001 → T002 → T003 → T004/T005/T006 → T007/T008/T009 → T010/T011 → T012/T013 → T014/T015 → T017/T018. T016 is gated and must not block a competitive A+E+F candidate unless an ablation demonstrates value.

**Parallelizable after contracts:** synthetic patch-fixture design, import/fixture index tests, independent scheduler implementations, SBOM/license inventory, and resource profiling. Avoid parallel editing of shared entrypoint and schema.
