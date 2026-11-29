# 20.1 — INDIVIDUAL ARCHITECTURE PIPELINES (A–F)

P07 FILE 20.1 | AGENT A1 | 2026-11-21

## Architecture A — SENTINEL (conservative baseline selector)

```mermaid
flowchart TD
    P[patch file] --> PP[patch parse]
    PP --> CF[changed files + classes]
    CF -->|test file| SELF[select whole test file]
    CF -->|source file covered at build| L1[coverage reverse map lookup]
    CF -->|source module| L2B[import reverse closure -> importing test files]
    CF -->|fixture / conftest| L1F[fixture map lookup]
    CF -->|config: setup/pyproject/requirements| FS[FULL SUITE]
    CF -->|docs/assets, no importers| EMPTY[analysis-derived empty]
    CF -->|unparseable| FS
    SELF --> U[UNION + dedupe]
    L1 --> U
    L2B --> U
    L1F --> U
    U --> PIV[PIVOT scheduler]
    EMPTY --> PIV
    PIV --> OUT[JSON line: commit + workers]
    FS --> PIV
```

## Architecture B — SCRYER (AST symbol-impact)

```mermaid
flowchart TD
    P[patch] --> CF[changed files + hunks]
    CF --> RP[re-parse changed files only]
    RP --> CS[changed symbols: defs intersecting hunks + added/removed defs]
    CS --> RA[symbol reverse index lookup]
    RA --> HIT[tests referencing touched symbols]
    CS -->|no evidence for a symbol| ORPH[orphan rule: module tests + importers]
    CS -->|uncertain construct| EXP[file-level expansion]
    CF -->|top-level structural delta| WFI[whole importing test files]
    HIT --> U[UNION]
    ORPH --> U
    EXP --> U
    WFI --> U
    U --> PIV[PIVOT]
    PIV --> OUT[emit]
```

## Architecture C — NAMER (name-graph reachability)

```mermaid
flowchart TD
    P[patch] --> CF[changed files]
    CF --> CS[checksum diff vs build tables + AST recompile compare]
    CS --> CE[changed element set incl. deletions/renames]
    CE --> RC[reverse Def/Use BFS - name reachability, Visible-scoped]
    RC --> RN[reachable name set]
    AN[per-test used-name sets AN t, build-time labeled run] --> MM[AN t intersect reachable names]
    RN --> MM
    CF -->|string constants matching known symbols| SLE[string-literal registry edges]
    SLE --> RC
    MM --> U[candidate tests]
    U --> AG[AEGIS tiering]
    AG --> PIV[PIVOT]
    PIV --> OUT[emit]
```

## Architecture D1 — BULWARK (safety-first union hybrid)

```mermaid
flowchart LR
    subgraph Evidence layers
      L1[L1 coverage-hash union]
      L1B[L1b function refinement inside selected files]
      L2[L2 name-graph reachability]
      L2B[L2b import backstop - whole-file on structural]
      L1F[L1f fixture closure]
      L3[L3 trigger registry -> tiered expansion]
      R[R-rules: config->suite; docs->analysis; unparseable->suite]
    end
    L1 --> U((UNION))
    L1B --> U
    L2 --> U
    L2B --> U
    L1F --> U
    L3 --> U
    R --> U
    U --> AG[AEGIS empty-plan gate]
    AG --> PIV[PIVOT]
    PIV --> OUT[emit]
```

## Architecture D2 — LANCE (selective gated hybrid)

```mermaid
flowchart TD
    L1[L1 coverage hit] --> SIG{evidence gating}
    L2[L2 reachability] --> SIG
    L2B[L2b import hit] --> SIG
    L1F[L1f fixture hit] --> SIG
    SIG -->|direct coverage of changed function| IN[include]
    SIG -->|>= 2 signals from DIFFERENT families| IN
    SIG -->|changed element with zero evidence| ORPH[orphan rule: module + importers whole-file]
    SIG -->|no evidence at all| DEF[defensive floor via L1]
    IN --> U[candidate set]
    ORPH --> U
    DEF --> U
    U --> AG[AEGIS gate]
    AG --> PIV[PIVOT]
    PIV --> OUT[emit]
    note[Admissible ONLY behind E-14 + E-17 perfect runs] -.-> SIG
```

## Architecture E — AEGIS (tier policy)

```mermaid
flowchart TD
    E1[T1: coverage of changed function / changed test file / direct import] --> INC[include]
    E2[T2: graph reachability in Visible scope / module coverage / fixture closure] --> INC
    E3[T3: name collisions / string-literal edges / trigger hits] --> INC
    E4[T4: no evidence] --> EXC[exclude]
    INC --> S[candidate set]
    S -->|S empty| GATE{calibrated gate: P-hat miss < theta0 = 6.15%?}
    GATE -->|yes| EMPTY[empty plan - cost 0]
    GATE -->|no| FLOOR[defensive floor: importers, else full suite]
    S -->|structural risk rule| RISK[importers whole-file or full suite]
    EMPTY --> PIV[PIVOT]
    FLOOR --> PIV
    RISK --> PIV
    PIV --> OUT[emit]
```

## Architecture F — PIVOT (scheduler; selection-agnostic)

```mermaid
flowchart TD
    S[selected set S + exact ms durations] --> O0{S empty?}
    O0 -->|yes| EMPT[workers = [] - cost 0]
    O0 -->|no| SORT[sort desc by duration, tie by number]
    SORT --> LP[for W = 1..8: LPT assign to least-loaded, lowest index]
    LP --> COST[cost W = max load + 2000 x W]
    COST --> MIN[argmin cost; tie -> fewer workers]
    MIN --> H3[best-of-3 deterministic heuristics + <= 2 swap passes]
    H3 --> EMIT[workers = argmin assignment]
```
