# P03 — COMPETITIVE INTELLIGENCE AND LEADERBOARD ANALYSIS

**P11 audit status: COMPLETED (original artifacts preserved — timestamped official captures).**
Original outputs preserved at `01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/09_RWX_COMPETITIVE_INTELLIGENCE/`
(executive summary, leaderboard snapshot analysis, complete 225-row score register 33 KB,
score distribution, competitive gap analysis, submission activity) with raw evidence at
`01_OFFICIAL_SOURCES/snapshots/` (standings JSON ×3, page HTML, live/status endpoints,
all-tracks JSON). The earlier "UNVERIFIED / observations not recoverable" state was an
artifact of session compression — **recovered at P11**.

## Consolidated findings (VERIFIED at capture time 2026-11-21T09:41–09:52Z)

1. Population: 225 teams, complete ranking via the official `standings/blast-radius` endpoint
   (page widget truncates to top-50; ordering must be re-derived from `score`, never display).
2. Frontier: best 131.5 s; top-5 131.5/136.1/138.1/144.9/151.5; rank-10 158.0 s; within 5% of
   best: 2 teams.
3. Distribution: median 225.4 s; Q1 187.3 / Q3 482.7; max 4,594.3; 96.9% of the field beats
   the 1,614.1 baseline.
4. Ops signal: fleet-wide 18–20 rejected submissions/hour — output-contract discipline matters
   for everyone.
5. Strategic read (INFERENCE): the frontier is selection-limited (select-all floor ≈ 1,473 s/40
   [KIT] cannot produce a 131.5 s score); differentiators = zero misses, intra-file precision,
   CPU thrift, variance control. The best team operates near the test-oracle estimate
   (~125.8 s/40 + CPU) — the sample-mix assumption is stated in the original analysis.

## Status basis

Deliverables exist with raw, re-checkable evidence and reproducible statistics. The board is
time-varying and practice-only; final behavior (unseen kinds) remains the designed-for
uncertainty (anti-overfit protocol).
