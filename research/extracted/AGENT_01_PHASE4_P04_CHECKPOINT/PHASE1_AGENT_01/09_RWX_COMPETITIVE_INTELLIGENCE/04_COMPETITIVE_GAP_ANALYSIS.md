# 04 — COMPETITIVE GAP ANALYSIS

## 4.1 How far the field has come

| Stage | Score | Improvement over baseline |
|---|---|---|
| Official baseline (starter: every test, 3 workers) | 1614.1 s | — |
| Visible median (n=50) | 174.50 s | **89.19 %** |
| Visible best | 131.5 s | **91.85 %** |
| Oracle floor (select exactly the failing tests) | ≈ 125.8 s (scaled) | **92.21 %** |

**The whole visible field lives in the last 3 % of the available improvement.**
There is no headroom left in "run fewer tests" as a strategy — the field has
already done that. **The headroom is in *which* tests you run**, and it is
nowhere larger than 125.8 s → 131.5 s.

## 4.2 Is the field converged, and are there outliers?

**Converged at the front, with a clear outlier structure.** The top three
(131.5 / 136.1 / 138.1) are 6–7 s clear of the pack; the pack itself is
dense. The "outliers" are the *slow* ones — but note that even the
worst-visible team (184.8 s) is **8.7× better than the baseline**. **The
baseline is not a meaningful comparison any more; the meaningful comparison is
the oracle.**

## 4.3 Are score improvements slowing?

**No — they are running at ≈5 s per hour at the front** (06:49 → 10:30 UTC:
−11.6 to −24.1 s per team in four hours). But the *rate must* slow, because
the floor is ~125.8 s and the leader is at 131.5 s: there are only **5.7 s of
physical room left**. At 5 s/hour the leader reaches the floor in about one
hour of improvement.

**This is the sharpest strategic fact in this dossier:**

> **The leader's remaining headroom is 5.7 s. Ours is 109.7 s (scaled). The
> competition is therefore not symmetric: we have ~19× more to gain than they
> do, and they have ~1 hour of easy gains left before they hit the floor.**

Which means the real contest is:
- **we must close 109.7 s** (twelve commits, three mechanisms, ~4 days of work
  at a normal pace, ~28 h at our pace);
- **they have ~5.7 s** and will likely spend it within the hour;
- **after that, the leader is at the oracle floor**, and *so are we, if we
  succeed* — and then **the 1-second tie band and the submission timestamp
  decide first place.**

⇒ **The tie-break is not a consolation prize. It is the likely deciding
mechanism.** Which is why submitting early is a first-order strategy, not a
nicety — and why the 1-per-hour limit being possibly relaxed (§05) matters
more than it first appears: it is a direct lever on the tie-break.

## 4.4 Performance-target scenarios

Each scenario states what it would require, what evidence supports it, and
what is still hypothetical. **None of these is a proven achievable result.**

| Scenario | Target (scaled, 40 commits) | What must improve | Evidence | Still hypothetical |
|---|---|---|---|---|
| **Baseline-beating** | < 1614.1 s | almost anything | the starter is 1614.1 s; every visible team beats it | nothing — already achieved |
| **Top-50 (visible)** | ≤ 184.8 s | close ~109.7 s of the gap | our measured per-commit accounting | that the gap closes as modelled |
| **Competitive** | ≤ 152 s (visible #5) | close ~109.7 s | " | that our mechanisms reach it |
| **Leading-score matching** | ≤ 131.5 s | close the full gap | " | that the unseen distribution matches the practice one |
| **First-place challenging** | ≤ 130.5 s (1.0 s inside the band) | the full gap **plus** the tie-break | " | that the band engages at all |
| **Exceptional** | ≤ 125.8 s (the oracle floor) | perfect selection on every commit | the oracle is a measured floor | that a real selector can reach it without misses |

**The honest ordering of difficulty.** Closing the gap is the bulk of the work
(109.7 s, three mechanisms, all enumerated). The **last 5.7 s** — getting
*inside* the band — requires either the tie-break (a timestamp, free) or
beating the oracle (impossible: it is a floor). **So the realistic target is
"reach the floor and win the timestamp", and the timestamp is under our
control while the floor is not.**

## 4.5 Competitive gap: our position in one paragraph

We are **outside the published top 50** today (≈235.6 s scaled vs a
worst-visible 184.8 s). The gap is **entirely** the twelve commits, and
**eight of them are commits where the correct answer is to run nothing**. The
three mechanisms that close them are *sound* — they cannot introduce a miss —
and one of them is already implemented and measured (**238.349 → 176.732 s,
still zero misses**). **The competitive gap is fully enumerable, fully
attributable, and the work is bounded.** That is a much better position than
"we are 20 % behind and hoping".
