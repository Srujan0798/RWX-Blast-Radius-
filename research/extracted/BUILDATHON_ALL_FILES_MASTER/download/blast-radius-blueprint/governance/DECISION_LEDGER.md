# DECISION_LEDGER — RWX Blast Radius Sprint

Format: ID / date-time (IST) / decision / rationale / evidence / revisit trigger. Decisions are immutable; supersession requires a new entry.

## D-0001 — Track lock: RWX Blast Radius

- **Date:** 2026-11-21 12:40 IST
- **Decision:** Enter only the RWX Blast Radius track; Machina CAD De-ID already excluded; Databricks Shopping Sessions and Builders Mech Royale are parked as non-primary.
- **Rationale:** (1) User directive ("blasters only, as you recommend"); (2) independent evidence from verified official pages: deterministic scored metric with ~10x demonstrated headroom (baseline 1614.1 s vs 160.2 s best ordinary entry), starter kit with ground truth + local scorer enabling offline measurable iteration, build-time map allowance matching a precomputed-map architecture; (3) hardware fit: 2 cores / 4 GB runtime is fully replicable in a linux/amd64 container on the team's M4 Pro, unlike Shopping Sessions' 8 vCPU / 24 GB; (4) alignment with the seven-mode protocol (graphs, research integration, harness) is direct rather than decorative.
- **Evidence:** official track page + buildathon page retrieved 2026-11-21 07:04 UTC (blueprint Sections 2-3).
- **Revisit trigger:** G1 NO-GO (scorer parity fails) — fallback stays on this track (improve provided selector); track switching after T0+6h is rejected as schedule-infeasible.

## D-0002 — Architecture: H3 Tiered Budgeted Selector (provisional until G1)

- **Date:** 2026-11-21 12:40 IST
- **Decision:** Build H3 = T1 coverage-delta core + T2 static closure + T3 safety rules + budget capper + LPT balancer with k* = round(sqrt(T/2)). H1 (pure static) and H2 (pure coverage) are retained as ablations, not shipped alone.
- **Rationale:** Break-even analysis (blueprint Section 4) shows lean selections tolerate 13-15% per-commit miss rates; T2/T3 spend a fraction of the savings to push the miss rate toward zero on unseen change types. Learned/ML selectors rejected (insufficient training signal; anti-memorization boundary risk).
- **Evidence:** verified baseline arithmetic; Ekstazi/STARTS literature fit (R-001/R-002).
- **Revisit trigger:** E3 or E4 acceptance failure; council memo #1 objections.

## D-0003 — Sprint schedule and submission cadence

- **Date:** 2026-11-21 12:40 IST
- **Decision:** Six phases, gates at T0+2h (G0), +6h (G1 GO/NO-GO), +22h (G2), +28h (G3 freeze); submit at least once per hour from Phase 0; final candidate locked by Sun 19:30 IST, cutoff 21:30 IST.
- **Rationale:** Rejected submissions never change the best score and tie-breaking favors earlier submissions — hourly submission is free insurance; the freeze prevents late fragility.
- **Evidence:** verified submission rules; leaderboard field analysis (Section 3).
- **Revisit trigger:** boss-protocol slot B3 material (timeline reconciliation per blueprint Section 12).

## Compliance policy (binding on all later decisions)

1. Verified official rules are facts, not options; conflicts are resolved in the order: verified rules > correctness-first > speed > convenience.
2. Global hyperparameters only; any design requiring "commit X resembles practice commit Y" reasoning is rejected by default (anti-memorization).
3. Dev-time AI infrastructure never ships; the submission is Dockerfile + deterministic selector + committed maps (Mode 7).
4. Every gate call and boss-protocol merge appends a D-00xx entry here.

## Open slot

- D-0004 — reserved for boss-protocol integration (slot B1/B2/B3 material).
