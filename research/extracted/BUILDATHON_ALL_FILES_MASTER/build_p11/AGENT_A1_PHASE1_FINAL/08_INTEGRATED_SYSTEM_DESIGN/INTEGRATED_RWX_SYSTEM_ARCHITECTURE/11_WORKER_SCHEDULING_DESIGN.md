# 11 — WORKER SCHEDULING DESIGN (MODULE M8)

P08 FILE 11 | AGENT A1 | 2026-11-21 | Protocol §3 Module 8 + §7: scheduling integrated with the
official objective; "do not assume maximum parallelism is optimal" is satisfied by exact evaluation
(AD-08). Scheduling methods compared below; kit anchors VERIFIED.

## 1. Objective (official, exact)

`commit_cost = 0` if plan empty, else `max_w load(w) + 2,000 ms × |non-empty workers|`, loads in whole
ms (`round(seconds×1000)`). Scheduling minimizes this EXACTLY over the heuristic family; no
approximation is assumed where evaluation is cheap.

## 2. Methods compared (protocol §3 Module 8 "compare scheduling methods")

| Method | Makespan quality | Fee handling | Determinism | CPU | Verdict |
| --- | --- | --- | --- | --- | --- |
| Fixed W (starter W=3) | poor off-nominal | ignores fee | yes | ~ | REJECTED (never optimal across loads) |
| Always W=8 | floor-limited | overpays 16 s | yes | ~ | REJECTED (44.8 vs 36.8 s full-suite) |
| √(L/2 s) rule | good first guess | approx | yes | µs | KEPT as sanity bound only |
| **Exact W=1..8 × LPT** | near-exact | exact | yes | ms | **ADOPTED (core)** |
| Best-of-3 heuristics (LPT; critical-first worst-fit; LPT+≤2 swap passes) | hedges tail cases | exact | yes | ms | **ADOPTED (upgrade)** |
| FFD bin packing | minimizes bin count, not makespan | wrong objective | yes | ms | REJECTED |
| Exact DP / BnB | exact | exact | yes | too high at scale | REJECTED (E-15 upgrade trigger: realized gap > 0.5 s → bounded BnB for n ≤ 40 heavy tests) |

## 3. Kit-verified anchors (scripts/p07_math_check.py)

- Full suite: W*=4 → 36.817 s (monster #1490 28.817 s pins the makespan floor; W=8 → 44.817 s).
- test_parser.py alone: W*=1 → 31.1 s (its internal 28.817 s giant makes splitting worthless).
- test_optimizer.py alone: W*=3 → 12.6 s; test_executor.py: W*=2 → 25.5 s; test_generator.py: W*=1.
- Tiny selections (median test 3 ms): W*=1 — over-splitting is score-negative (0.5 s on 3 workers =
  6.2 s vs 2.5 s).
Interpretation: W is a function of the selected DURATION VECTOR (giants + total), which selection
quality changes — M8 adapts automatically as precision removes giants from small commits.

## 4. Integration with the system

- Input: M7 FinalPlan + M1 durations. Output: `list[list[int]]` ≤ 8 non-empty lists (empty plan → `[]`).
- CPU: pure integer arithmetic, no processes (05_ §4) — scheduling adds no CPU risk.
- Determinism: sorted orderings + lowest-index tie-breaks; byte-identical across the 3 scoring runs.
- Interaction effects (protocol §7): better precision → smaller L → lower W* → lower fee; a wrong
  W=8 default costs ~8 s on full-suite-shaped commits; empty plans skip scheduling entirely.

## 5. Acceptance criteria

E-07/E-15: emitted cost ≤ Graham LPT bound on adversarial synthetic loads; kit anchors reproduced;
scheduler < 5 ms/commit; ≤ 8 non-empty workers by construction; zero duplicates (bitset input).
