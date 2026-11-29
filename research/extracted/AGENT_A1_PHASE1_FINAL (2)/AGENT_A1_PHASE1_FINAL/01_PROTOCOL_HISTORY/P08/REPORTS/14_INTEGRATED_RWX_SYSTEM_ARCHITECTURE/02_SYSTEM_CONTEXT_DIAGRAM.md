# P08 — System Context Diagram

```mermaid
flowchart TB
  subgraph DEV[Development-time intelligence — outside scorer]
    COUNCIL[Multi-model council]
    HIER[Hierarchical agents]
    RESEARCH[Research and paper ledger]
    SKILLS[Skill and tool registry]
    HARNESS[One primary coding harness]
    MEMORY[Git / decisions / project state]
    DAG[Task DAG and deterministic control]
    EVAL[Local scorer, tests, profiler and red-team]
    COUNCIL --> HIER
    RESEARCH --> HIER
    SKILLS --> HARNESS
    HIER --> HARNESS
    MEMORY <--> DAG
    HARNESS --> EVAL
    EVAL --> MEMORY
  end
  subgraph BUILD[Build-time image construction]
    PINNED[Pinned sqlglot source]
    MAPGEN[Permitted baseline map generation]
    MAPS[Coverage / import / fixture maps]
    MANIFEST[Artifact provenance + hashes]
    PINNED --> MAPGEN --> MAPS --> MANIFEST
  end
  subgraph RUNTIME[Offline RWX runtime — 2 CPU / 4 GB]
    INPUTS[/commits patches + tests.json/]
    VALID[Input + metadata validator]
    PATCH[Unified-diff parser]
    CHANGE[Change intelligence]
    MAP[Map/graph index]
    RISK[Categorical risk controller]
    SELECT[Test selector]
    SCHED[Virtual worker scheduler]
    OUT[Strict JSON serializer + validator]
    INPUTS --> VALID --> PATCH --> CHANGE
    MANIFEST --> VALID
    MAPS --> MAP
    CHANGE --> MAP
    MAP --> RISK --> SELECT --> SCHED --> OUT
  end
  DEV -. creates pinned code, tested map generator and release commit .-> BUILD
  BUILD --> RUNTIME
  OUT --> SCORE[Official scorer]
```

**Boundary:** No LLM, API, MCP server, online vector database, cloud service, harness runtime or developer memory service is required inside the final scorer container. Only deterministic source code, permitted baseline maps and official runtime inputs cross the build/product boundary.
