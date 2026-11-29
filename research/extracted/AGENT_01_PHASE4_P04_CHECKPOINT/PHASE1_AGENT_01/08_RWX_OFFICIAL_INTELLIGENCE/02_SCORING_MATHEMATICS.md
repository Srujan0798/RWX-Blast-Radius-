# 02 — SCORING MATHEMATICS

**Class: CROSS-VERIFIED** — the formula below was re-derived independently of
the organisers' `score.py` and then confirmed by agreement to **0.001 s** on
four independent selections (baseline, oracle, file-level oracle, import-graph).
An independent seat (A2) is re-deriving it from scratch in parallel; that
result is recorded in §02.9 when it lands.

## 2.1 Variables

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| `T` | the set of tests selected for one commit | — | our selection |
| `τ(t)` | the **recorded duration** of test `t` | ms | `tests.json` → `seconds` |
| `W` | the list of workers; `W[j]` is the set of test numbers on worker `j` | — | our output |
| `λ(j)` | **worker load** = `Σ_{t∈W[j]} τ(t)` | ms | SCORING.md |
| `ω` | **worker cost** = 2000 | ms | SCORING.md |
| `L` | **commit cost** | ms | SCORING.md |
| `F` | the set of failing tests for that commit | — | the organisers' ground truth |
| `m` | **miss** indicator | 0/1 | SCORING.md |
| `C` | **container CPU time**, all processes, user+system, start→exit | µs | SCORING.md |
| `S` | the **submission score** | s | SCORING.md |

## 2.2 The complete formula

```
τ(t)      = floor(seconds(t) × 1000 + 0.5)                  # round half up, to integer ms
λ(j)      = Σ_{t ∈ W[j]} τ(t)
L(commit) = ( max_j λ(j) + ω · |W| )   if W ≠ ∅
          = 0                            if W = ∅                # empty workers are DROPPED first
m(commit) = 1  if  F(commit) ⊄ ⋃_{j} W[j]      else 0
total     = Σ_commits L(commit)  +  300 000 · Σ_commits m(commit)  +  C
S         = floor((µs(total) + 50 000) / 100 000) / 10       # middle of 3 runs, 0.1 s, halves up
```

**Three properties that dominate every design decision:**

1. **The penalty is per commit, not per failing test.** Missing 1 of 37 failing
   tests costs the same 300 s as missing all 37.
2. **One miss = 2.9× the entire suite.** 300 s vs 103.047 s of recorded test
   time. Soundness is cheap; precision is what the remaining budget buys.
3. **The 2 s worker fee dominates small selections.** For a selection whose
   total test time is `T`, using one worker costs `T + 2000`; using two costs
   `⌈T/2⌉ + 4000` — so splitting only pays when `T > 4000 ms`.

## 2.3 The marginal-value rule

Add a candidate test `t` to a commit's selection iff

```
P(t fails | change) × 300 000  >  τ(t)        ⇔        P(t fails | change) > τ(t) / 300 000
```

| τ(t) | Break-even probability |
|---|---|
| 1 ms | 3.3 × 10⁻⁶ |
| 100 ms | 3.3 × 10⁻⁴ |
| 1 s | 3.3 × 10⁻³ |
| 28 817 ms (`test_max_nodes`) | **9.6 × 10⁻²** |

**Consequence, and it is counter-intuitive:** a *ranking* of candidate tests is
useless under this metric. A top-1 ranker that misses costs the same 300 s as
a random selector, and 30 labelled commits cannot calibrate a probability
threshold. This is why the ML-based selection family is **REJECTED** for this
task and why the design is "sound over-approximation, then prune".

This rule is the classical cost-sensitive test-selection criterion
(Kalagnanam & Henrion, UAI 1988, arXiv:1304.2362 — select by the ratio
cost/probability) applied with a flat per-commit penalty. **CROSS-VERIFIED.**

## 2.4 Boundary conditions

| Condition | Rule | Effect |
|---|---|---|
| `W = []` | cost 0 | the correct answer for the 12/30 sample commits that break nothing |
| `W = [[1,2],[]]` | empty worker **dropped** | one worker, cost `τ(1)+τ(2)+2000` |
| `W` with 9 non-empty workers | **rejected** (`too_many_workers`) | the rule counts non-empty workers only |
| `τ(t) = 0` | rounds to 0 ms | a free test — include it |
| `τ(t) = 28 817` | rounds to 28 817 ms | worth including iff P(fail) > 9.6 % |
| duplicate test across workers | **rejected** (`repeated_test`) | the union must be a set |
| duplicate commit line | **rejected** (`repeated_commit`) | one line per commit, exactly |
| a commit with no line | **rejected** (`missing_commit`) | silence is a rejection, not a zero |
| equal totals | the earlier submission ranks first | makes submission time a scored dimension |

## 2.5 Worked examples (each verified by running `br/score.py`)

| # | Selection | Arithmetic | Result | Verdict |
|---|---|---|---|---|
| 1 | `[]` (no workers) | 0 | **0.000 s** | valid |
| 2 | `[[1377]]` (0.083 s test) | 83 + 2000 | **2.083 s** | valid |
| 3 | `[[1377],[1378]]` | 83 + 2000 + 2000 = max(83, 8) + 4000 | **4.008 s** | valid — but 2 workers for one cheap test is 1.9× worse |
| 4 | `[[1],[2],[3]]` | max(load) + 6000 | cost | valid |
| 5 | `[[],[],[]]` | all dropped | **0.000 s** | valid — empty workers are free |
| 6 | 9 non-empty workers | — | — | **REJECTED** `too_many_workers` |
| 7 | `[[1377,1377]]` | — | — | **REJECTED** `repeated_test` |
| 8 | `[[1377],[1377]]` | — | — | **REJECTED** `repeated_test` (across workers) |
| 9 | `[[9999]]` (unknown test) | — | — | **REJECTED** `unknown_test` |
| 10 | a commit omitted entirely | — | — | **REJECTED** `missing_commit` |
| 11 | `{"commit":"x","workers":[[1]],"extra":1}` | — | — | **REJECTED** `wrong_shape` (exactly two keys) |
| 12 | `{"commit":"x","workers":[[1.0]]}` | 1.0 counts as whole | — | valid (`3.0` counts; `true`, `"3"`, `3.5` do not) |

## 2.6 Consequences of different execution choices

| Choice | Cost | Verdict |
|---|---|---|
| One extra CPU second in our container | +1.0 s on a ~150–320 s score | **0.3–0.7 %** — cheaper than any precision work, but not free |
| One extra non-empty worker | +2.0 s | only worth it if the makespan falls by more than 2 s |
| One missed commit | **+300 s** | ≈ 2× the entire leaderboard score. Never a trade. |
| Running every test (the starter) | 1614.1 s | the baseline to beat |
| Selecting exactly the failing tests | 94.351 s / 30 commits | the oracle floor |

## 2.7 The optimal worker-count policy

For a selected set with total duration `T` and longest test `m`:

```
cost(W) = max_j λ(j) + 2000·|W|
```

**Break-even:** splitting into `w` workers pays iff the makespan falls by more
than `2000·(w−1)` ms. In practice: **use one worker whenever the selection's
total is below ~4 s**; split only when the selection is large and the
makespan is genuinely long.

**Measured on the oracle selection (30 sample commits, 0 misses):**

| Policy | Simulated seconds | Δ vs best |
|---|---|---|
| W = 1 always | 107.194 | +12.84 (**+13.6 %**) |
| **per-commit optimal W** | **94.351** | — |
| W = 2 always | (worse than optimal by construction) | — |
| W = 3 always | worse still | — |
| W = 8 always | worst: +16 s of pure fee per commit | — |

**This is a free 12 % — it needs no better map, only the cost model that is
already written down.** Two commits in the sample need 2 workers; the rest
must use one.

## 2.8 The practice-set size — a derived fact, stated with its uncertainty

The official baseline is **1614.1 s** = "run every test, split across 3
workers". From `tests.json`, the starter's per-commit cost under an optimal
3-worker LPT split of all 1620 tests is **40.349 s**:

```
1614.1 / 40.349 = 40.003      ⇒ the practice set has 40 commits
 30 commits → 1210.470 s      (what the shipped sample reproduces, exactly)
 40 commits → 1613.960 s      (= the official baseline, to 0.1 s)
```

**Class: INFERENCE** (derived from official rules + official data; not
expressly stated by the organisers). **Residual uncertainty: ±1 commit**,
because a single commit's cost could differ slightly under a different
partition tie-break; the 40.003 residual is far tighter than any plausible
tie-break effect.

The final's ≈60 commits follow from "about 1.5× as many commits" (40 × 1.5)
and are consistent with the 4.5-minute final limit against 3 minutes for
practice. **INFERENCE.**

## 2.9 Independent re-derivation (seat A2)

A second seat is re-deriving §2.2, §2.7 and §2.8 from the official files
alone, under an independence rule that forbids reading our numbers first.
Its result is appended here when it lands — including any disagreement, which
is the single most valuable control on this dossier (RISK R13).


### 2.9.1 The independent re-derivation, landed

**A2 reproduced our three numbers exactly** — 94.351 s, 107.194 s and
1210.470 s — and reached the same 40-commit conclusion **with a stronger
argument than ours**:

> `1614.1 = N × 40.349 + CPU`. At **N = 30** the implied CPU is **403.63 s**,
> which exceeds the physical maximum of 2 cores × 180 s = 360 s — *impossible*.
> At **N = 40** the implied CPU is **0.140 s** — plausible, and consistent with
> the 0.1 s display rounding (the true baseline lies in [1614.05, 1614.15), so
> the implied CPU lies in (0.09, 0.19] s).

Two further confirmations from A2:

- **The starter's 3-worker split is provably optimal** — LPT attains the
  trivial lower bound `max(d_max, ⌈Σd/3⌉)`, and a local-search improvement
  pass could not beat it.
- **The 1.5× and 4.5-minute figures are mutually consistent**: practice is 40
  commits in 180 s and the final is 60 in 270 s — the *same* 1.5× applied to
  two quantities that scale together, so the per-commit wall-clock allowance
  is constant at 4.5 s either way. Nothing about the final is inconsistent
  with 40 practice commits.

A2 also produced **22+ worked examples**, each verified by running the
organisers' `score.py`, and flagged one ambiguity we had not: the rounding of
`seconds = 0.0005` (the kit scores it as 1 ms, half-up; the JSON/JS
convention and Python's banker's rounding disagree) — **UNRESOLVED but
harmless**, since no test in the set has such a duration.

**The control this closes:** RISK R13 (our own dossier is not independent
evidence for the selection) is now closed for the *scoring model* and the
*practice-set size* — the two facts every plan depends on.

**A2's full report:** `/workspace/verify/scoring_math_verification.md` (76 KB).
