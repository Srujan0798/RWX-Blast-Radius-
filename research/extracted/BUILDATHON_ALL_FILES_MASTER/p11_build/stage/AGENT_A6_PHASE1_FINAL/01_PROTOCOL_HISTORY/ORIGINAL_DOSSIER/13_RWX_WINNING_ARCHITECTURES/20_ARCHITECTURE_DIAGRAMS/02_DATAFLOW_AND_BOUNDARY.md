# 20.2 — DATA FLOW, DECISION FLOW, GRAPH REPRESENTATION, BOUNDARY, INTEGRATED CANDIDATE

P07 FILE 20.2 | AGENT A1 | 2026-11-21

## Master data-flow (integrated candidate INTEGRAL — protocol item 2 & 8)

```mermaid
flowchart LR
    subgraph BUILD[Build time - free compute, sanctioned]
      PIN[sqlglot at pinned commit] --> LBL[one labeled suite run]
      LBL --> A1[A1 coverage reverse map]
      LBL --> A2[A2 function-range table]
      LBL --> A5[A5 name graph + AN t + Visible]
      PIN --> AST[AST + bytecode pass]
      AST --> A3[A3 import graph]
      AST --> A5
      AST --> A6[A6 checksums + top symbols]
      AST --> A7[A7 trigger registry]
      PIN --> A4[A4 fixture map]
      CAL[synthetic calibration corpus] --> A8[A8 gate threshold + provenance]
    end
    subgraph RUNTIME[Runtime - charged compute, <= 10 CPU s target]
      IN[(/data: patches + tests.json)] --> PIPE[per-commit pipeline: parse -> classify -> checksum -> L1 -> L1b -> L2 -> L2b -> L1f -> L3 -> R -> UNION -> AEGIS gate -> PIVOT -> EMIT]
      OUT[stdout: one JSON line per commit]
    end
    A1 --> PIPE
    A2 --> PIPE
    A3 --> PIPE
    A4 --> PIPE
    A5 --> PIPE
    A6 --> PIPE
    A7 --> PIPE
    A8 --> PIPE
    PIPE --> OUT
```

## Test-selection decision flow (protocol item 3)

```mermaid
flowchart TD
    ST[changed source file f] --> D1{parses + no structural delta?}
    D1 -->|no| WF[whole-file: all tests of every importing test file]
    D1 -->|yes| D2{content hash changed?}
    D2 -->|no (comment-only, no bytecode change)| D2B{file hash changed?}
    D2B -->|yes| L1F[L1: tests that covered f - file granularity]
    D2B -->|no| NOEV[no evidence from file layer]
    D2 -->|yes| D3{changed elements exist?}
    D3 -->|yes| L2R[L2 reachability + L1b function refinement]
    D3 -->|no| L1F
    L2R --> D4{test evidence found for every changed element?}
    D4 -->|no| L2B[orphan rule: module tests + importers]
    D4 -->|yes| U[union]
    L2B --> U
    L1F --> U
    NOEV --> D5{ALL layers empty across patch?}
    D5 -->|yes + gate passes| EMPTY[empty plan]
    D5 -->|yes + gate fails or disabled| FLOOR[defensive floor]
    D5 -->|no| U
    U --> TRIG{trigger registry hit?}
    TRIG -->|yes| EXP[expand: module / directory / suite]
    TRIG -->|no| FIN[final S -> PIVOT]
    EXP --> FIN
```

## Dependency-graph representation (name-graph, protocol item 4)

```mermaid
flowchart LR
    subgraph Elements[code elements]
      M[module sqlglot.optimizer]
      F[function optimize]
      C[class Optimizer]
      V[module var SCHEMA]
    end
    subgraph Names[name nodes]
      N1[name: optimize]
      N2[name: Optimizer]
      N3[name: SCHEMA]
    end
    M -- defines --> N1
    F -- references --> N2
    C -- defines --> N2
    M -- defines --> N3
    V -- defines --> N3
    T[test_optimizer.py tests] -- uses within Visible --> N1
    T2[test_dialect tests] -- string-literal edge --> N2
    CHG[changed element] --> RC[reverse reachability] --> N1 --> T
```

Edges: `defines` (element → name), `references`/`uses` (element → name; test → name within Visible),
`string-literal` (element holds string == known symbol name — P07 addition). Selection = reverse
reachability from changed elements through names to tests.

## Build-time vs runtime boundary (protocol item 6)

```mermaid
flowchart LR
    subgraph B[BUILD: network OK, 4 cores, 8 GB, 10 min, FREE]
      B1[clone pin] --> B2[install per requirements.lock]
      B2 --> B3[labeled suite run: coverage + AN t]
      B3 --> B4[AST/bytecode passes -> artifacts A1..A8]
      B4 --> B5[calibration on synthetic corpus]
      B5 --> B6[commit artifacts as plain files <= 20 MB repo]
    end
    subgraph R[RUNTIME: no network, 2 cores, 4 GB, read-only, nobody, <= 256 proc]
      R1[load artifacts once] --> R2[per commit: patch analysis + lookups + BFS + PIVOT]
      R2 --> R3[buffered stdout lines]
    end
    B6 -->|plain files| R1
```

Boundary rule: **everything ambiguous is resolved on the left (free); the right side is lookup-only
arithmetic whose CPU is score.** Nothing crosses the boundary at runtime except patch bytes and
tests.json.
