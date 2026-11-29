# 12 — Scoring-Aware Design and Performance Budget
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

## 1. The scoring function the system minimises [VF, SCORING.md S-173 / README S-186]
\[ \text{Run total} = \sum_{c} \Big( \underbrace{\max_i L_{c,i}}_{\text{busiest worker}} + \underbrace{2\,\text{s}\cdot k_c}_{\text{worker overhead}} + \underbrace{300\,\text{s}\cdot \mathbb{1}[\text{miss}_c]}_{\text{miss}} \Big) + \underbrace{\text{CPU}_{\text{container}}}_{\text{our process}} \]
- Durations are rounded to whole ms. The board shows `floor((µs + 50000)/100000)/10`, which is 0.1 s granularity.
- Each submission runs 3 times, and the median total counts; all runs must be valid.
- The top 5 are re-scored 5×. Ties go to the earlier submission.

| Lever | Size per commit (sample `tests.json`) | Module(s) that move it |
| --- | --- | --- |
| miss | +300 s | M3, M5, M6, M7 (recall) |
| run-all fallback | 36.817 s at k = 4 (E-P8-3) | M7 (how often), M8 (packing) |
| non-empty floor | ≥ 2 s + max selected d | M7 (T1 decides EMPTY), M8 (k) |
| heavy test leakage | +28.8 s (`test_max_nodes`), +21.5 s (`test_execute_tpcds`) | M5 precision (N-2), M8 (dominant term) |
| CPU | every 0.1 s of batch CPU = 0.1 on the board | all; XC dominates if enabled |

## 2. Trade-offs between modules (no component optimised in isolation)
| Trade-off | Mechanism | Design response | Evidence class |
| --- | --- | --- | --- |
| more precise impact analysis ↔ more CPU | each extra parse, BFS or trace costs CPU on every commit | Precision is bought at build time (maps) and only looked up at runtime. M3 compiles only when the ASTs are equal. BFS is capped. Measured order: ≈ 15 ms/commit for the heaviest primitive mix (E-P8-2), i.e. ≈ 0.9 s per 60 commits, versus 2 s+ saved for each commit moved from SELECT to EMPTY. | AD; numbers VF (sandbox) |
| conservative selection ↔ execution cost | widening adds the selected tests' max load | Widening is *local* (L1 file users, L2 package users) before RUN_ALL. Moving a random set to run-all costs a median Δ = 34.2 s (E-P8-3), which pays only if P(miss) > Δ/300 ≈ 11%. RUN_ALL is therefore kept for T4 (no model) only. | AD from VF arithmetic; no probability estimated (D-46) |
| more workers ↔ overhead | +2 s per worker | k-sweep per commit, never fixed k (D-28); run-all optimum k = 4 | VF |
| T1 EMPTY ↔ miss risk | EMPTY saves ≥ 2 s + d, while a false EMPTY costs 300 s | T1 requires the 5 conditions (09 §3) and X-06. One false EMPTY outweighs ≥ 150 correct EMPTYs at 2 s each. | AD; VF arithmetic |
| XC certification ↔ CPU | E-P7-3 measured 0.173–0.482 s/commit of in-box overhead (sandbox), against a ≥ 2 s gain only on harmless code edits | XC is **off** in the primary image; it is a separately gated variant (K22, D-43). | VF (sandbox) / HY (grader) |
| slack and zero-ms fill ↔ nothing | free by construction (11 §4) | always on | VF arithmetic |
| unmapped tests ↔ small cost | +0.494 s total if all six land on one worker (sample) | include (D-60); usually fits in slack | VF measured |

## 3. Performance budget allocation (targets; to be measured by X-04/X-10 on x86)
These are **allocations, not predictions**. MacBook timings are not used (P08 §8; D-23). The sandbox analogues indicate order of magnitude only.

| Budget item | Allocation per batch (practice, N commits) | Sandbox analogue | Measurement |
| --- | --- | --- | --- |
| interpreter start (`-I -B`, precompiled) | ≤ 0.05 s | `python -I -S -c pass` 0.008 s user (sandbox, 3.14) | X-04 |
| M1 env + tests.json | ≤ 0.03 s | tests.json load < 10 ms (E-P8-2) | X-04 |
| map decode (lazy) | ≤ 0.10 s | coverage table decode 0.01 s (E-P8-1) | X-04 |
| run-all packing (once) | ≤ 0.02 s | part of E-P8-3 (1,620 tests × 8 k) | X-04 |
| per commit M2–M10 | ≤ 0.025 s average, ≤ 0.25 s max | E-P8-2: 0.44 s / 30 commits = 0.015 s | X-04 per-commit histogram |
| **total primary CPU** | **≤ 0.2 s + 0.025 s × N** (≈ 1.7 s at N = 60) | — | X-04 (median of 5) |
| XC variant only | + ≤ 0.1 s per certified commit (D-43) | E-P7-3: 0.17–0.48 s | X-01/X-04 |
| wall time | ≤ 30 s target against limits of 180 s (practice) and 270 s (final) | — | X-10 |
| memory | ≤ 512 MB peak RSS against 4 GB | — | X-10 |
| `/tmp` | 0 B (primary); ≤ 32 MB (XC) against 64 MB | — | X-10 |
| processes | 1 (primary); ≤ 3 (XC) against 256 | — | X-10 |
| stdout | ≤ 0.7 MB at 90 commits worst case (≈ 7,027 B per run-all line) against 2 MB | VF arithmetic | X-10 |
| repository | ≤ 9 MB total against 20 MB (maps ≤ 5 MB; coverage 0.22 MB measured) | E-P8-1 | CI size check |
| build (grader) | clone + compileall: ≪ 10 min; no tests run | — | K02/K18 |

## 4. Build-time vs runtime placement (the rule)
- **Build time:** anything whose result depends only on the pinned commit. That covers coverage, spans, names, def-graph, imports, fixture traces, flags and test structure.
- **Runtime:** only what depends on the patch. That covers parsing, applying, AST comparison, rule lookup and packing.
- A runtime cost that is the same for every commit is computed once per batch (run-all packing, number translation).
- A runtime cost that is the same for every batch belongs at build time.

## 5. Multiprocessing strategy
None in the primary design (D-62). The 2 cores are not a lever: CPU seconds are charged regardless of parallelism, and wall time is not binding. Parallelism would only add pid, fork and memory risk.
