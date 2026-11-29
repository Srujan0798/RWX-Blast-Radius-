# 08 — Final Evaluation and Unseen-Test Analysis

## 8.1 Official final procedure (VERIFIED FACT, S-002, about 10:02 UTC on 2026-11-21)
1. At the cutoff (Sun 22 Nov 2026 16:00 UTC = 21:30 IST), each team's **chosen commit** ("your best, unless you pick another") is scored on **unseen commits, including kinds of change not in practice**.
2. The final batch has about 1.5× as many commits as practice, with a 4.5 min wall limit (S-004).
3. **At least the top 5** entries are scored again on the same commits, **5 runs each instead of 3, one at a time on one idle machine**; that middle total replaces their first score.
4. Ties: "a score at most 1 second behind the best counts as equal to it: those entries rank by when each was submitted, earliest first, and the rest are ranked the same way, starting from the best of them." First place wins.
5. Only the final counts; the practice board carries no prize.
6. The repository must remain public with every submitted commit; an entry that cannot be fetched or restored "scores nothing". Images are rebuilt from nothing after the cutoff.

## 8.2 Live practice board (VERIFIED FACT, raw; S-002 fetched uncached at about 10:02 UTC)
228 teams. Rows are listed alphabetically, each prefixed by its rank. Baseline 1614.1 s. Top 10 by rank prefix:

| Rank | Team | Score (s) |
| --- | --- | --- |
| 1 | 67 | 131.5 |
| 2 | 1212 | 136.1 |
| 3 | fortnite pirate token | 138.1 |
| 4 | ND | 144.9 (was 146.3 at 09:37 UTC) |
| 5 | Flare | 151.5 |
| 6 | azing | 151.8 |
| 7 | Slightly Desaturated Orange | 152.2 |
| 8 | SophiaOmri | 153.7 |
| 9 | today is yesterday's tomorrow | 154.9 |
| 10 | Steve WK | 158.0 |

Status page at 10:00 UTC (S-018): RWX 1 of 8 scoring workers busy, run p50 54 s, p95 4 m 25 s, 75 scored and 2 rejected in the last hour, queue 0.

**Interpretation guard:** the board ranks practice totals on about 40 commits. It does not show miss counts and says nothing about the final ranking. Practice ≠ final (P01 R-08).

## 8.3 Estimated floor (INFERENCE / ESTIMATE, not a fact)
- Sample oracle (exact failing set per commit, optimally packed): 94.351 s over 30 commits ≈ 3.15 s per commit (computed pre-P01 from sample answers; IR-010).
- If practice resembles the sample: 40 × 3.15 ≈ 126 s plus CPU. The leader at 131.5 s would then be within ~5 s of the oracle with no practice misses. That is an **ESTIMATE**: the practice mix is hidden.
- Final (≈ 60 commits) oracle by the same estimate ≈ 189 s. One miss (300 s) would put any entry far behind a zero-miss entry.

## 8.4 Overfitting risks (INFERENCE)

| Risk | Mechanism | Mitigation |
| --- | --- | --- |
| O-1: change-kind shift | final includes kinds absent from practice; selectors tuned to 4 sample kinds (code/fixture/multi/comment) break on renames, deletions, test-file or setup edits | conservative fallbacks per 03 §3.2; synthetic corpus of new kinds for **evaluation** only |
| O-2: tuning to practice feedback | hourly submissions report misses; teams tweak until practice misses = 0 | feedback is ~40 commits with no "which"; treat practice misses as a lower bound on final misses |
| O-3: threshold overfit | global thresholds tuned to 30 samples | few parameters; hold-out corpus; prefer recall-safe settings |
| O-4: CPU variance | final top-5 rescored on an idle machine, 5 runs; CPU differences < 1 s are inside the tie band | keep CPU low and deterministic; no time-budget logic |
| O-5: tie-band timing | inside the 1 s band, earlier submission wins | submit the final-candidate commit as early as possible; later improvements under 1 s cannot win the tie |
| O-6: rebuild drift | final rebuilds from nothing | pin everything (base digest, lockfile, sqlglot hash); no `latest` tags; no build-time test runs whose results could vary |

## 8.5 Strategic conclusion (INFERENCE)
The decisive property for the final is **zero misses on unseen kinds of change**, then near-oracle cost, then CPU. The tie rule (≤ 1 s → earliest submission) means a precise final commit submitted early can beat a slightly better one submitted later. The chosen commit must be set explicitly if the best practice score comes from a riskier, more aggressive selector.
