# 4-Tier Selection & Fallback Decision Flow
```mermaid
flowchart TD
  D[Parsed Diff Hunks] --> Q1{Modifies __init__, conftest, registry, or syntax?}
  Q1 -- Yes --> T3[Tier 3/4: Conservative Package/Module Expansion]
  Q1 -- No --> Q2{Comment-only in source-inspected file?}
  Q2 -- Yes --> T3
  Q2 -- No --> T12[Tier 1+2: Test-Body Coverage U NameRTS Reachability]
  T12 --> Dedup[Deduplicate Test IDs]
  T3 --> Dedup
  Dedup --> Empty{Empty set?}
  Empty -- Yes --> Zero["Emit workers: [] (cost 0)"]
  Empty -- No --> LPT["Run LPT + 1-Swap for k=1..8; pick argmin(makespan + 2k)"]
```
