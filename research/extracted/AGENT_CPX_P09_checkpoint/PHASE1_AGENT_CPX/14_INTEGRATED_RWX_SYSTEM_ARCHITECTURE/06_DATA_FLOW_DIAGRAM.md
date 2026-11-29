# 06 — Data Flow Diagram
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

## 1. End-to-end flow (build → image → run)
```mermaid
flowchart TB
  subgraph DEV[Dev repo - offline, never shipped]
    PIN[(sqlglot eb11aec)] --> ST[S1 static builders]
    PIN --> CV[S2/S4 coverage passes]
    PIN --> AU[S3 audit trace]
    PIN --> FL[S5 flaky runs]
    ST & CV & AU & FL --> PK[P1/P2 derive + pack]
    PK --> VAL[P3 validate]
    CORPUS[(corpus + labels)] --> EVAL[eval harness]
    EVAL -. go/no-go .-> VAL
  end
  VAL --> EXP[export_submission allowlist]
  EXP --> REPO[(public submission repo: Dockerfile, selector, maps, docs)]
  REPO --> BUILD[grader docker build: clone sqlglot at pin, verify hash, compileall]
  BUILD --> IMG[(image)]
  subgraph RUN[Grader run - no network, read-only]
    TJ[/data/tests.json/] --> M1
    CM[/data/commits/*.patch/] --> M1
    IMG --> M1
    M1 --> M2 --> M3 --> M5 --> M6 --> M7 --> M8 --> M9 --> OUT[/stdout JSON lines/]
    M4[(maps in memory)] --> M3 & M5 & M6 & M7
    SRC[(/app/sqlglot pre-images)] --> M3
    M10{{guard}} -. validates .-> M9
    M10 -. fallback line .-> OUT
    ERR[/stderr diagnostics/]
    M10 -.-> ERR
  end
```

## 2. Per-commit data transformations
| From → To | Data object | Fields that matter downstream | Loss allowed? |
| --- | --- | --- | --- |
| patch bytes → M2 | `ChangeSet` | paths, status, hunks (raw bytes) | none: unparseable parts become `Issue`s, never dropped silently |
| M2 → M3 | `ChangeAnalysis` | regions (kind, container, names, lines), file kinds, `NoopProof`, issues | none |
| M3 → M5 | `ImpactEvidence` | `direct`/`transitive` bitsets keyed by reason, widen requests | none |
| M5 → M6 | `Candidate` | catalog numbers + reasons, tier_max | none |
| M6 → M7 | `Selection` | decision, required numbers, fill pool | required ⊇ candidate unless EMPTY by T1 proof |
| M7 → M8 | `Assignment` | workers, cost | required numbers each placed exactly once |
| M8 → M9 | bytes | one ASCII JSON line | — |

## 3. Trust boundaries
1. `/data/*` is untrusted input. It is parsed defensively and never executed or imported. No patch is ever applied to disk.
2. `/app/maps` is trusted after the sha256 check against the MANIFEST.
3. `/app/sqlglot` is trusted after the build-time hash check. At runtime it is only read as bytes and never imported in the primary design.
4. stdout is written only by M0 through M9/M10. Every other module writes diagnostics to stderr via `guard.diag`.
