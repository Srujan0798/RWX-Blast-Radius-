# 07 — WORKER SCHEDULING BENCHMARKS (VALIDATION STAGE G)

PROTOCOL: P09 | STAGE: G — Worker scheduling, investigated INDEPENDENTLY of test selection | OWNER: AG-6 (M8 scheduler)
STATUS: PLANNED. Scheduling is decoupled from selection: for a FIXED selected set,
the scheduler minimizes cost = max worker load + 2 s × (non-empty workers), ≤ 8
workers, ms arithmetic. More workers do NOT imply a better score — the kit arithmetic
already proves it on the full suite (W=8 costs 44.817 s vs W=4 36.817 s per commit,
VERIFIED ARITHMETIC 01_ §2).

---

## 1. Fixed anchors from kit data (VERIFIED ARITHMETIC, not experiment results)

Full-suite selection (1,620 tests, 103,047 ms) under exact LPT:

| W | max load (ms) | ideal (ms) | imbalance (ms) | fees (ms) | per-commit cost (s) |
| --- | --- | --- | --- | --- | --- |
| 1 | 103,047 | 103,047 | 0 | 2,000 | 105.047 |
| 2 | 51,524 | 51,523.5 | 0 | 4,000 | 55.524 |
| 3 | 34,349 | 34,349 | 0 | 6,000 | 40.349 |
| 4 | 28,817 | 25,761.75 | +3,055 | 8,000 | 36.817 |
| 8 | 28,817 | 12,880.875 | +15,936 | 16,000 | 44.817 |

Reading: the 28.817 s test is un-splittable; beyond W=4 the fees grow faster than
balancing gains. The optimum W depends on the SELECTED SET's duration distribution —
exactly the hypothesis E-70..E-78 quantify. For tiny selections (e.g., one 3 ms test)
the best plan is 1 worker: cost = load + 2,000 ms; any additional non-empty worker
adds a pure 2 s fee, and empty workers are dropped by the scorer anyway.

## 2. Configurations compared (P09 §10 list)

| Config | Definition | Fee behavior | Notes |
| --- | --- | --- | --- |
| S1 | One worker | +2 s once | floor for tiny selections |
| S2 | Fixed 2 workers | +4 s | baseline for medium sets |
| S3 | Starter-fixed 3 | +6 s | kit anchor; replay parity baseline |
| S4 | Fixed 4 | +8 s | full-suite optimum per arithmetic |
| S5 | Fixed 8 | +16 s | expected WORSE for large sets; harmless for tiny (empties dropped) |
| S6 | Adaptive worker count | fees vary | k* = argmin over k of [LPT_k makespan + 2000k], k ∈ 1..8, computed per commit from durations |
| S7 | Greedy load balancing (list scheduling in given order) | fees vary | robustness baseline for ordering effects |
| S8 | LPT (longest-processing-time-first) exact | fees vary | kit/PIVOT anchor; 4/3-approx guarantee for pure makespan (Graham), fee term handled by S6 search |
| S9 (E-77) | Alternative cost-aware scheduling | fees vary | best-of-{LPT, LPT-with-fee-rebalance, exact DP for small n} per commit; exhaustive check for n ≤ 12 |

## 3. Constraints respected in every benchmark (P09 §10)

2-second overhead per non-empty worker; maximum 8 workers; official test durations
(ms-rounded) from tests.json; CPU constraints (2-core run container; scheduler must
stay cheap — < 5 ms/commit target, E-15 lineage); aggregate CPU cost of the scheduler
itself is charged. Deterministic tie-breaking (index order) for reproducibility (E-95).

## 4. Metrics per benchmark run

maximum worker load; total simulated time; worker overhead (fees Σ); load imbalance
(max − ideal); CPU usage (scheduler attribution); scheduling computation cost (µs per
commit); final aggregate score. All computed by the E-21-certified scorer from the
emitted plans — never self-reported by the scheduler.

## 5. Experiment ledger (all PLANNED)

| ID | Hypothesis | Input | Procedure | Metrics | Acceptance | Failure condition | Compliance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E-70 | W-sweep on FIXED full-suite selection reproduces the arithmetic anchors | tests.json only | emit plans for S1..S5 on full suite; score | per-commit costs (§1 table) | matches arithmetic to the ms | any mismatch → scheduler bug (deterministic; no statistical excuse) | selection fixed → pure scheduling signal |
| E-71 | Fixed-2 vs adaptive on realistic selections | replay selections of all variants | score S2 vs S6 per commit | cost deltas, k* distribution | adaptive ≤ fixed-2 everywhere (per-commit) | adaptive worse anywhere → implement bug | fees modeled exactly |
| E-72 | Fixed-4 vs adaptive | same | S4 vs S6 | cost deltas; where k*=4 frequency | adaptive ≤ fixed-4 everywhere | same | — |
| E-73 | Fixed-8 is dominated on large selections | full suite + large selections | S5 vs S6 | cost delta, fee share | fixed-8 worse by ≥ 4 s/commit on full suite (arithmetic band) | fixed-8 wins anywhere on large sets → fee model wrong | refutes "8 workers default" forever |
| E-74 | Adaptive k* is a function of the duration distribution | synthetic duration distributions (skewed/balanced/tiny/large) | sweep k* vs distribution shape | k* map, marginal-fee curve | k* reproduces anchors: full suite k*=4; single-test k*=1 | k* off-anchor → objective bug | synthetic durations labeled synthetic |
| E-75 | Greedy (S7) vs LPT (S8) on identical sets | replay selections | paired per-commit comparison | makespan deltas | LPT ≤ greedy + 0 ms on every commit (LPT dominance expected, list-scheduling order effects) | greedy wins → ordering bug or tie-break flaw | deterministic tie-breaks |
| E-76 | PIVOT exact scheduler meets the LPT bound | kit durations + adversarial synthetic loads | E-15 protocol: emitted cost ≤ LPT bound | cost vs bound | ≤ bound on 100% of adversarial loads | cost > bound → harness bug | scheduler < 5 ms/commit |
| E-77 | Fee-aware best-of beats pure LPT on small/medium sets | selections with n ≤ 12 and skewed tails | exact DP / enumeration per commit; compare vs S8 | cost deltas | ≥ 0 improvement; never worse (best-of includes S8) | worse anywhere → comparison bug | exhaustive check feasible only at small n |
| E-78 | Selection–scheduling interaction: k* shifts with selection quality | selections from E-51..E-57 variants | recompute S6 per variant; correlate k* with selection size/duration stats | k* per variant; joint vs decoupled delta | decoupled (select-then-schedule) within 1 s of joint optimum on ≥ 95% commits | decoupled loses > 1 s on > 5% commits → reconsider joint optimization (P07 §3 six-sub-problem verdict re-opened) | selection algorithms untouched |

## 6. Decision rules produced by Stage G

1. Runtime scheduler = S6 adaptive (k* search over S8/S9 generators) IF E-70..E-77
   confirm; else fixed W per measured distribution (S4 default).
2. The scheduler NEVER assumes more workers help: k* is computed, not guessed.
3. Scheduler CPU budget: < 5 ms/commit; breach → simpler generator (S8) regardless of
   cost optimality (CPU is scored).
4. Fee-model unit tests: any change to durations parsing (round to ms) or fee logic
   re-runs E-70 automatically (regression gate in CI).

STATUS: Stage G PLANNED. All anchors in §1 are arithmetic; no scheduling benchmark has
been executed.
