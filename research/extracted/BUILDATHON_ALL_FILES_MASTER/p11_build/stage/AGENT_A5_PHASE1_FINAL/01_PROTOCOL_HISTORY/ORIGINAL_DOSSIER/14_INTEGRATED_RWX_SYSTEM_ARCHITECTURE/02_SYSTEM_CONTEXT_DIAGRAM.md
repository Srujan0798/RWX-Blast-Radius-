# 02 — SYSTEM CONTEXT DIAGRAM

P08 FILE 02 | AGENT A1 | 2026-11-21 | Protocol §3/§16: system boundary, external actors, official
envelopes. All envelope values VERIFIED (S002/S005/S047 re-check).

```mermaid
flowchart LR
    subgraph OFFICIAL[Competition environment - official]
      GH[(Public GitHub repo<br/>Dockerfile at top, <= 20 MB)]
      BUILD[Build: network OK, 4 cores, 8 GB,<br/>10 min; PyPI/npm/Docker Hub/<br/>GitHub-release/pin only]
      RUN[Run x3: NO network, 2 cores, 4 GB,<br/>3 min practice / 4.5 min final,<br/>read-only disk, /tmp 64 MB,<br/>user nobody, <= 256 procs]
      SCORE[Scorer: middle-of-3 totals,<br/>simulated + CPU, lower wins,<br/>tie -> earlier submission]
    end
    subgraph PRODUCT[Our submission image]
      ART[(Committed maps A1..A8<br/>plain files <= ~11 MB)]
      EP[selector/__main__.py<br/>single process, zero subprocesses]
    end
    DATA[(/data: commits/*.patch<br/>tests.json {tests, skipped})]
    OUT[stdout: one JSON line per commit<br/>{'commit': id, 'workers': [[nums]...]}]

    GH -->|final rebuilds image after cutoff| BUILD
    BUILD -->|clone pin, install, labeled run, write maps| ART
    ART -->|load once| EP
    DATA -->|read-only mount| EP
    EP -->|<= 2 MB UTF-8, no BOM| OUT
    OUT --> SCORE
    SCORE -->|validity gates x10 rules| RUN
```

## Boundary obligations (each enforced by a named module)

| Boundary obligation | Enforcing module | Failure mode if violated |
| --- | --- | --- |
| Exactly one JSON line per commit, every commit covered | M9 + M10 fail-safe | `missing_commit` → run invalid ×3 |
| Test numbers valid, unique, ≤8 non-empty workers | M8/M9 assertions | `repeated_test`/`too_many_workers` |
| stdout purity (no logs) | M9 single buffered write; logs → stderr | non-JSON on stdout → rejected |
| No network, no writes beyond /tmp scratch, readable-by-nobody artifacts | build step B9 (chmod) + M1 | runtime crash / unreadable map |
| ≤ 20 MB repo, no submodules/LFS | B9 packaging check | build failure |
| Deterministic bytes across the 3 runs | AD-08/AD-12 (no wall-clock, no randomness) | middle-of-3 fragility |

## What the system deliberately does NOT do

- No runtime test execution, no pytest, no subprocesses (CPU charged 1:1; 256-proc ceiling avoided).
- No network access, no telemetry, no caching servers.
- No patch→tests or kind-of-edit→tests tables (rules ban; D-039 boundary ruling).
- No dev-time agentic infrastructure inside the image (P06 Mode-7 wall; file 14_ §14).
