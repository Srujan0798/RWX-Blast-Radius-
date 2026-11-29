# 06 — SCORING AND OPTIMIZATION ATTACK (ADVERSARIAL ATTACK E)

P10 FILE 06 | RED-TEAM LANE RT-AG6 (Algorithm Engineer) | 2026-11-21
Protocol P10 §8. Method: the official scoring equation is INDEPENDENTLY reconstructed from
S005 (kit_SCORING.md) — not copied from P07 — then every optimization assumption in P07 file
01 / P08 files 11_/12_ is attacked. Desk arithmetic class: VERIFIED ARITHMETIC executed by
/home/z/my-project/scripts/p10_desk_arithmetic.py on officially shipped kit data (S009).
Nothing here substitutes wall-clock for the official cost formula; nothing is an experiment.

---

## 1. Independent reconstruction (verified against S005, consistent with P07 01 §3)

```
d(n)            = round(seconds(n) · 1000)                       # integer ms, no drift
load(w)         = Σ d(n) over tests n in worker w
commit_cost(c)  = 0                        if plan empty
                = max_w load(w) + 2000·w′  otherwise           # w′ = non-empty workers
miss(c)         = 1 if ∃ failing test ∉ plan(c)               # ONE penalty per commit, even for 10 omissions
simulated       = Σ_c commit_cost(c) + 300,000 · Σ_c miss(c)
total           = simulated + CPU_us                           # container CPU user+sys, start→exit; build free
score           = middle(total_1, total_2, total_3), all 3 runs valid; floor((µs+50000)/100000)/10
```

Verification anchors recomputed by the script (S009 data): full-suite W-sweep
105.047 / 55.524 / 40.349 / 36.817 / 44.817 s for W = 1/2/3/4/8 — matches P07/P09 exactly;
starter = LPT-3 full suite = 40.349 s/commit. One miss (+300 s) = 8.15 full-suite commits —
the asymmetry that dominates every design decision. CONFIRMED.

## 2. Attack on selection assumptions

| Assumption attacked | Attack | Verdict |
| --- | --- | --- |
| "Selecting too few is catastrophic, so be conservative" | correct per asymmetry, BUT conservatism has a precise price: every whole heavy file (test_executor 25.5 s / W=2; test_parser 31.1 s / W=1) added without need costs seconds that competitors may not pay | CONFIRMED with a cost table obligation: the conservative-expansion ladder must quote its own price per rung (COR-09) |
| "Full-suite fallback is safe" | full suite + best W = 36.817 s/commit → 1,472.7 s per 40-commit batch + zero misses ONLY IF selection completeness holds; fallback is a score bunker, not a strategy; habitual fallback = forfeit | CONFIRMED as reserve-only (trigger fire-rate must be measured ≤ ~3/30 on replay, E-140) |
| "Uncertainty thresholds (θ0) protect the empty plan" | DERIVATION FLAW (desk arithmetic C4): break-even is P(miss) < C_def/300 where C_def is the ACTUAL defensive plan's cost. θ0 = 6.15% presumes C_def = 36.817 s (full-suite optimum; break-even 12.27%). A real defensive floor (import-closure subset, ~2–10 s) shifts θ0 to 0.33–1.67% — a 4–18× stricter gate | SPECIFICATION ERROR in P07 AD-09 lineage → COR-03 |
| "Test durations are known constants" | TRUE and load-bearing: durations come from tests.json, never estimated. Risk only if derived duration caches are keyed by test NUMBER (renumbering hazard) → COR-06 | CONFIRMED with keying hazard |
| "Incorrect test durations" (protocol item) | we never measure durations ourselves; the only incorrect-duration channel is a stale/local cache — eliminated by reading live tests.json at M1 load | RESOLVED by design |

## 3. Attack on scheduling assumptions

| Assumption attacked | Attack | Verdict |
| --- | --- | --- |
| "Sub-problems B and C are solved EXACTLY by LPT" (P07 01 §5) | FALSE as stated. LPT is a 4/3-approximation for makespan. Counterexample (script C1): durations [5,5,4,4,4] ms, W=2 → LPT 13, exact 12. On kit data (C2/C3): 25 of 65 realistic selections show a cost gap; max 2,000 ms per commit; W-argmin flips in 21 cases; summed gap over 60 oracle-shaped selections = 18,392 ms ≈ 24.5 s per 40-commit batch upper bound | SPECIFICATION ERROR → COR-02: exact W≤2 via bitset subset-sum (ms-DP, ~1–2 ms), LPT + bounded local search for W≥3, CPU-measured |
| "8 workers may be slower than fewer" | CONFIRMED arithmetically: full suite W=8 (44.817) worse than W=4 (36.817); fee-aware per-commit W sweep is mandatory; never a constant W | CONFIRMED (kit anchors) |
| "Startup overhead matters" | the 2,000 ms fee is SIMULATED arithmetic, not real startup cost; real container startup is charged only as CPU. Conflating the two would mis-tune W | CLARIFIED (no change) |
| "Unequal durations / load imbalance" | real: 3 tests > 5 s hold 55.3% of suite time; makespan dominated by un-splittable long tests; LPT gap above is exactly this effect | CONFIRMED → COR-02 |
| "CPU contention degrades parallel runs" | IRRELEVANT to the official score: simulated seconds are fixed per test; contention affects only real wall/CPU, and CPU is charged on ACTUAL use | CLARIFIED (drop from tuning criteria) |
| "Large and tiny test sets" | tiny selections: W=1 usually optimal (fee dominates); huge: W≈4; per-commit sweep handles both | CONFIRMED |

## 4. Attack on CPU assumptions (1:1 charge)

| Mechanism | Attack | Verdict |
| --- | --- | --- |
| Graph construction at runtime | must not exist (precomputed closures) — any runtime traversal is pure score loss | INVARIANT reaffirmed (04_ §4) |
| Parsing overhead | 60 patches × full re-parse at runtime: if M3 re-parses reconstructed files per commit, CPU scales with patch mass — ALLOCATION 0.25 s/commit must be measured (E-16 attribution) | MEASURE (P1) |
| Python startup | interpreter start is charged; a single process amortizes it once; per-commit subprocesses multiply it for nothing | INVARIANT (single process) |
| Serialization/caching | artifact load ≤ 1.5 s ALLOCATION; lazy per-commit working-set load is the fallback if E-79 shows overshoot | MEASURE |
| Multiprocessing | no score benefit (simulated seconds fixed; CPU summed) — strictly harmful | INVARIANT |
| Initialization (artifact integrity checks) | cheap hashes required for staleness safety (GF-11) — keep, budget | MEASURE |

CPU breakeven table (script C6): every 10 CPU s/batch = 33 missed-test-equivalents of
forgone savings ≈ 250 ms/commit of analysis we must NOT run. The CPU target (≤10 s) and the
precision race are the same race.

## 5. Scenarios where our optimization INCREASES the official score (protocol required)

| Scenario | Mechanism | Guard |
| --- | --- | --- |
| Over-precise selection with one wrong drop | −(a few s) won, +300 s lost | union semantics; corpus gates E-14/E-49 |
| Empty plan on a "no-op-looking" commit with a hidden failure (comment touching a docstring used by doctest-like checks — official text warns comment changes are "not guaranteed harmless") | gate admits empty → 300 s | COR-03 stricter θ0; comment-class patches route through analysis (D-039), never through kind assumptions |
| W chosen by LPT-based argmin | up to 2,000 ms/commit left on the table (C2) | COR-02 improved scheduler |
| CPU overrun by runtime analysis | each CPU s must be bought back 1:1 in simulated s | CPU budget discipline (D-046); attribution E-16 |
| Invalid run on any of 3 replays (contract bug, flaky emit) | ALL 3 must be valid — one invalid voids the submission | contract battery E-27..E-34 as gate g2 |
| Wall-clock breach at 60 commits | program killed → invalid | watchdog M10 (ADV-20); per-commit 4.5 s budget |

## 6. Incorrect mathematical assumptions found (protocol §8 required output)

1. **LPT exactness** — false; corrected with exact-W≤2 + bounded improvement (COR-02).
   Upper-bound value: ~24.5 s/40 commits; expected value lower; measured by E-142.
2. **θ0 from a constant C_def** — false; gate threshold must be computed per defensive-plan
   class (COR-03).
3. **"CPU contention" as a tuning factor** — not in the official cost model; removed.
4. All other P07 §5 claims (B/C decomposition given a fixed S; fee-aware W; never-constant-W)
   survive the attack arithmetically.

## 7. Honesty ledger

Every number in this file is either (a) VERIFIED ARITHMETIC from shipped kit data with a
recorded script, or (b) an ALLOCATION to be measured (E-16/E-79/E-142). No wall-clock
measurement is substituted for the official formula; no probability is invented; the 24.5 s
figure is explicitly an upper bound over oracle-shaped selections, not an expected gain.

STATUS: RT-AG6 independent review COMPLETE.
