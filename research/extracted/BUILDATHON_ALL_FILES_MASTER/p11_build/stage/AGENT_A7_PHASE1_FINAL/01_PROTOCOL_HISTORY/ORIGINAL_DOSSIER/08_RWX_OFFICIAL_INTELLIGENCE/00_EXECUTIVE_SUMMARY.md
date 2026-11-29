# 00 — P02 (v2.0) EXECUTIVE SUMMARY — RWX BLAST RADIUS, LOCKED TRACK

P02 FILE 00 | AGENT A1 | 2026-11-21 | PROTOCOL: P02 VERSION 2.0 (track-locked revision)

## Scope change handled

P02 v2.0 supersedes P02 v1.0: track selection is FINAL (RWX Blast Radius only).
Consequences recorded as D-012: alternative-track investigation closed; the prior
08_OFFICIAL_COMPETITION_INTELLIGENCE/ directory (three-track intelligence, produced under
v1.0) is PRESERVED as historical record and decision-support evidence — not deleted, not
rewritten. This new 08_RWX_OFFICIAL_INTELLIGENCE/ directory is the operative RWX dossier.

## Phase-boundary compliance disclosure

Under P02 v1.0 (arriving before v2.0), this agent downloaded and extracted the official
starter archive (S009) and read its public text files (README, SCORING.md, Makefile,
Dockerfile, selector.py, sample/tests.json, sample/answers.json). v2.0 arrived
subsequently and prohibits EXECUTING the kit and further kit processing. Compliance
position: no kit code was or will be executed in Phase 1; no new kit processing will
occur; the already-inspected files are public official documentation and are retained as
evidence (they materially improved spec fidelity: exact scorer flags, pinned base-image
digest, baseline algorithm, sample ground truth). Recorded in EXECUTION_HISTORY and D-013.

## Headline findings (all VERIFIED against official sources captured this cycle)

1. Every fact in P02 v2.0 Section 3 was independently verified against the official pages
   and SCORING.md. EXACTLY ONE contradiction exists: the board's Baseline row (1614.1 s)
   vs faithful reproduction of the shipped starter on the shipped data (1210.5 s
   simulated) — logged as C-01 with hypotheses (server CPU component; kit drift);
   empirically resolvable at P09 with one practice submission. Strategic impact: none.
2. Scoring mathematics independently reproduced from the documented rules: 13/13 boundary
   checks PASS (scoring_math_reproduction.py archived in this directory). Key semantics:
   identity (test numbers) vs cost (durations) are separate; misses are per COMMIT
   (300 s once per offending commit, not per omitted test); CPU is per-microsecond,
   build excluded; middle-of-3, halves-up rounding to 0.1 s.
3. Official status page (S016, NEW source): RWX has 4/8 dedicated scoring workers, p50
   51 s / p95 3m33s scoring latency, zero queue, 80 scored submissions, 0 rejected.
   Fleet: 62 workers overall, 2,794 participants, 1,623 teams. Submission iteration is
   NOT fleet-limited right now (queue 0/1000).
4. Frontier (2026-11-21 snapshot): best visible practice 149.7 s of 164 teams vs
   baseline 1614.1 s. The decisive lever ranking is now arithmetic, not opinion:
   miss avoidance > no-op detection > selection precision > worker count > CPU thrift
   > packing quality (see 02 and 11).
5. RWX-specific problem class anchored in the RTS literature (search-sourced pointers):
   Ekstazi (Gligoric et al., ICSE 2015) — dynamic file-level dependency tracking, 32%
   average end-to-end reduction, 54% on longer suites; RTS surveys (Engström et al.;
   Yoo & Harman); STARTS comparison framework. Pointer-only confidence (PDFs queued for
   P05 reading). This validates that coverage/dependency-mapping RTS is an established,
   performant technique family — and that our version must run inside 3 minutes and
   charged-CPU constraints.

## Acceptance gate mapping (Section 18)

1-2: official spec + SCORING.md examined (files 01-02). 3: math independently reproduced
(file 02 + archived script, ALL PASS). 4: input/output documented (files 03-04).
5: failure semantics (file 05). 6: allowed/prohibited (file 06). 7: build/runtime
(file 07). 8: final unseen evaluation (file 08). 9: missing information (file 10).
10: traceability (file 09 + file 12). 11: P01 dossier preserved and updated (ledgers
appended; no historical file rewritten; P01/P02 ZIPs preserved).

## Evidence classes used (Section 16)

VERIFIED FACT / CROSS-VERIFIED / INFERENCE / HYPOTHESIS / UNRESOLVED / REJECTED — applied
throughout; hypotheses never promoted without evidence; every claim carries S-IDs from
12_SOURCE_REGISTER.csv (which extends the global register in 01_OFFICIAL_SOURCES/).
