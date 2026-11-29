# 00 — P03 EXECUTIVE SUMMARY (competitive intelligence)

**Protocol:** P03 v1.0 · **Target:** RWX "Blast Radius" · **Seat:** AGENT_01
**Primary snapshot:** 2026-11-21 10:30:36 UTC · **Prior snapshot:** 2026-11-21 06:49 UTC
**Track selection:** FINAL (P03 §1 — not reopened)

## The seven findings that change what we do

**1. The published board is the top 50 of 162 teams, and the full ranking is not
publicly accessible.** There is no pagination and no API: the leaderboard is a
server-rendered page whose embedded payload contains exactly 50 rows per
board. We checked every plausible endpoint (`/api/leaderboard`,
`/buildathon/api/leaderboard`, with and without a track parameter) — all 404.
**Consequence:** every statistic in this dossier is over the **visible sample of
50**, not the population of 162. We can name the visible leader; we cannot
prove the ranking of the other 112 teams.

**2. The rows are ranks, and we verified that independently.** Sorting the 50
RWX rows by score ourselves produces **zero** mismatches against the displayed
`rank` field. The rows are not submission order. (P03 §3.5 — checked, not
assumed.)

**3. The field is far more compressed than the raw spread suggests, and it is
clustering.** Visible scores run 131.5 → 184.8 s; the **median is 174.50 s**
and the IQR is only **18.20 s**. But the **top three are a separate podium**:
131.5, 136.1, 138.1 — then a **6.8 s gap** to 144.9 and a **6.6 s gap** to
151.5. The leader is 2.8 % ahead of #3 and 4.4 % ahead of #5.
**Consequence:** the contest for first place is a **three-team race**, and
every team from #5 down is ~15 % behind the leader and effectively out of the
first-place contest.

**4. The leader moved 149.7 → 131.5 s in four hours, and one team now leads
two boards.** Between 06:49 and 10:30 UTC: *67* −20.3 s, *1212* −24.1 s, *ND*
−18.8 s, *Flare* −15.4 s, *fortnite pirate token* −11.6 s. *67* now leads Blast
Radius (131.5 s), Shopping Sessions (0.36 s) **and** CAD De-ID (760 s).
**Consequence:** a strategy built on a static field is wrong within hours. The
leader's rate is ~5 s/hour, and the oracle floor is ~125.8 s scaled — so the
leader is **closing on the floor, not plateauing above it**.

**5. We are currently OUTSIDE the published top 50, and we know exactly by
how much.** Our selector measures **176.732 s** on the 30 official sample
commits with **zero misses**, which scales to ≈ **235.6 s** on the 40-commit
practice shape. The worst *visible* score is 184.8 s. So we would currently
sit below the entire published board — and the board's worst visible score is
already 12.4× better than the starter baseline.
**Consequence:** the gap is not "tune a bit". The remaining work is **twelve
commits, 82.4 s local / 109.7 s scaled**, and closing them lands at ≈
**125.9 s scaled — ahead of today's leader.**

**6. The platform has ~3× spare capacity and an empty queue, so the
1-submission-per-hour limit is the binding constraint on *our* iteration
count, not the platform's.** From 171 timestamped telemetry samples at 25-second
resolution (09:30–10:30 UTC): **62 worker slots, 32.3 % utilised**;
**queue depth 0 in 170 of 171 samples** (max 1); median busy workers 17
(p95 24, max 31); median queue wait **180 ms**; **zero infrastructure
failures**. The track page says the limit is raised *"if the queue stays
short"* — the queue is empty. **We should assume our submission cadence may be
looser than 1/hour and check it live.**

**7. 3.3–4.5 % of all runs are REJECTED, and rejections are invisible on the
board.** `rejected_1h` has median **16** against `runs_1h` median **420**
(≈3.8 %); `rejected_5m` median 1; `failed_1h` is **always 0**. A rejected
submission never changes your best score — it just consumes the slot.
**Consequence:** our output contract must be bulletproof *before* we spend a
slot. The §04 checklist exists for exactly this.

## The competitive picture in one table

| | value | class |
|---|---|---|
| Teams in the track | **162** | VERIFIED (official page) |
| Rows publicly visible | **50** | VERIFIED |
| Complete ranking established? | **No** — 112 teams are not visible | VERIFIED |
| Visible leader | **131.5 s** (*67*) | VERIFIED (2026-11-21 10:30 UTC) |
| Visible 2nd / 3rd | 136.1 s (*1212*) / 138.1 s (*fortnite pirate token*) | VERIFIED |
| Visible median / mean / IQR | 174.50 / 169.60 / 18.20 s | VERIFIED (visible sample) |
| Best improvement over the 1614.1 s baseline | **91.85 %** | VERIFIED (visible sample) |
| Teams within 5 % / 10 % / 20 % of the leader | 2 / 3 / 9 of 50 | VERIFIED (visible sample) |
| Teams worse than the baseline | **0 of 50 visible** | VERIFIED (visible sample) |
| Our current score (scaled) | ≈ 235.6 s → **outside the visible top 50** | CROSS-VERIFIED (our scorer) |
| Our score after the twelve commits are closed | ≈ **125.9 s → ahead of today's leader** | INFERRED from measured per-commit accounting |
| The oracle floor (scaled) | ≈ 125.8 s | CROSS-VERIFIED |

## The single most important strategic consequence

**The competition is not "who improves most"; it is "who reaches the oracle
first".** The leader is 5.7 s above the floor. The 1-second tie band then
decides between anyone who reaches it. Our path to the floor is enumerated,
measured and sound; the leader's is not observable. **That is the whole
opportunity.**

## What we still cannot know

- The architecture of any competing team. **UNKNOWN.** No competitor's
  repository, write-up or explanation of its approach is publicly available
  (see `06_PUBLIC_COMPETITOR_INTELLIGENCE.md`).
- The complete 162-team ranking, and therefore whether the visible leader is
  the actual leader of the *practice* population.
- The final score distribution — the practice board "carries no prize" and
  the final runs on unseen commits.

## The recommended next four actions

| # | Action | Why | Cost |
|---|---|---|---|
| 1 | **Email the organisers the two compliance questions** (blueprint P12-a) | A3's letter-reading objection is fatal if we lose it; the fallback costs ≈43 s scaled | 30 min |
| 2 | **Branch-coverage rebuild** (Mechanism B) | narrows every commit; closes 4 of the twelve | 65 min + 1 day |
| 3 | **Held-out ground truth** over ≥25 minted mutations | the only number that predicts the final | 3 h |
| 4 | **Build the image and submit candidate #1** | the queue is empty, the cadence may be loose, and the timestamp is a free option | 90 min |
