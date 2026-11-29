# P08 — Data Flow Diagram

```mermaid
flowchart LR
  PATCH[/patch bytes/] --> PARSE[Unified diff parser]
  TESTS[/tests.json/] --> TIDX[Runtime test index]
  MAPS[(Coverage / import / fixture maps)] --> IDX[Immutable baseline indexes]
  AST[(Optional approved AST/name metadata)] --> IDX
  PARSE --> FACTS[ChangeSet + ChangeFacts]
  FACTS --> LOOKUP[Positive evidence lookup]
  IDX --> LOOKUP
  TIDX --> LOOKUP
  LOOKUP --> EVIDENCE[ImpactEvidence + reason codes]
  EVIDENCE --> RISK[Categorical risk controller]
  RISK --> SELECT[Selected test-number set]
  TIDX --> SELECT
  SELECT --> SCHED[LPT virtual scheduler]
  TIDX --> SCHED
  SCHED --> WORKERS[Nonempty worker arrays]
  WORKERS --> VALID[Output validator]
  VALID --> JSON[UTF-8 JSON line]
  JSON --> SCORE[Official scorer]
```

## Data lineage rules

1. `tests.json` owns the runtime relation among test number, pytest node ID, file path and duration.
2. Baseline maps are keyed by normalized source/test/fixture paths where possible.
3. Runtime test IDs are bound from `tests.json`; map lookup never uses patch ID as a key.
4. Sample ground truth is not a runtime input and is not copied into metadata.
5. Every candidate file/test keeps internal reason provenance (`DIRECT_TEST_FILE`, `COVERAGE`, `IMPORT_CLOSURE`, `FIXTURE`, optional `AST_SYMBOL`, `NAME_GRAPH`, `FALLBACK_ALL`).
6. Reason traces are local/debug-only and must not be added to official stdout schema.
