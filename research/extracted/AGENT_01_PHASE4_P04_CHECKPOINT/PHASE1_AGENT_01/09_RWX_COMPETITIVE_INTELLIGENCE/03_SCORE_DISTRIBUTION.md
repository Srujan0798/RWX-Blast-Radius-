# 03 — SCORE DISTRIBUTION

**Population:** the visible RWX sample, **n = 50**, retrieved **2026-11-21 10:30:36 UTC**.
**Coverage disclosure:** the track has **162 teams**; **112 are not publicly listed** (no pagination, no API — `01_LEADERBOARD_SNAPSHOT.md` §1.1). Every statistic below is therefore **a statistic of the visible sample**, and the sample is *not* a random sample of the population — it is the **top 50**, so the true population median is ≥ the visible median and the true population spread is wider. Do not quote these as population statistics.

## 3.1 Order statistics

| Quantity | Value | Team |
|---|---|---|
| Best observed | **131.5 s** | 67 |
| Second-best | 136.1 s | 1212 |
| Third-best | 138.1 s | fortnite pirate token |
| Worst visible | 184.8 s | AT / Solo dodo / Mustikas (three-way tie) |
| Second-worst visible | 184.8 s | — |
| Third-worst visible | 184.8 s | — |
| Median | **174.50 s** | — |
| Mean | 169.60 s | — |
| Standard deviation (sample, n=50) | 13.61 s | — |
| Q1 / Q3 | 161.10 / 179.30 s | — |
| IQR | **18.20 s** | — |
| Range (visible) | 53.3 s | — |

## 3.2 Against the baseline and against the leader

| Measure | Value |
|---|---|
| Official baseline | 1614.1 s |
| Best observed improvement over baseline | **91.85 %** |
| Median observed improvement over baseline | 89.19 % |
| Worst-visible improvement over baseline | 88.55 % |
| Relative gap of the median from the best | **+32.70 %** |
| Relative gap of the worst visible from the best | +40.53 % |
| Teams within 5 % / 10 % / 20 % of the leader | **2 / 3 / 9** of 50 |
| Teams *worse* than the baseline | **0 of 50 visible** |
| Teams beating the baseline | 50 of 50 visible |

**The compression is the story.** The visible field spans only 53.3 s from best
to worst-visible — 3.3 % of the baseline — while the whole baseline is
1614.1 s. Every visible team has already captured ~89–92 % of the available
improvement. **There is no "easy" score left on the board.** The remaining
competition is entirely in the last few percent, which is precisely where
*precision*, not *coverage*, is the differentiator.

## 3.3 Clustering

The largest gaps between consecutive visible scores:

| Gap | From | To | Reading |
|---|---|---|---|
| **6.8 s** | 138.1 (*fortnite pirate token*) | 144.9 (*ND*) | **the podium separates from the pack** |
| **6.6 s** | 144.9 (*ND*) | 151.5 (*Flare*) | the top four separate from the field |
| 4.6 s | 131.5 | 136.1 | inside the podium |
| 3.1 s | 154.9 | 158.0 | the pack's own top |
| 3.0 s | 169.2 | 172.2 | mid-field |

**Reading.** The distribution is **not** a smooth gradient; it has a
**three-team podium (131.5 / 136.1 / 138.1) separated by ~6–7 s from a dense
pack of 46 teams between 144.9 and 184.8.** Two implications:

1. **The first-place contest is between three teams** (or between anyone who
   reaches ≈131 s and them). Everyone else is ~10 % back and, for the prize,
 out of contention.
2. **The field's 46-team pack is itself tightly bunched** (144.9–184.8, IQR
   ~18 s). Those teams are separated by 1–3 s — which is *exactly* the
   magnitude of the 1-second tie band. **For the pack, the tie-break may decide
   dozens of places**, and for us it is worth banking an early timestamp.

## 3.4 Where we would sit today

| | 30-commit local | scaled to the 40-commit practice shape | Rank implied |
|---|---|---|---|
| Our selector (current) | **176.732 s**, 0 misses | ≈ **235.6 s** | **below the worst visible score (184.8 s) → outside the published top 50** |
| Our selector after the twelve commits are closed | ~94.4 s | ≈ **125.9 s** | **ahead of today's leader (131.5 s)** |
| The oracle floor | 94.351 s | ≈ 125.8 s | the physical limit |

**Stated plainly:** today we would not appear on the published board at all.
The gap is not qualitative — it is the **twelve commits** enumerated in
INTEL-007 §3, and the leader is 5.7 s above the floor.

## 3.5 Distribution of the *other* tracks (context)

For contrast, the other boards are much more spread: Shopping Sessions runs
0.36 → 1.4 s visible, and Mech Royale 5.96 → ~4.3. **RWX is the most
compressed field of the three** — consistent with it being the most
algorithmically-determined of the three, and the one where every point of
precision is contested.
