# 20.3 — WORKER ALLOCATION ARCHITECTURE & FAILURE/FALLBACK FLOW

P07 FILE 20.3 | AGENT A1 | 2026-11-21

## Worker-allocation architecture (protocol item 5)

```mermaid
flowchart TD
    S[selected set S with exact ms durations] --> EM{S empty?}
    EM -->|yes| W0[workers = [] - commit cost 0]
    EM -->|no| VEC[duration vector]
    VEC --> SEARCH[for W in 1..8: LPT assignment -> makespan W]
    SEARCH --> OBJ[cost W = makespan W + 2000 x W]
    OBJ --> ARG[argmin; tie -> smallest W]
    ARG --> ALT[alternate heuristics: critical-first worst-fit; LPT + <= 2 swap passes]
    ALT --> BEST[final = min cost across the three; deterministic tie-breaks]
    BEST --> VALIDATE{assertions: numbers in range; no dups; <= 8 non-empty; <= 2 MB stdout}
    VALIDATE -->|pass| EMIT[emit JSON line]
    VALIDATE -->|fail| SAFE[fail-safe: full-suite plan via same pipeline]
    SAFE --> EMIT
```

Verified anchors (kit data): full suite → W\*=4 (36.817 s; W=8 costs 44.817); test_parser.py alone →
W\*=1 (monster test pins the floor); test_optimizer.py alone → W\*=3; tiny selections → W\*=1.
Worker count is a computed function of the selected duration vector — never a constant.

## Failure and fallback flow (protocol item 7)

```mermaid
flowchart TD
    X[any runtime anomaly] --> K{kind?}
    K -->|patch unparseable| F1[FULL SUITE plan for that commit]
    K -->|config file changed| F1
    K -->|artifact integrity check fails| F2[defensive mode: full-suite plans for ALL commits]
    K -->|unexpected exception mid-batch| F3[catch per commit -> full-suite plan; continue batch]
    K -->|gate uncalibrated / corpus thin| F4[gate disabled -> defensive floor, never empty-by-assumption]
    K -->|L2 unsafe on E-14/E-17| F5[layer demotion ladder: L2 -> module granularity -> drop]
    K -->|LANCE corpus miss| F6[LANCE OFF permanently -> BULWARK core]
    K -->|CPU > 20 s (E-16)| F7[artifact downgrade: AN t -> file aggregates]
    K -->|wall-clock breach risk (E-19)| F8[simplify stack to SENTINEL+PIVOT]
    K -->|everything compromised| F9[SHIP SENTINEL+PIVOT - pre-built, audit-trivial]
    F1 --> EMIT[valid stdout guaranteed]
    F2 --> EMIT
    F3 --> EMIT
    F4 --> EMIT
    F5 --> EMIT
    F6 --> EMIT
    F7 --> EMIT
    F8 --> EMIT
    F9 --> EMIT
```

Design invariant: **a valid output always exists and is always emitted** — every failure path lands on
a legal plan (worst case = the starter's full-suite split), because an invalid run voids all three
scoring attempts while a suboptimal valid run only costs seconds.
