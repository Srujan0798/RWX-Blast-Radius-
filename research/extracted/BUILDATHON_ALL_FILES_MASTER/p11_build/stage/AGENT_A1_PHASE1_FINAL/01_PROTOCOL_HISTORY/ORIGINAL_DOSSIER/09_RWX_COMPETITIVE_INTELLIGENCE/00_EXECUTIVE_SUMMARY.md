# 00 — P03 EXECUTIVE SUMMARY: RWX COMPETITIVE INTELLIGENCE

P03 FILE 00 | AGENT A1 | 2026-11-21 (captures 09:41–09:52Z) | PROTOCOL: P03 v1.0 | Track: RWX — Blast Radius (LOCKED, per D-012; no track-selection discussion)

## Headline

The RWX practice frontier stands at **131.5 s** (team `67`, scored 09:26:55Z) against a baseline of 1,614.1 s — a **91.85% reduction** — across a **complete, publicly fetchable 225-team leaderboard** (discovered dedicated standings endpoint; the page widget shows only the top 50). The frontier changed hands four times in 3.1 h and is still falling. The documented public architecture (pinned-commit coverage maps + AST no-op detection + operand narrowing + runtime probes + 1–8 worker sweep) demonstrably lands 164–216 s; one public repo (shrapnel) is container-verified at **166.3 s / 0 misses** and claims **113.9 s locally** with non-default options — the only public datapoint below today's leader. The identities and methods of the top four teams are UNKNOWN.

## Decisive intelligence (all VERIFIED unless marked)

1. **Full leaderboard is public** at `GET /buildathon/standings/blast-radius` (225 rows: at/rank/team/score). Score register archived; distribution computed on the COMPLETE population: median 225.4, Q1 187.3, top-10 boundary 158.0, 218/225 below baseline, 9 teams within 20% of the best, 11 tied values over 24 teams.
2. **Platform is uncongested**: RWX has 8 dedicated workers, queue 0 at every observation, p50 51.9 s / p95 305 s scoring, 73–84 scored runs/h, 2–5 rejections/h, zero failures. The binding constraint is the **1 submission/hour/team** practice limit, not compute. Roughly 25–30 scored attempts remain available per team before cutoff (~30 h).
3. **Submissions are public GitHub repos pinned to sqlglot `eb11aec`** — a 236-repo census was run; 14 READMEs deep-read; team↔repo↔score↔approach correlations established for 13 identifiable teams (164.5–1,598.4 s). No repo maps to the top four.
4. **Final-evaluation rules matter more than practice rank**: unseen commits (~1.5x, unseen kinds), 5 runs one-at-a-time on an idle machine with middle replacement, deliberate final-entry selection ("the submission you pick, or your best-scoring one"), organizer verification of top results, and a 1-second tie band ranked by earliest submission. One missed failing commit (+300 s) exceeds 2x the current best score.
5. **Scoring economics re-verified 13/13** (archived script re-run): the levers in order are miss avoidance (300 s) ≫ no-break detection (12/30 sample commits cost 0) > selection precision on the 14 heavy tests (76.2% of suite seconds; max 28.817 s) > CPU thrift (1:1 charged; public configs spend 1.4–2.4 s) > worker-count optimization (2 s/worker; busiest-worker makespan only).
6. **P01 data-quality correction**: P01's "best visible 149.7 s" missed ND's 146.3 s row (scored 06:18Z). True frontier sequence: 149.7 → 146.3 → 138.1 → 136.1 → 131.5. Logged in EXECUTION_HISTORY.

## What it takes to outperform the strongest competitors (analysis, not implementation)

- Practice target that matters: **≤ ~125 s** with zero misses, built to survive unseen kinds; the final frontier will be at or below today's 131.5 (trend + shrapnel's published headroom).
- The differentiation over the documented public state (166.3 container-verified) must come from: no-op/no-break short-circuits with proven recall, operand-level narrowing, probe-verified pruning under a strict CPU budget, zero-CPU decision path, and heavy-test floor management.
- Strategy assets beyond code: **submit a defensible score EARLY** (tie band ranks by time), keep improving later, pick the final entry by worst-case robustness (not by practice best), and hold an audit-clean derivation chain (top entries are compared; same-repo rule DQs the later team).

## Red-team core finding

The plan that wins practice is not the plan that wins the final. The final's structure converts the contest into worst-case risk minimization at minimum CPU, submitted early. Full argument: file 11.

## Dashboard (protocol Section 12, condensed)

| Block | State |
| --- | --- |
| LEADERBOARD | 225 teams (complete); best 131.5; top-5: 131.5/136.1/138.1/144.9/151.5; median 225.4; ties 24 teams |
| COMPETITIVE GAP | baseline 1,614.1 → best 131.5 (−91.85%); targets T1–T6 in file 04; final frontier projection ≤ ~125 s |
| SUBMISSION DYNAMICS | 1/h limit; ~20–28 submissions/h observed; queue 0; p50 51.9 s, p95 305 s; 2–5 rejections/h; ~30 h left |
| PUBLIC INTELLIGENCE | 236 repos; dominant documented paradigm = hybrid static+dynamic coverage maps; shrapnel 166.3 (container) / 113.9 (local); leaders anonymous |
| FINAL EVALUATION | unseen commits ~1.5x; 5 idle-machine runs, middle replaces; deliberate entry selection; ≤1 s tie band by earliness; DQ rules; +300 s miss asymmetry |

## Acceptance-criteria mapping (protocol Section 18)

| Criterion | Evidence |
| --- | --- |
| Official RWX leaderboard inspected | files 01, 02; snapshots P03_* |
| Actual accessible team population recorded | 225 complete rows (S018); truncation analysis in file 01 §1–5 |
| Score ordering independently checked | rank field monotonic; display order ≠ score order documented; re-derived rankings |
| Distribution correctly calculated | file 03 (n=225, full stats, coverage disclosure) |
| Operational vs competitive statistics distinguished | file 05 §entity distinctions; ops numbers never mixed with scores |
| Public competitive evidence categorized | file 06 (per-row class), file 07 (A–L map) |
| Score economics independently examined | file 08 + 13/13 verifier re-run |
| Final evaluation risks documented | file 09 |
| Opportunities prioritized | file 10 (11 ranked, each with Phase 2 experiment) |
| Traceability | file 12 (every significant claim → source) |

## File map

00 this summary · 01 leaderboard snapshot · 02 complete score register (CSV, 225 rows) · 03 distribution · 04 gap analysis + targets · 05 submission activity · 06 public competitor intel · 07 approach classification · 08 score economics · 09 final-eval risks · 10 strategic opportunities · 11 red team · 12 source traceability. Evidence snapshots under `01_OFFICIAL_SOURCES/snapshots/P03_*` and `.../competitor_repos/`.

## Limitations

- Leader architectures (top 4) unknown; no claim made about their methods.
- shrapnel's 113.9 s is self-reported and container-unverified; flagged, not trusted.
- Submission-count semantics on the Friday cached board (runs vs attempts) unresolved; treated as activity proxy only.
- Population is live: every number is a timestamped snapshot, not a constant.
