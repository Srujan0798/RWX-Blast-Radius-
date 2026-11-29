# INTEL-002 — The scoring model, and the discovery that the practice set is 40 commits

**Class:** EXPERIMENTALLY VALIDATED
**Seats:** AGENT_01 (author)
**Sources:** SRC-002, SRC-006, SRC-007

## The cost model, exactly

From `SCORING.md` (verbatim arithmetic, integer milliseconds):

```
duration(test)      = round(seconds * 1000)
worker load         = sum of its tests' durations
commit cost         = max(load over NON-EMPTY workers) + 2000 x (non-empty workers)
                     (no workers -> cost 0)
miss                = at least one failing test not selected -> +300 000 ms
total               = sum(commit costs) + 300 000 x misses + container CPU seconds
submission score    = middle of 3 runs, floor((us + 50000)/100000)/10
```

Three consequences that drive the entire architecture:

1. **The penalty is per commit, not per test.** Missing 1 of 37 failing tests
   costs the same 300 s as missing all 37. ⇒ *one wrong decision voids a
   whole commit.*
2. **One miss costs 2.9× the entire suite** (300 s vs 103.047 s of recorded
   test time). ⇒ soundness is cheap; precision is the thing you buy with the
   remaining budget.
3. **The worker fee is 2 s per non-empty worker** and dominates small
   selections. ⇒ for most commits, one worker is optimal; split only when the
   makespan reduction exceeds 2 s.

## The marginal-value rule

Include a candidate test `t` iff

```
P(t fails) x 300 000 ms  >  d_t        <=>        P(t fails) > d_t / 300 000
```

For a 1 ms test the threshold is 3.3·10⁻⁶; for the 28.8 s `test_max_nodes` it
is 9.6·10⁻². This is the classical cost-sensitive test-selection rule
(Kalagnanam & Henrion, UAI 1988 — SRC-019), applied with a flat per-commit
penalty. **Consequence:** a *ranking* is useless here — a top-1 ranker that
misses costs the same 300 s as a random selector. Only a calibrated
threshold helps, and 30 labelled commits cannot calibrate one. This is why
the ML-based selection family is rejected on principle.

## Discovery — the practice set has 40 commits, not 30

The starter ships **30** sample commits. The official baseline is **1614.1 s**
("run every test, split across 3 workers").

From the official `tests.json`, the starter's per-commit cost under a
3-worker longest-processing-time split of all 1620 tests is **40.349 s**.

```
1614.1 / 40.349 = 40.003 commits          <- the practice set is 40 commits
  30 commits  -> 1210.470 s   (what the shipped sample reproduces)
  40 commits  -> 1613.960 s   (= the official baseline, to 0.1 s)
```

The final then has ≈**60** commits (40 × 1.5), consistent with the track
page's "about 1.5× as many commits" and its 4.5-minute final limit against
3 minutes for practice.

**Why this matters:** every score must be read per-commit. The leader's
149.7 s is **3.74 s/commit**; the oracle's ≈125.8 s is **3.15 s/commit**. All
headroom claims in this dossier are quoted on the 40-commit scale, and the
30-commit local figures are scaled by 30/40 with the assumption declared
(ASSUMPTION: the practice distribution matches the sample's).

## The other rules that bind

- **Empty workers are dropped before anything is counted** — so `"workers":[]`
  is free, and `[[1,2],[]]` is one worker.
- **The final tie rule is worth a strategy**: *"a score at most 1 second behind
  the best counts as equal to it: those entries rank by when each was
  submitted, earliest first."* On a ~200–320 s final score, 1.0 s is 0.3–0.5 %.
  **A submission timestamp is therefore a free, compounding asset**, and the
  correct policy is to bank a credible candidate early and keep improving.
- **CPU seconds are added to the score** — so the runtime must be a map
  lookup, not a computation.
