# 09 — REQUIREMENTS TRACEABILITY (P02 v2.0 SECTIONS -> EVIDENCE)

P02 v2.0 FILE 09 | AGENT A1 | 2026-11-21

| P02 v2.0 requirement | Where satisfied | Primary sources |
| --- | --- | --- |
| 1 Mission: RWX-locked | 00; D-012 | orchestrator directive; S002 |
| 3 Official facts verification (17 items) | 01 (item-by-item table) | S002, S005, kit Makefile, S001 |
| 4.A Per-test duration rounding | 02 (d(n)=round(s*1000)) | S005 L23 |
| 4.B Worker load | 02 (load(w)) | S005 L24 |
| 4.C Worker cost 2 s | 02 + boundary table | S005 L27 |
| 4.D Commit cost = busiest + 2s/worker | 02 (eq 1) | S005 L26 |
| 4.E Empty selection zero cost | 02 (eq 1, W' empty) | S005 L25 |
| 4.F Miss penalty 300 s | 02 (eq 2, per-commit) | S005 L29 |
| 4.G CPU cost | 02 (eq 4) | S005 L33 |
| 4.H Aggregate score | 02 (eq 3-4) | S005 L31 |
| 4.I Three runs, middle, 0.1 s rounding | 02 (eq 5) | S005 L35 |
| 4 Complete formula/variables/boundaries/examples/consequences | 02 (full) | S005 |
| 5 Patch inputs | 03 | S002 L15-L16; S005 L5 |
| 5 Test metadata + guarantees vs unknowns | 03 | S005 L4 |
| 6 Output contract + validation checklist | 04 (14-item checklist) | S005 L8-L21; S002 L18-L19/L41-L42 |
| 7 Failure semantics incl. subtests/import/zero-break | 05 | S002 L26-L27; kit answers.json |
| 8 Allowed/prohibited intelligence + auditability | 06 (G-1..G-3 gray zones marked) | S002 L46-L47; kit README |
| 9 Build/runtime reverse-engineering | 07 | S002 L29-L33; kit Makefile/Dockerfile |
| 10 Test-selection problem classes + tension | 11 (problem-class map) | S005 + literature pointers (S017) |
| 11 Final evaluation + overfit vs generalize | 08 | S002 L32/L52; S001 L46 |
| 12 Seven-mode relevance for RWX | 11 (mode map) | P01 architecture docs |
| 13 30-skill inventory relevance | 11 (skill tiers) | catalogue + P01 RELEVANT_SKILLS |
| 14 Research methodology + source standards | 12 + global register | this dossier |
| 16 Evidence classification | all files carry class labels | P01 EVIDENCE_STANDARD |
| 18 Acceptance gate 1-11 | 00 (mapping table) | all |

Every major finding carries S-IDs resolvable via 12_SOURCE_REGISTER.csv and the global
SOURCE_REGISTER.csv (01_OFFICIAL_SOURCES/).
