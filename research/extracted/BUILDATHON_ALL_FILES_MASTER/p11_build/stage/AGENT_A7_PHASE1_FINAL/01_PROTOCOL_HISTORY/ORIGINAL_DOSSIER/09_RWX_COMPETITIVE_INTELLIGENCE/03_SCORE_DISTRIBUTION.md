# 03 — SCORE DISTRIBUTION (COMPLETE POPULATION, n=225)

P03 FILE 03 | AGENT A1 | 2026-11-21 | Source: S018 full standings poll t3 (~09:52Z) | Class: VERIFIED

## Coverage disclosure

Statistics below are computed on the **complete accessible population** (225 rows = full public board via the standings endpoint), not a sample. The population is itself a live subset of ~1,658 registered teams fleet-wide (S019 totals) — 225 of them have a scored RWX practice submission. Every figure can be regenerated from `02_COMPLETE_SCORE_REGISTER.csv` / snapshot JSON.

## Descriptive statistics (lower is better; baseline 1,614.1 s)

| Statistic | Value |
| --- | --- |
| n | 225 |
| Best (min) | **131.5** |
| 2nd / 3rd / 4th / 5th | 136.1 / 138.1 / 144.9 / 151.5 |
| Top-10 boundary | 158.0 |
| Top-20 boundary | 173.1 |
| Top-50 boundary | 186.0 |
| Mean | 435.54 (heavily tail-inflated) |
| Median | 225.4 |
| Std dev | 521.19 (sample) |
| Q1 / Q3 | 187.3 / 482.7 |
| IQR | 295.4 |
| Max (worst) | 4,594.3 |
| Best vs baseline | **91.85% improvement** (12.3x faster) |

## Frequency bands

| Band (s) | Teams | % |
| --- | --- | --- |
| < 150 | 4 | 1.8% |
| 150–160 | 6 | 2.7% |
| 160–170 | 7 | 3.1% |
| 170–180 | 19 | 8.4% |
| 180–190 | 25 | 11.1% |
| 190–200 | 15 | 6.7% |
| 200–220 | 29 | 12.9% |
| 220–250 | 19 | 8.4% |
| 250–300 | 20 | 8.9% |
| 300–400 | 15 | 6.7% |
| 400–600 | 28 | 12.4% |
| 600–1000 | 17 | 7.6% |
| 1000–1615 | 15 | 6.7% |
| 1615–3000 (worse than baseline) | 4 | 1.8% |
| > 3000 | 2 | 0.9% |

## Structure readings (INFERRED from VERIFIED data)

1. **Frontier is thin and separated.** 2 teams within 5% of the best, 9 within 20%. The top-3 cluster (131.5–138.1) is 6.6 s wide; the next gap (138.1→144.9) is 6.8 s of clear air. The frontier is NOT a dense crowd — a genuinely better solution immediately separates.
2. **The pack is at ~175–190 s.** Median of the top-50 = 175.05; Q1 = 187.3. This is where the documented public architecture (coverage maps + statement rules + worker search) lands. Getting into the top 50 requires ~186 s; into the top 20 requires ~173 s.
3. **A long failing tail.** 6 teams are ABOVE baseline and the worst is 4,594.3 s (2.8x baseline) — consistent with one or more 300 s miss penalties landing on top of a full-suite run (e.g., a selector that skips tests AND misses, or runtime timeouts during scoring). Miss penalties, not slowness alone, produce the extreme tail.
4. **Massive spread between median (225) and best (131.5).** The typical team is 71% behind the leader. The competition is an optimization race, not a "beat the baseline" race.
5. **Ties exist and matter.** 11 tied score values involve 24 teams (e.g., 174.5 x2, 184.8 x3, 185.6 x2, 1472.8 x3). Under the tie rule (earlier submission first), the earliest team in each tied group currently holds the better effective rank — e.g., at 184.8, `AT` (submitted 03:37) outranks the later arrivals.

## Mobility: 07:29Z snapshot vs ~09:52Z (2.4 h)

P01 data-quality note: the P01 snapshot (S002) reported "best visible 149.7 s". The full standings data now on record shows ND scored 146.3 s at 06:18:01Z — i.e., the true best at P01 capture time was 146.3 s and the P01 text extraction missed ND's row (extraction gap, logged in EXECUTION_HISTORY ENTRY 020). The table below uses verified endpoint values.

| Team | 07:29Z era | ~09:52Z | Δ |
| --- | --- | --- | --- |
| fortnite pirate token | 149.7 | 138.1 (r3) | −11.6 |
| ND | 146.3 (then best) | 144.9 (r4) | −1.4 |
| 1212 | 160.2 | 136.1 (r2) | −24.1 |
| Flare | 166.9 | 151.5 (r5) | −15.4 |
| Slightly Desaturated Orange | 166.9 | 152.2 (r7) | −14.7 |
| VibDiv | 165.3 | 160.4 (r11) | −4.9 |
| Undertaker | 168.2 | 164.5 (r14) | −3.7 |
| SophiaOmri | 153.7 | 153.7 (r8) | 0 |
| JstD / Anthony Teti / @GMUNVIS / 5-hour limit reached | 172.5 / 175.5 / 185.6 / 210.5 | unchanged | 0 |

Reading: the frontier is still IMPROVING (new best 131.5 appeared 09:26Z during our session); mid-pack teams are actively descending; a static snapshot underestimates the final frontier. The 07:29Z leader's score (146.3) would now rank only 4th-equal territory. **Plan against a moving frontier, not against 131.5.**
