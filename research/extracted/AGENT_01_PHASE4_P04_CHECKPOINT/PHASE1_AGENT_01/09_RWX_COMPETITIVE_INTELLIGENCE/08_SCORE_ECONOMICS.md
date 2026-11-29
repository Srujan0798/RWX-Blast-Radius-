# 08 — SCORE ECONOMICS

**The equation, reconstructed** (SCORING.md, independently re-derived by seat A2 and cross-verified against the organisers' own `score.py` to 0.001 s on four selections):

```
τ(t)      = round(seconds(t) × 1000)                       # integer milliseconds
λ(j)      = Σ_{t ∈ W[j]} τ(t)                              # worker load
L(c)      = max_j λ(j) + 2000 × |W|          if W ≠ ∅      # commit cost
          = 0                                if W = ∅      # empty workers are FREE
m(c)      = 1 if F(c) ⊄ ⋃ W[j] else 0                     # miss indicator
TOTAL     = Σ_c L(c) + 300 000 × Σ_c m(c) + C             # C = container CPU seconds
SCORE     = middle of 3 runs, floor((µs + 50 000)/100 000)/10
```

## 8.1 The four terms and their weights

| Term | Magnitude on the practice shape | Who controls it |
|---|---|---|
| **Worker fee** (2000 ms × non-empty workers) | 2 s per commit per worker — with 40 commits and one worker each, **80 s of pure fee** | us (the partition) |
| **Test time** (busiest worker's recorded seconds) | 40–110 s depending on precision | us (the selection) |
| **Miss penalty** (300 000 ms per commit) | **300 s** — one miss ≈ 2.3× the entire leaderboard score | us (the soundness) |
| **CPU seconds** (our container) | ~1–5 s | us (the implementation) |

**The optimisation is not "run fewer tests". It is "run the right tests, and
never miss".**

## 8.2 Why blindly increasing the worker count does not help

The fee is per **non-empty** worker and the makespan is the **busiest**
worker. So:

```
cost(W) = makespan(W) + 2000·|W|
```

Splitting only pays when the makespan falls by more than 2000 ms per extra
worker. Measured on the oracle selection over the 30 sample commits:

| Policy | Simulated seconds | Δ vs optimal |
|---|---|---|
| **per-commit optimal W** | **94.351** | — |
| W = 1 always | 107.194 | **+12.84 s (+13.6 %)** |
| W = 2 always | worse | — |
| W = 3 always (the starter) | worse | — |
| W = 8 always | worse still: **+16 s of pure fee per commit** | ≈ +40 % |

**And the direction of the error is asymmetric**: the starter's W=3 split is
**provably optimal for running the whole suite** (A2: LPT attains the trivial
lower bound `max(d_max, ⌈Σd/3⌉)`), so the starter's 1614.1 s is not a
sloppy baseline — it is the best possible way to run *everything*. Our gain
must come from running *less*, and from running the right *subset*.

**Break-even, stated for the team:** if a commit's selected set totals `T`
milliseconds, splitting into `w` workers pays iff `T ≳ 4000·(w−1)` ms. Below
~4 s of selected test time, **one worker is optimal**, and that is most of
our commits.

## 8.3 Why simply selecting fewer tests can be catastrophic

The marginal-value rule:

```
include t  ⟺  P(t fails | change) × 300 000 ms  >  τ(t)
```

| τ(t) | Break-even probability |
|---|---|
| 1 ms | 3.3 × 10⁻⁶ |
| 100 ms | 3.3 × 10⁻⁴ |
| 1 s | 3.3 × 10⁻³ |
| 28.817 s (`test_max_nodes`) | **9.6 × 10⁻²** |

**The asymmetry is 300 s against at most 28.8 s.** A selection that is too
small by *one* test can cost 300 s; a selection that is too large by *every*
test in the suite costs 103 s of test time plus 40 s of worker fee. **Even a
catastrophically over-selecting selector scores better than one that misses
once** — 1614 s vs 300 s. That is why our insurance ladder escalates to
"everything" on low-confidence commits, and why the marginal-value rule is
the correct frame rather than "minimise tests".

**This is also the formal reason the ML-based selection family is REJECTED
for this task**: a ranking cannot exploit an asymmetric flat penalty, because
a top-1 ranker that misses costs exactly as much as a random selector.

## 8.4 The theoretical opportunities the scoring function exposes

| # | Opportunity | Exploitable? | Status |
|---|---|---|---|
| **O1** | **Empty selection is free** — `"workers": []` costs 0, not 2000 | **yes** | 12 of 30 sample commits break nothing; the oracle gets 0 for all of them |
| **O2** | **Per-commit optimal W** | **yes** | **implemented** — worth 12.8 s on the sample |
| **O3** | **Behaviour-preserving edits need no test at all** | **yes** | **implemented (Mechanism A)** — `x is None` ≡ `x == None`; `x is EnumMember` ≡ `x == EnumMember` ⇒ `[]`. Worth 61.6 s on the sample |
| **O4** | **A condition change can only affect a test that takes that branch** | **yes, with branch coverage** | **NOT YET** — Mechanism B, one 40-minute rebuild |
| **O5** | **A constant's value can only affect a test that observes it** | **yes** | **NOT YET** — Mechanism C, def-use + reachability |
| **O6** | **CPU seconds are scored, so a lookup beats a computation** | **yes** | **implemented** — per-file lazy map + precomputed model: 6.2 s → 1.8 s |
| **O7** | **A test whose file cannot be imported fails wholesale** | **risk, not opportunity** | handled: the patched file is parsed at run time and the selection escalates |
| **O8** | **The 1-second tie band rewards an early submission** | **yes** | blueprint P12 / D7 |

**The sum of O1–O6 is the oracle floor of ≈125.8 s scaled. Every one of them
is a *sound* reduction, not a gamble.**

## 8.5 The economics of a *miss*, one last time

One miss = **+300 s**. Our current score is **176.7 s** (30 commits) → scaled
235.6 s. A single miss would put us at **535.6 s scaled** — worse than every
team on the board including the worst visible one (184.8 s).

**Therefore the risk posture is asymmetric and unambiguous:**
*never trade recall for speed*, and spend the insurance budget (seconds)
wherever the analysis is weak. The 300 s is not a cost we can amortise; it is
a disqualification.
