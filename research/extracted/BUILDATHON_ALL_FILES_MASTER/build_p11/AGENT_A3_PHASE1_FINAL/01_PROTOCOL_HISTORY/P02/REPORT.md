# P02 — Official Competition Intelligence (RWX-Locked)

STATUS: COMPLETED | DATE: 2026-11-21 | Canonical: 02_OFFICIAL_COMPETITION_INTELLIGENCE/

P02 produced the operative RWX dossier: the challenge spec (1_RWX files), reproduced
scoring mathematics with the archived verification script (scoring_math_reproduction.py),
input contract (I-01..I-09) and output contract (O-01..O-11), failure semantics
(pytest failure/error/timeout or file-unimportable; one failing subtest fails the test;
SKIP_INTEGRATION=0 labeling), allowed/prohibited boundary (patch/kind->tests tables
prohibited; sanctioned maps allowed), build and runtime limits, final-evaluation rules
(median-of-3, CPU charged, tie -> earlier submission), requirements traceability,
unresolved questions, engineering implications.

Ground truth verified against the officially shipped starter kit, preserved verbatim at
02_OFFICIAL_COMPETITION_INTELLIGENCE/SOURCES_AND_SNAPSHOTS/starter_kits/blast_radius/
(kit_SCORING.md, kit_README.md, kit_Dockerfile.txt, kit_Makefile.txt, kit_selector.py,
kit_sample_tests.json, kit_sample_answers.json, blast-radius-sample.tar.gz).
