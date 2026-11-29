# 01 — OPTIMIZATION PROBLEM FORMALIZATION

P07 FILE 01 | AGENT A1 | 2026-11-21
Sources of truth: kit_SCORING.md (S005, archived verbatim; re-verified live 2026-11-21 as S047 — no changes),
track page (S002; S047 re-verification), kit README, kit tests.json + sample answers.json (S009).
Protocol requirement (§3 refined; §6 first list): reconstruct the exact official objective; do not replace
official semantics with a simplified objective. Reconciliation with P02's 02_SCORING_MATHEMATICS.md is 1:1
(13/13 boundary checks, D-010); P07 adds batch-structure forensics and real-data economics.

---

## 1. Inputs (VERIFIED FACT)

- `/data/tests.json` = `{"tests": [...], "skipped": [...]}`; entry = `{"number": n, "id": node-id,
  "file": path, "seconds": s}`; numbers 0..N-1, no gaps, listed order; seconds has 3 decimals;
  `skipped` tests cannot fail and have NO number (they can never be referenced in output).
  Kit sample: N = 1,620 (+1 skipped), Σ seconds = 103.047 s.
- `/data/commits/<id>.patch` — one unified diff against the pin; each stands alone; ids are opaque
  (e.g. `k7q2`); sample set ships 30 patches + `answers.json` (dev-only: `{"commits": {id: {"failing":
  [numbers], "kind": "code|fixture|multi|comment"}}}`).
- Runtime mounts patches + tests.json only; answers are never visible to the program.

## 2. Decision variables

| Variable | Domain | Meaning |
| --- | --- | --- |
| S(c) ⊆ {0..N−1} | per commit c | selected test numbers |
| W(c) | list of lists over S(c) | worker assignment (a partition of S(c) into ≤8 non-empty parts; empties are dropped by the scorer before counting) |
| w(c) = \|W′(c)\| | 0..8 | non-empty worker count |
| L(c) = Σ_{n∈S(c)} d(n) | ms | total selected load |
| d(n) = round(seconds(n)·1000) | integer ms | duration (VERIFIED: integer arithmetic; "no rounding error can separate two teams") |
| load(w) | ms | Σ d(n) over tests in worker w |

S(c) is chosen by the selection architecture (files 03–07); W(c) and w(c) by the scheduler (file 08);
CPU by the runtime discipline (file 09). F(c) (the failing set) is nature's move — never observed at runtime.

## 3. Official objective (VERIFIED FACT — verbatim semantics from S005)

```
commit_cost(c) = 0                                        if W′(c) is empty
               = max_w load(w) + 2,000 ms · w(c)          otherwise
miss(c)        = 1 if at least one failing test ∉ S(c)    (per-commit; even 10 omitted → one penalty)
simulated      = Σ_c commit_cost(c) + 300,000 ms · Σ_c miss(c)
total          = simulated + CPU_us          # every process, user+sys, start→exit; build NOT charged
score          = middle of 3 run totals, floor((µs+50000)/100000)/10   # all 3 must be VALID; lower wins
```

Tie-breaks: equal scores rank earlier submission first; final counts totals within 1 s of the best as
tied, earliest first. Validity gates (rejection = run invalid, all 3 must pass): JSON shape, exactly two
keys, unknown/repeated commit, unknown/repeated test, >8 non-empty workers, missing commit line,
stdout ≤ 2 MB, UTF-8, no BOM, no NaN/Infinity.

Failure semantics (VERIFIED FACT, S002/kit README): a test fails when pytest reports failure, error or
timeout **or when its file cannot be imported**; a subtest failing fails the whole test; "a change that
only adds a comment is not guaranteed to be harmless"; sqlglot executor tests are labeled with
SKIP_INTEGRATION=0, so they can fail.

## 4. Batch structure — forensics (TECHNICAL INFERENCE, strong arithmetic evidence)

The board states "Baseline to beat: 1614.1 s (Starter: run every test, split across 3 workers)". The
archived kit reproduces the starter exactly: LPT over the full suite on 3 workers → busiest 34,349 ms →
**40.349 s per commit**. P02 logged 30 × 40.349 = 1210.5 vs 1614.1 as conflict C-01 (D-010). P07 resolution:

- **40 × 40.349 = 1613.96 s ≈ 1614.1 s (residual 0.14 s ≈ starter CPU)**. The practice batch is
  **~40 commits**, not 30. Hypothesis **H-B1** (ARCHITECTURE HYPOTHESIS → testable in one practice run:
  E-20 submits an instrumented full-run starter once; `n = round(reported_simulated / 40.349)`).
- Kit README: final "has about one and a half times as many commits" → **final ≈ 60 commits**, and the
  final runtime allowance is 1.5× (4.5 min) — consistent.
- Consequences: all per-batch estimates scale ×40 (practice) / ×60 (final); wall-clock budget per commit
  ≈ 4.5 s (final); a 3-run median with all-runs-valid makes **deterministic, well-under-budget execution a
  hard requirement**, not a nicety (02_SCORING_MATHEMATICS consequence 6).
- UNRESOLVED: exact n cannot be confirmed without one practice submission; H-B1 carries an explicit
  falsification condition (if practice feedback contradicts, recalibrate; C-01 residual hypotheses
  retained: server-CPU-only explanation, batch composition difference).

## 5. The six sub-problems and their dependency structure

| # | Sub-problem | Controlled by | Coupling |
| --- | --- | --- | --- |
| A | Test selection S(c) | selection architecture | dominates via 300 s miss asymmetry and heavy-file inflation |
| B | Test→worker assignment | scheduler | EXACTLY solvable given S(c): durations are known constants |
| C | Worker count w(c) | scheduler | EXACTLY solvable given S(c): evaluate cost(W)=LPT(W)+2W for W=1..8, pick min |
| D | CPU overhead | runtime discipline | couples with everything: charged 1:1 against simulated savings |
| E | Miss-risk minimization | selection architecture | the dominant term; forces conservative structure in A |
| F | Aggregate optimization | strategy layer | earliness (tie-band), calibration refresh, submission policy |

**Independence theorem (TECHNICAL INFERENCE, arithmetic):** given a fixed selected set S with known
durations, sub-problems B and C are solved *exactly* (not heuristically) by computing LPT makespan for
W = 1..8 and taking argmin of makespan + 2W; the assignment is a deterministic function of S. Therefore
the only genuinely hard problem is A (selection), plus D (CPU thrift) as a global constraint. This
decomposition is the structural insight that lets the architecture spend its complexity budget on
selection quality alone. Worker count must NEVER be a constant: cost(W) is convex-ish in W with the
2 s fee shifting the optimum down (w\* ≈ √(L_ms/2000): L=8 s → 2, L=32 s → 4; matches P05 p05_math_check).

## 6. Real-data economics (VERIFIED FACT — computed from archived kit artifacts; script: scripts/p07_math_check.py)

### 6.1 Full-suite floor and the starter

| Split | busiest (s) | cost/commit (s) |
| --- | --- | --- |
| W=1 | 103.0 | 105.0 |
| W=2 | 51.5 | 55.5 |
| W=3 (starter) | 34.349 | **40.349** |
| W=4 | 28.817 (d_max floor) | **36.817** ← suite optimum |
| W=8 | 28.817 | 44.817 (8 workers are WORSE than 4) |

### 6.2 Oracle bounds on the 30 sample commits (dev-only measurement, not a selector)

| Bound | Definition | Total/30 | ×4/3 (40-commit est.) |
| --- | --- | --- | --- |
| Test-level oracle | select exactly the failing tests, optimal W per commit | **94.4 s** | ~125.8 s |
| File-level oracle | select exactly the failing tests' whole files, optimal W | **256.5 s** | ~342.0 s |
| Full suite, best W | everything, W=4 | 1,104.5 s | 1,472.7 s |

**The intra-file precision gap = 162.1 s over 30 commits (~5.4 s/commit), ≈ 216 s over 40 — larger than
the current frontier-to-oracle distance.** This is where a winning architecture is built.

### 6.3 Where the money is (per-commit detail, dev-only)

- 12/30 commits break nothing → oracle cost 0 (9 `code` + 3 `comment` kinds). `fixture` commits (8) break
  exactly 1 optimizer test each (oracle 2.0–3.0 s) but file-oracle costs them 12.61 s each (whole
  test_optimizer.py, W=3) — **~10.6 s × 8 commits = ~85 s lost to file granularity on fixture commits alone**.
- Two heavy `code` commits (2jrq, 3utz, 8 and 37 failures across executor+optimizer test files) cost
  25.45 s even at oracle (W=2) — near their file-oracle 27.45 s: **for broad-impact changes, selection
  precision stops paying; for surgical changes, it pays 5–10×**.
- Heavy-file whole-file selection costs: test_executor.py 25.5 s (W=2), test_parser.py 31.1 s (W=1),
  test_optimizer.py 12.6 s (W=3), test_generator.py 8.8 s (W=1). Any selector that habitually selects a
  heavy file pays these; any selector that habitually selects the monster test #1490 (28.817 s) pays a
  ≥28.8 s floor on that commit.
- 18 tests fail for more than one commit; 51 unique failing tests; 73 total failures — failure sets
  overlap across commits, but **no patch→tests memorization is possible or permitted** (rules; file 12).

### 6.4 Miss economics and CPU budget

- One miss (+300 s) = 8.15 full-suite commits = 23.8 optimizer-file commits. Empty-plan break-even:
  a defensive plan costing C_def is beaten by an empty plan iff P(miss) < C_def/300 (C_def = 36.8 s →
  12.3%; with the 2× safety factor → gate θ0 = 6.15%, H-07). No other probabilities are used anywhere.
- CPU is charged 1:1. If simulated lands at 150–300 s, CPU must stay ≪ that: **hard cap 20 s, target
  ≤10 s** (≈0.17–0.25 s per commit; a Python process reading maps and printing lines does this easily;
  running sqlglot's tests or spawning analysis subprocesses at runtime does NOT).
- Wall-clock: 3 min / 4.5 min per batch; /tmp 64 MB; read-only disk; ≤256 processes; stdout ≤ 2 MB
  (worst-case output: 60 commits × ~1620 numbers ≈ 0.5 MB — safe even for full-suite fallback lines).

## 7. Decision→score interaction matrix (protocol §6 first list)

| Architecture decision | busiest worker | worker fee | miss penalty | CPU | verdict |
| --- | --- | --- | --- | --- | --- |
| Union-of-evidence (BULWARK) selection | ↑ (selects more) | ↑ slightly | ↓↓ (superset of evidence) | ~0 | good trade: extra seconds are cheap vs 300 s |
| Intra-file refinement (L1b/L2/LANCE) | ↓↓ on heavy files | ~ | ↑ risk if unsound | ~ | the differentiator; must be soundness-gated |
| Empty-plan gate (AEGIS) | ↓ to 0 | ↓ to 0 | ↑ risk iff miscalibrated | ~ | worth up to 36.8 s × each truly-no-op commit |
| Exact scheduler (PIVOT) | ↓↓ | ↓ (avoids over-split) | 0 | ~0 | free money; 8 s/commit on full-suite-shaped loads |
| Deep runtime analysis (e.g. live call-graph) | ↓ | ~ | ↓ | ↑↑ | often net-negative: 5 CPU s must buy >5 test s |
| Build-time probed pruning (H-10) | ↓ (better precision) | ~ | ~ | build = free | the right place to spend compute |
| Full-suite fallback | — | — | ↓↓ | ~ | costs 36.8 s/commit; reserve for structurally-risky patches only |

## 8. Frontier calibration (TECHNICAL INFERENCE — assumptions explicit)

Practice frontier 131.5 s (P03/R-014; projected final frontier ≤ ~125 s, R-015 mentions 113.9 s local
claim, unverified). Against the ×4/3-scaled test-oracle ~125.8 s **under the explicit assumption that the
practice batch's commit mix resembles the 30-sample mix**, the frontier is within ~6 s of the floor.
Two readings, both strategy-relevant: (a) leaders play near-oracle with zero misses and low CPU — the
remaining margin is intra-file precision + CPU + tie-band earliness; (b) the practice mix is more
forgiving than the sample set — then absolute headroom is larger but the same three levers decide it.
Either way: **safety (zero misses) is table stakes; intra-file precision and CPU thrift are the race.**
Do not treat these as predictions — E-13 measures our selector's efficiency against the same bounds
on the same replay before any target is set.
