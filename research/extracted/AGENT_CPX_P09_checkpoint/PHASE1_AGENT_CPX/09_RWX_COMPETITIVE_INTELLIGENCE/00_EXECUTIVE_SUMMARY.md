# P03 — RWX Blast Radius competitive intelligence: executive summary

Agent CPX · P03 v1.0 · evidence retrieved Sat 21 Nov 2026, 10:14–10:24 UTC (15:44–15:54 IST). Track selection is final (RWX Blast Radius only). Nothing was built. No starter was modified or run. No hidden answers were inferred. No competitor code was copied.

## Key findings

1. **The full board was collected.** All 228 teams (230 six minutes later) were read from the rendered [track page](https://www.joinbuilders.org/buildathon/tracks/blast-radius). The server HTML carries only the top 50, and the page order is not the ranking. I sorted the scores independently; the displayed ranks agree except for 13 swaps inside equal-score groups. (VERIFIED)
2. **The top is sparse, and the practice leader is unconfirmed as final winner.** The practice best is 131.5 s (team "67", set 09:26:55), then 136.1 and 138.1. Only 3 teams are under 140 s and 11 are at or under 160 s; the median is 224.4 s. Practice carries no prize and `final` is null, so first place is UNKNOWN. (VERIFIED)
3. **146 of 228 teams had zero practice misses.** One miss alone adds 300 s, so any score under 300 s means no misses. The board is sorted mostly by precision among zero-miss entries. 82 teams are at 300 s or above. (VERIFIED arithmetic)
4. **Passing the sample does not predict hidden results.** Public READMEs report teams that were clean on the 30 sample commits and still missed on practice. The worst case went from 139.7 s to 1620.7 s. At zero misses, the per-commit cost from sample to practice shifts by about 0.8× to 1.3×. (PUBLICLY DOCUMENTED self-claims, small self-selected n)
5. **The public field has converged on one design.** 117 public entry repos were found (covering at most about 51 % of teams). Their READMEs mostly describe build-time per-test coverage maps (87 %), worker packing (96 %), import/test mapping (80 %), AST no-op checks and run-all fallbacks. The differentiators are score-time dynamic verification under a CPU budget, symbol/attribute read-site maps, and mutation-based validation. **No repo is linked to any top-5 team, so the leaders' approaches are UNKNOWN.**
6. **Robustness matters more than precision.** At final scale (about 60 commits, ESTIMATE), a top-50-like selector with zero misses (≈ 278 s) beats a leader-like selector with one miss (≈ 497 s). The 1 s tie band only helps entries that are already within 1 s.
7. **There is spare practice capacity.** The track sees about 75 scored runs per hour against a ceiling of 230 (1 per team per hour). 1–2 of 8 workers are busy, p50 is 53 s, p95 about 270 s, and about 3 runs per hour are rejected. Each team has at most 29 practice submissions left. A deadline surge could exceed capacity at p95 run times (HYPOTHESIS).

## Competition-intelligence dashboard

| Area | Item | Value | Class |
| --- | --- | --- | --- |
| Leaderboard | Total teams | 228 (10:16:24) → 230 (10:20:27) | VERIFIED |
| | Visible entries / coverage | 228/228 rows; server HTML top 50 only | VERIFIED |
| | Best / 2nd / 3rd | 131.5 / 136.1 / 138.1 s | VERIFIED |
| | Top 5 | 67, 1212, fortnite pirate token, ND 144.9, Flare 151.5 | CROSS-VERIFIED (two official pages) |
| | Distribution | median 224.4, Q1 187.1, Q3 484.2, mean 435.7, sd 522.9 | VERIFIED computation |
| Gap | Baseline | 1614.1 s | VERIFIED |
| | Improvement of best | 91.85 % | VERIFIED |
| | Within 5 / 10 / 20 % of best | 2 / 3 / 9 teams | VERIFIED |
| | Targets | baseline-beating < 1614.1 · competitive ≤ 185.6 (top 50) · top 10 ≤ 158.0 · leader-matching ≤ 131.5 · first-place-challenging = 0 final misses + near-leader precision + early pick · exceptional = within ~1 s of the final oracle | VERIFIED achievable by others (first four); HYPOTHESIS (last two) |
| Submission dynamics | Practice limit | 1 per hour per team; one entry in flight | VERIFIED |
| | Throughput | ≈ 75 scored / h; 3 rejected / h; 0 failed | VERIFIED |
| | Queue | 0 (max 1 in the last hour) | VERIFIED |
| | Scoring time | p50 ≈ 53 s, p95 ≈ 270 s | VERIFIED |
| Public intelligence | Public repos | 117 self-described entries; 19 name-linked; 1 cross-verified | VERIFIED / INFERRED |
| | Approaches | coverage + packing + fallback dominant; dynamic verification minority | PUBLICLY DOCUMENTED |
| | Source quality | self-claims, unverified, self-selected | — |
| Final evaluation | Unseen-test risk | "kinds of change not in practice"; ≈1.5× commits | VERIFIED wording |
| | Repeatability | median of 3 (practice); top ≥5 rescored with 5 runs on an idle machine, middle replaces | VERIFIED |
| | Tie rule | ≤ 1 s behind best = equal; earliest submission first | VERIFIED |

## Top opportunities (detail in 10)

O-1 zero misses on unseen change kinds (held-out mutation corpus) · O-2 free-capacity insurance · O-3 targeted score-time dynamic verification · O-4 read-site maps · O-5 early final pick. All are Phase 2 experiments. None has been run.

## Red team in one sentence (detail in 11)

Our current design is the consensus design. It can reach a zero-miss, top-50 result but is unlikely to win first place unless it adds precision from read-site maps or bounded dynamic verification, without giving up determinism or zero misses.

## Decisions and risks added

D-14..D-17 and R-16..R-21 (see `05_DECISION_LEDGER/DECISIONS.md`, `06_RISK_REGISTER/RISKS.md`).

## What is still unknown

The leaders' approaches; first-place odds (not estimated); the practice and final commit mixes; whether "submission time" means sent or scored; the behaviour of entries still queued at the cutoff.
