# Build-Time vs Runtime Boundary & Data Flow
```mermaid
flowchart TB
  subgraph BuildTime["Build-Time (Pinned sqlglot@eb11aec, Network OK)"]
    S[sqlglot Source + Tests] --> Cov[coverage.py Test-Body vs Import]
    S --> Imp[AST Import + conftest Map]
    S --> NRTS[NameRTS dis.hasname + Critical Probes]
    Cov & Imp & NRTS --> Maps[(Compressed Maps <5MB)]
  end
  subgraph Runtime["Runtime Container (2 CPU, 4GB, Offline, nobody)"]
    P[/data/commits/*.patch + tests.json/] --> Diff[Diff & AST Hunk Parser]
    Maps --> Sel[Tier 1-4 Selector]
    Diff --> Sel
    Sel --> Pack[k* in 1..8 LPT + 1-Swap]
    Pack --> Out[stdout: JSONL <=2MB]
  end
```
