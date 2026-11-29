# 03 — COMPONENT ARCHITECTURE

P08 FILE 03 | AGENT A1 | 2026-11-21 | Protocol §3: the two layers as component diagrams with explicit
interfaces; §4 requirement "no circular module dependencies" verified structurally below.

## 1. Layer A — build-time intelligence pipeline (components B1..B9)

```mermaid
flowchart TD
    B1[B1 clone sqlglot at pin eb11aec4] --> B2[B2 install env<br/>requirements.lock exact]
    B2 --> B3[B3 static pass: AST+bytecode walk<br/>-> A3 import graph, A5 name graph,<br/>A6 checksums+top symbols, A7 triggers]
    B2 --> B4[B4 labeled suite run x1<br/>coverage.py dynamic_context=test_function<br/>-> A1 coverage reverse map, A2 function ranges,<br/>A5 AN t + Visible sets]
    B2 --> B5[B5 fixture closure via pytest collection<br/>-> A4 fixture map]
    B4 --> B6[B6 calibration on dev/build corpus<br/>-> A8 gate threshold + provenance]
    B3 --> B7[B7 compact columnar serialization<br/>magic + version + row checksums]
    B4 --> B7
    B5 --> B7
    B6 --> B7
    B7 --> B8[B8 validation: integrity replay,<br/>spot-checks vs manual traces]
    B8 --> B9[B9 packaging: chmod for nobody,<br/>size budget check, Dockerfile finalize]
```

Owners: B1/B2/B9 AG-7; B3/B4/B5/B7 AG-5; B6 AG-3 (rules) + AG-5 (compute); B8 AG-7 + AG-4 sign-off.
Gates: B4 → E-11; B3+B4 → E-12; B6 → E-08; B9 → g4 freeze checks (P06).

## 2. Layer B — runtime engine (components M1..M10)

```mermaid
flowchart TD
    M1[M1 Input/Environment Validator] --> M2[M2 Patch Parser]
    M2 --> M3[M3 Change Intelligence]
    M3 --> M4[M4 Graph/Index Engine - read-only]
    M3 --> M5[M5 Impact Analysis Engine]
    M4 --> M5
    M5 --> M6[M6 Test Selection Engine]
    M6 --> M7[M7 Risk & Fallback Engine]
    M7 --> M8[M8 Worker Scheduler]
    M8 --> M9[M9 Output Serializer]
    M10[M10 Internal Guard] -.wraps per commit.-> M2
    M10 -.wraps per commit.-> M9
    M10 -.integrity fail -> defensive mode.-> M1
```

## 3. Module registry (schemas in 07_; failure behaviour in 13_)

| Module | Consumes | Produces | Read/write |
| --- | --- | --- | --- |
| M1 | /data tree + artifact files | Environment{durations, commits, artifacts_ok} | read-only |
| M2 | patch bytes | ChangeSet | in-memory |
| M3 | ChangeSet + A6 | FileClasses, ElementDelta, flags{structural, risky} | in-memory |
| M4 | A1..A5, A7 (loaded once) | query results: bitsets | read-only indexes |
| M5 | M3 outputs + M4 queries | Evidence{L1,L1b,L2,L2b,L1f,L3,T1..T4} | in-memory |
| M6 | Evidence + policy constants | Selection{S bitset + audit} | in-memory |
| M7 | Selection + M3 flags + A8 | FinalPlan{S or empty or suite} | in-memory |
| M8 | FinalPlan + durations | Workers[list[list[int]]] | in-memory |
| M9 | commit_id + Workers | one JSON line (str) | stdout buffer |
| M10 | everything | guarded execution, fail-safe plans | stderr only |

## 4. Dependency discipline (protocol §4: no circular dependencies)

Static import order (module-level, acyclic by construction):

```
artifacts (loader) ← validator(M1) ← patch_parse(M2) ← change_intel(M3) ← graphs(M4)
change_intel → impact(M5) → select(M6) → risk(M7) → schedule(M8) → emit(M9)
guard(M10) imports M2..M9 ONLY for the fail-safe path; nothing imports M10.
```

Enforcement: CI import-linter check (no module imports a later-indexed module except M10's guarded
wrapping); contract changes = new DECISIONS entry (P04 coordination rule 4).

## 5. Configuration surface (all defaults recorded in 01_ ADRs)

`--lance-mode` (OFF), `--gate` (OFF until E-08), `--artifact-mode` (full | file-aggregate),
`--parser` (unidiff | hand-rolled, A/B at T1), `--defensive` (forces full-suite plans; the always-
available escape hatch). No environment-dependent behavior; config is CLI/static only.
