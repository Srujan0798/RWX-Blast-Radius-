# 08 — CPU, MEMORY AND RUNTIME FAILURES (ADVERSARIAL ATTACK G)

P10 FILE 08 | RED-TEAM LANE RT-AG7 (Benchmark & Reliability Operator, second charter) | 2026-11-21
Protocol P10 §10. Posture: ASSUME the architecture performs worse than expected and find out
why. Constraints honored: 2 CPU / 4 GB runtime, 3 min practice / 4.5 min final wall, 20 MB
repo, /tmp 64 MB, stdout ≤ 2 MB, CPU charged 1:1. Discipline: NO memory/runtime numbers are
invented — every figure below is either an ALLOCATION (P08 D-046) pending measurement
(E-79..E-85), or VERIFIED ARITHMETIC from shipped kit data.

---

## 1. Why the architecture could underperform (attack catalogue)

| ID | Underperformance mechanism | Where it bites | Budget status | Failure threshold & response |
| --- | --- | --- | --- | --- |
| RC-01 | Repository/artifact bloat: 8 artifacts + pin source + runtime code vs 20 MB repo cap | build/packaging | ≤ ~11 MB ALLOCATION (register 14_/04 §4) | packaging gate E-19: > 20 MB = build fails; ladder: drop A7 → A6 → A5 (COR-08 order) |
| RC-02 | Python interpreter startup charged | every run start | unavoidable constant; single process amortizes | measured at E-79; if startup+load > 2.5 s, artifact compaction (drop per-test masks → per-file bitsets only) |
| RC-03 | AST parsing cost at runtime | M3 reconstruct+parse of changed files | 0.25 s/commit ALLOCATION | E-16 attribution: > 0.25 s avg → parse only changed files' headers for structural flags; full parse only when checksums demand |
| RC-04 | Graph/index construction at runtime | FORBIDDEN by invariant (04_ §4) | — | violation = design bug; unit-asserted |
| RC-05 | Memory duplication (indexes × per-commit working sets) | M4/M5 | ≤ 200 MB RSS ALLOCATION of 4 GB | E-85: RSS > 500 MB → lazy per-commit load; never shed safety layers (E-68 order) |
| RC-06 | Large coverage indexes (per-test file masks) | artifact size + load | columnar binary ALLOCATION | E-79; compaction ladder above |
| RC-07 | Data serialization (JSON artifacts) | startup | ≤ 1.5 s ALLOCATION | binary columnar already chosen; if breached, split load across commits (lazy) |
| RC-08 | Excessive process creation | any subprocess (multiprocessing, per-commit workers) | ZERO allowed | CPU 1:1 + no benefit; asserted in code review + CI |
| RC-09 | Excessive worker COUNT in plan | M8 emitting more workers than fee-optimal | fee-aware sweep (COR-02 improved) | E-70..E-78 anchors; regression if argmin logic changes |
| RC-10 | Initialization (integrity hashes of pin files) | M1 | budget inside startup ALLOCATION | hash only headers/sizes; full hashes at build |
| RC-11 | Dependency loading (imports of heavy libs at runtime) | module import cost charged | stdlib-only runtime (D-020) | import-time lint in CI |
| RC-12 | Output generation (60 × up-to-1620-number lines) | M9 | ≤ 0.5 MB worst case vs 2 MB cap (VERIFIED arithmetic) | streaming emit per commit; no buffering of full batch |
| RC-13 | Wall-clock breach at 60 commits × heavy patches | M2..M9 | 4.5 s/commit ALLOCATION incl. 20% margin (E-19 gate) | M10 watchdog: at T-remaining < reserve, remaining commits get safe plans (last known-good tier), never invalid output (ADV-20) |
| RC-14 | CPU overrun by analysis enthusiasm (L2 traversal, L1b refinement on huge files) | M5 | 10 s target / 20 s hard cap (D-046) | per-commit CPU accounting; over-budget → skip refinement layers for remaining commits (E-16 lineage) |
| RC-15 | Host contention noise in the 3-run median | measurement, not product | median-of-3 + spread documented (E-98, R-038) | if run-spread > 2 s, widen tie-band assumptions, not thresholds |

## 2. Worst-case scenarios to rehearse (Phase 2, folded into E-144/E-145)

| Scenario | Definition | Asserted survival behavior |
| --- | --- | --- |
| WC-1 | 60 commits, every patch touching ≥ 5 files incl. one collection-config file | config→SUITE fires on affected commits; wall budget still respected (SUITE plans are precomputed cost, not runtime cost); CPU unchanged |
| WC-2 | 60 commits, all patches maximally messy (binary, truncated hunks, renames) | every commit yields a legal plan via conservative tiers; zero silent drops; wall respected |
| WC-3 | artifacts missing/corrupt at runtime (defensive mode) | integrity failure → defensive mode → module/file tiers → SUITE floor; still fully legal (ADV-18) |
| WC-4 | largest possible plans (full suite on every commit, all 3 runs) | stdout 60 × ~0.5 MB... VERIFIED: 60 × 1620 numbers ≈ 0.5 MB total — inside 2 MB cap; scheduling k*=4; cost ≈ 1,472.7 s/40-scaled — legal, ugly, alive |
| WC-5 | adversarial duration distribution (one 28.8 s monster selected with 50 tiny tests) | scheduler isolates monster; fee-aware W; no rebalance pathology (E-107) |

## 3. Resource budgets and thresholds (consolidated, all ALLOCATIONS unless marked)

| Budget | Allocation | Measured by | Breach response ladder |
| --- | --- | --- | --- |
| Runtime CPU | ≤ 10 s target / 20 s hard cap / batch | E-79/E-16 | skip refinement layers → artifact downgrade → SENTINEL+PIVOT plans |
| Startup (load+init) | ≤ 1.5 s | E-79 | artifact compaction → lazy load |
| Wall | ≤ 3.6 min practice / ≤ 4.5 min final (≥20% margin) | E-19 | watchdog safe plans (never invalid) |
| Memory | ≤ 200 MB RSS (of 4 GB) | E-85 | lazy per-commit load; shed caches, never safety |
| Artifacts on disk | ≤ ~11 MB of 20 MB | E-19 packaging | drop A7 → A6 → A5 (COR-08) |
| stdout | ≤ 0.5 MB worst case (cap 2 MB, VERIFIED arithmetic) | E-108 | streaming emit |
| /tmp scratch | KB-scale (cap 64 MB) | E-85 | none needed by design |

## 4. What MUST be measured in Phase 2 (no invented numbers, protocol §10 required)

1. Interpreter startup + artifact load (E-79) — the only fixed cost we cannot design away.
2. Per-commit CPU attribution: parse vs selection vs scheduling vs emit (E-16).
3. RSS peak under WC-1..WC-5 (E-85).
4. Wall distribution across the 3-run median (E-19/E-98).
5. CPU run-to-run spread (E-98) before any tie-band decision.
6. Scheduler improvement CPU cost of COR-02 (must be ≪ the makespan it saves; budget < 5 ms/commit retained from D-054).

## 5. Simplification opportunities found by this lane

- The single-process/stdlib/zero-subprocess posture is not just compliance — it is the
  entire CPU story; every "nice to have" runtime analysis (deep re-parse, L2 traversal,
  per-commit subprocesses) is scored against the 1:1 CPU charge and loses.
- COR-02's exact scheduler must EARN its CPU: bitset W=2 exactness is near-free; the W≥3
  local-search pass must be pass-bounded, not converged-bounded.
- If E-79 shows artifact load is the dominant CPU term, the correct response is fewer/larger
  artifacts (packaging change), not runtime cleverness.

STATUS: RT-AG7 (second charter) independent review COMPLETE. All numeric claims are
allocations or verified arithmetic; nothing is a measurement.
