# STARTER INSPECTION PLAN (P11 §10.B)

Execute the moment the official starter material lands in the local environment. Every
Phase 1 claim below is already checked against the PRESERVED kit copy
(02_OFFICIAL_COMPETITION_INTELLIGENCE/SOURCES_AND_SNAPSHOTS/starter_kits/blast_radius/);
the inspection task is to diff the live starter against that record, not to rediscover.

## Inspection checklist (file -> what to extract -> reconciliation)

1. README (starter) -> limits table, submission rules, "things that will catch you" ->
   diff vs kit_README.md; any drift is a SOURCE_REGISTER event + risk update.
2. SCORING.md -> the 8-rule output contract, cost formula, misses, CPU charging,
   median-of-3, rounding -> re-run verify_scoring_math_A1.py against the live text.
3. Dockerfile -> base image, Python version, env vars -> pin our image on the same base.
4. Starter code (kit_selector.py) -> the baseline selection policy -> E-00 harness anchor.
5. Test metadata (tests.json) -> test count/numbering, `skipped` list, duration table ->
   confirm 1,620 tests / 103.047 s / 1 skipped.
6. Input samples (30 patches) -> parse all 30; classify kinds vs sample_answers
   (16 code / 8 fixture / 3 multi / 3 comment); 73 failing refs / 18 commits.
7. Official evaluator (score.py in kit) -> rule codes and order -> byte-compare vs kit.
8. Example outputs -> round-trip through the 8-rule battery (O-01..O-11).
9. Dependency files (requirements.lock) -> pin labeled-run environment.
10. Makefile -> sample/check targets, platform flags -> mirror into our harness.

## Decision-critical questions this inspection must answer (map to P09 10-question table)

Q1 Does the live scorer text match kit_SCORING.md byte-for-byte? Q2 Is tests.json
numbering gapless from 0? Q3 Which kinds exist in the hidden vocabulary — does `kind`
appear in any official input? (it must NOT enter our code; COR-04 structural rules only).
Q4 Are answer files present in our mounted environment? (they must not be used).
Q5 Does the Dockerfile pin the same base as requirements.lock expects?
Q6 Any change to build network allowlist? Q7 Any change to runtime limits (cores/time/
tmp/stdout)? Q8 Is the missing_commit rule still "every commit in /data/commits"?
Q9 Is the too_many_workers rule still "<= 8 after dropping empty"? Q10 Tie rule and
final-commit selection unchanged?

FAILURE CONDITION: any Q with a different answer -> stop, log, re-run the affected
P02/P09 verification scripts, and update RISKS.md before any implementation work.
