# STARTER INSPECTION PLAN — STATUS: KIT OBTAINED AND INSPECTED IN PHASE 1

**Update (P11):** the official starter kit was obtained during Phase 1 (S009, 07:52Z) and is
shipped verbatim in this archive (`02_OFFICIAL_COMPETITION_INTELLIGENCE/OFFICIAL_STARTER_KIT/`).
Inspection results are recorded throughout this package (sourcebook, constraints, scoring
model) and in the original dossier (`01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/08_OFFICIAL_COMPETITION_INTELLIGENCE/`,
`08_RWX_OFFICIAL_INTELLIGENCE/`). This file now records what was inspected, what it yielded,
and the remaining Day-1 items.

## Inspected during Phase 1 (evidence in-archive)

| Artifact | Inspected | Yielded |
| --- | --- | --- |
| README.md | yes | submission rules; build/run limits; failure semantics; compliance rules; pytest 9 SUBFAILED note; SKIP_INTEGRATION labeling; requirements.lock guidance |
| SCORING.md | yes (S005; cross-checked live S002) | exact cost model, misses, totals, rejection-code table; server parity claim |
| Dockerfile | yes | python:3.13-slim pinned digest; CMD python /app/selector.py |
| Makefile | yes | scorer run flags (2 CPU/4 GB/no network/read-only/…); make sample/check |
| score.py | yes | official local scorer; rejection codes; duration rounding floor(s*1000+0.5); CPU flag |
| selector.py | yes | starter policy: every test, float-LPT, 3 workers |
| tests.json | yes [KIT] | 1,620 tests; 103.047 s; 58 files; max 28.817 s; duration distribution |
| answers.json | yes [KIT] | 30 commits; kinds; failing lists; 12 zero-fail |
| 30 commits/*.patch | yes | patch shapes corpus (E1 audit base) |

## Remaining Day-1 items (Phase 2)

| # | Item | Purpose |
| --- | --- | --- |
| 1 | Kit drift check | confirm live SCORING.md/README unchanged vs S005/S009 (log any diff — no silent corrections) |
| 2 | Live board baseline row | confirm 1,614.1 s still matches the kit-era identity (H-B1/OQ-5) |
| 3 | First Docker run of the kit selector | E0 execution: simulated ≈ 40.349×N; measure CPU (lever L3 calibration) |
| 4 | Final tests.json renumbering probe | confirm ID-keyed artifacts + live join survive (OQ-1/COR-06) — design already hardened |
| 5 | requirements.lock sanity build | ensure coverage/import maps rebuild identically (E3) |

## Inspection rules (unchanged)

Read-only first pass; digests + retrieval dates into the ledger; discrepancies logged, never
silently corrected; findings update the registers the same session.
