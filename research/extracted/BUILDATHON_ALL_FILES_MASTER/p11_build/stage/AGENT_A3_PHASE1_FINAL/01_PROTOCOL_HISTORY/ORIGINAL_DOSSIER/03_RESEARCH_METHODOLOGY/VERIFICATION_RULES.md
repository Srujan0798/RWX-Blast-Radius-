# VERIFICATION RULES — AGENT A1

AGENT: A1 | PROTOCOL: P01 | VERSION: 1.0 | DATE: 2026-11-21

V1 — PRIMARY-SOURCE SUPREMACY
Official competition pages and official bundled documents (SCORING.md, rules.md,
protocol.md) outrank every other source. Where a starter kit and a rules file disagree,
the rules file wins (principle quoted on the Shopping Sessions page; generalized here).
Community and social sources only corroborate or hint; they never settle a rule.

V2 — FULL ATTRIBUTION
Every claim in an intel record carries: SOURCE_ID from SOURCE_REGISTER.csv, access date,
and evidence classification. A claim without attribution is not a claim, it is noise;
it gets deleted or demoted at review.

V3 — DOUBLE CONFIRMATION
INDEPENDENTLY VERIFIED status requires two independent channels (e.g., the site plus the
organizer's social post) or a local reproduction (e.g., the bundled scorer reproducing a
documented number). Same-page repetition does not count as a second source.

V4 — CONFLICT PROTOCOL
When two sources conflict: record both readings verbatim with sources, tag CONFLICT,
open an ambiguity ID, and route it to the authoritative source for resolution (usually
the rules file or the orchestrator). Never average conflicting numbers.

V5 — STALENESS AND LIVE-EVENT RE-CHECK
During a live event, rule text and leaderboards change. Any fact older than the current
protocol cycle must be re-verified before it is used in a decision. Leaderboard numbers
are valid only for their snapshot window and must never be quoted without their capture
timestamp. (This rule subsumes generic staleness checks: rules older than the event
start are re-validated against live pages.)

V6 — CLASSIFICATION INTEGRITY
Hypotheses are labeled TECHNICAL HYPOTHESIS; assumptions are labeled ASSUMPTION.
Summaries never strip labels. A hypothesis that has accumulated evidence changes status
explicitly, with the evidence cited. Rejected items keep a rejection reason and the
evidence that justified rejection.

V7 — SNAPSHOT EVIDENCE
For volatile pages, save a dated text snapshot at access time
(01_OFFICIAL_SOURCES/snapshots/). The snapshot, not memory, is the citation of record.

V8 — ANTI-DUPLICATION
Before starting research, check existing intel records and the question bank
(Q-A1-xx). Extend records; do not fork topics. Monotonic record IDs
(INTEL_001, INTEL_002, ...). One question, one owner.

V9 — DECISION-GATE RE-CHECK
No decision at P02 or later may rest on facts without a re-verification against the
live pages in the same protocol cycle (cutoff times, submission limits, scoring text,
leaderboard positions). The re-check result (unchanged / changed) is logged in the
protocol log.

V10 — ARITHMETIC BY CODE
Any number that could influence a decision (penalty totals, time budgets, threshold
comparisons) is computed by a script whose output is saved or printed, not by mental
arithmetic. The computation method is stated next to the number.
