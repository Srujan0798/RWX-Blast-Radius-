# DIAGRAMS — ARCHITECTURE AND DATA FLOW

## D1. End-to-end system (build stage uncharged; run stage charged)

```
BUILD STAGE (uncharged: 4 cores, 8 GB, 10 min, whitelisted network)
┌────────────────────────────────────────────────────────┐
│ sqlglot @ eb11aec4 (clone allowed) + tests.json schema │
│   [A metadata generation]                              │
│   ├─ pytest + coverage → L1 coverage-hash layer        │   ships as plain files
│   ├─ import graph → L2b reverse closure                │   (readable by nobody),
│   ├─ fixture closure → L1f                             │   ID-keyed (COR-06),
│   ├─ name-element maps → L2 (precision, earn-in)       │   completeness asserted
│   └─ durations, skipped, R-rule tables                 │   (COR-07); ≤ 20 MB repo
└────────────────────────────────────────────────────────┘
                      │ committed in repo → image (read-only at runtime)
                      ▼
RUN STAGE (charged: 2 CPUs, 4 GB, 3 min batch, offline, /tmp 64 MB, stdout ≤ 2 MB)
┌────────────────────────────────────────────────────────┐
│ /data/tests.json + /data/commits/*.patch               │
│   [B parse (unidiff; parse-fail → safe plan)]          │
│      enumerate DIRECTORY first (COR-05)                │
│   [C/D static analysis + classification]               │
│   [H propagation via precomputed closures — no traversal]
│   [I selection: SAFETY WALL union → conservative        │
│       expansion → earn-in precision (L1b/L2, gated)]    │
│   [J tiers + AEGIS empty-plan gate (default OFF)]       │
│   [K fee-aware W sweep (argmin makespan+2000k)]         │
│   [L exact W≤2 / LPT+bounded search W≥3 + hedging]      │
│   [M contract battery + fail-safe emitter (every commit │
│       gets a line; numbers validated; ≤2 MB stdout)]    │
└────────────────────────────────────────────────────────┘
```

## D2. Selection layers and the fallback ladder (components I/J)

```
precision/uncertainty ─────────────────────────────────────────────►
   LOW                        MEDIUM                      HIGH
┌──────────────────────┐  ┌──────────────────────┐  ┌──────────────────────┐  ┌───────────────────┐
│ WALL + L1b function  │  │ WALL + L2 module tier│  │ WALL + file-level    │  │ select-all at     │
│ refinement (gated)   │→ │ broadening (default  │→ │ broadening; unknown  │→ │ fee-aware best W  │
│ (LANCE OFF)          │  │ for unknown kinds)   │  │ kinds land here      │  │ (never misses)    │
└──────────────────────┘  └──────────────────────┘  └──────────────────────┘  └───────────────────┘
        ▲ AEGIS empty-plan gate (θ0, default OFF) may yield an EMPTY plan inside the wall tier
          only when the corrected break-even band (0.33–1.67%) and evidence rules are satisfied.
Escalation is one-way per commit; triggers are deterministic; every rung quotes its price (COR-09).
```

## D3. Scheduling math (components K/L, COR-02) [KIT-anchored]

```
selected durations (ms) ──► for k = 1..8:  exact assignment if k ≤ 2 (bitset subset-sum)
                                           else LPT + pass-bounded local search
                          ──► k* = argmin_k ( makespan_k + 2000·k )     # never a constant:
                              select-all: W=4 → 36.817 s beats W=8 → 44.817 s (28.8 s test pins makespan)
                          ──► slack_i = makespan* − load_i: hedge tests with dur ≤ slack_i
                              (zero-cost miss insurance; invariant: never raises the max)
```

## D4. Phase 2 process view (gates as milestones)

```
G0 env+scorer replica → G1 metadata substrate → G2 SENTINEL+PIVOT ships first (safety floor)
      → G3 zero-miss calibrated selection (leave-one-kind-out) → G4 scheduling + hedging verified
      → G5 mutation-harness robustness → G6 CPU + packaging → G7 final freeze (last-green policy)
(fail any gate → revert to last green; two G3 failures → stay on SENTINEL+PIVOT)
```

## D5. Score flow (verified formula, kit-verified anchors)

```
per commit: max(worker loads) + 2000·k_nonempty        [V; 0 if no workers]
  + 300,000 per commit with ≥1 unselected failing test  [V]
= simulated                                  [KIT: select-all best-W = 36.817 s/commit]
  + CPU µs of ALL container processes, start→exit       [V; build NOT charged; CPU 1:1]
= total;  score = median of 3 valid totals          [V; ties → earlier submission]
frontier anchors [KIT/board]: baseline 1,614.1 (≈40×40.349); practice best 131.5; median 225.4;
  select-all floor ≈ 1,473 s/40; test-oracle ≈ 125.8 s/40; file-oracle ≈ 342 s/40.
```
