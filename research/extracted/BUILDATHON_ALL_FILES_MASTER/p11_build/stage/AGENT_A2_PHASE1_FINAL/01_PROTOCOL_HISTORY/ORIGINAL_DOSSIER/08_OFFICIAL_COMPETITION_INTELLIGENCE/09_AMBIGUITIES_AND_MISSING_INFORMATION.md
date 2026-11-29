# 09 — AMBIGUITIES AND MISSING INFORMATION REGISTER

P02 FILE 09 | AGENT A1 | 2026-11-21 | Per P02 Section 8: every ambiguity quotes official text, cites source, states impact, and says whether organizer clarification is needed. Nothing silently resolved.

## A. Resolved at P02 (moved out of the open set)

| ID | Was | Resolution | Evidence |
| --- | --- | --- | --- |
| A-A1-01 | RWX CPU-seconds semantics | RESOLVED: "CPU time is what every process in your container used, user and system together, from start to exit, in microseconds. The build is not charged." | S005 L33 |
| A-A1-02 | RWX worker-cost edge cases | RESOLVED: "With no workers the cost is 0." Worker cost 2 s applies to NON-EMPTY workers ("After empty workers are dropped... at most 8 workers remain"); tests any order inside a worker. | S005 L21-L27 |
| A-A1-04 | RWX board ordering | RESOLVED: boards are alphabetical lists with a separate Baseline row ("The Baseline row is a simple reference entry's score"); score-ranked views must be derived by the reader. | S001 L28 + all three boards |
| A-A1-07 | May sample answers inform design? | PARTIALLY RESOLVED: answers.json ships ONLY with the sample set and "Your program never sees sample/answers.json"; product ban = patch->tests and edit-kind->tests tables; pinned-commit maps permitted. Residual gray zone: how much answer-derived tuning is acceptable. Escalated to P10 red-team; organizer clarification only if red-team cannot close it. | kit README; S002 L47 |

## B. Open ambiguities (each: quote / source / what cannot be established / impact / clarification needed?)

B-01 | RWX baseline decomposition.
Quote: board "Baseline 1614.1 s (Starter: run every test, split across 3 workers)" [S002]; kit README: "The board adds the CPU seconds your container used and takes the middle of 3 runs, so expect it a little higher."
Cannot establish: exact CPU component or kit-version drift. My faithful LPT reproduction of the shipped starter on the shipped tests.json gives 1210.5 s simulated (LPT-ascending variant 1546.6 s; round-robin 2218.9 s).
Impact: LOW on strategy (target is the human frontier, not the baseline); relevant only for calibrating local-vs-board deltas.
Clarification needed: NO — resolvable empirically at P09 with one practice submission.

B-02 | Shopping median semantics near the 20 s line.
Quote: "time it once in a fresh container on hidden practice data... Runs under 20 seconds are timed 3 times and scored on the median" [S012b].
Cannot establish: whether a run >=20 s is scored as its single time (my reading: yes) and whether 20 s itself counts as "under".
Impact: LOW while we target the sub-3 s class; MEDIUM only for slow fallback submissions.
Clarification needed: NO if we stay far below 20 s.

B-03 | RWX practice/final commit counts and change-kind distribution.
Quote: final "has about 1.5x as many commits" and "including kinds of change not in practice" [S002 L32, L52].
Cannot establish: exact final count, kind distribution, or how "kinds" partition.
Impact: HIGH for generalization design (the selector must be principled); cannot be clarified — it is the hidden test by design.
Clarification needed: NO (by design). Mitigation: P05/P07 must build kind-robust selection.

B-04 | Mech protocol v1 evolution.
Quote: "Fields may be added within version 1, never removed" [S007 §12]; config is authoritative per match.
Cannot establish: whether config values will change between practice and final (document warns balance "changes between matches").
Impact: MEDIUM — hard-coded weapon/zone numbers are a latent bug; read everything from hello.config.
Clarification needed: NO — mitigated by config-driven design.

B-05 | Evaluation fleet hardware identity.
Quote: none (never published).
Cannot establish: CPU model/clock of scorer and final machines; RWX final explicitly "one idle machine" [S002 L52]; Shopping fastest "retimed alone on one idle machine" [S001 L40].
Impact: MEDIUM — margins (Mech 50 ms; Shopping cliff) must absorb machine variance; the docs themselves warn Mech "answer times vary by a few ms between runs and machines".
Clarification needed: NO — design margins instead (target <40 ms ticks; <2.5 min final runs).

B-06 | Whether the Shopping "fastest entries retimed alone" re-timing can CHANGE final results.
Quote: homepage: "the fastest entries are retimed alone on one idle machine" [S001 L40]; track page final text does not restate it [S012b].
Cannot establish: whether re-timed values replace board medians for ALL finalists (affects tie strategy).
Impact: LOW-MEDIUM (only matters at the very top).
Clarification needed: MAYBE — one organizer chat question, zero cost, asked by orchestrator.

B-07 | Submission-limit escalations.
Quote: "Your team may submit once an hour to start. We raise the limit if the queue stays short." [S002 L44]; similar for other tracks implied.
Cannot establish: when/if limits rise during the remaining window.
Impact: LOW-MEDIUM on iteration planning.
Clarification needed: NO — check status page (S013) at P03+.

## C. Missing / not-yet-retrieved official assets

| Asset | Status | Plan |
| --- | --- | --- |
| blast-radius-sample.tar.gz | RETRIEVED + archived (S009) | P09 POW substrate |
| starter-pyspark/duckdb/polars.zip, dev-answer.zip, generator.zip | NOT YET DOWNLOADED (links captured, S010) | P04/P09 (needed for dev-set validation + data synthesis) |
| mechfight-kit.tar.gz | NOT YET DOWNLOADED (protocol.md fully archived, S007) | P04/P09 |
| Shopping embedded leaderboard | CAPTURED at P02 (S012b) — closes P01 gap F-106 | P03 refresh |
| RWX SCORING.md | CAPTURED verbatim + kit copy (S005) | done |
| Status page (S013), archive.org snapshots (S015) | PENDING | P03 |

## D. Contradictions register (V4: recorded, not averaged)

C-01: Board baseline 1614.1 s vs kit-reproduced 1210.5 s (see B-01). Both recorded; resolution = P09 empirical.
C-02: Live countdown (~17:11 UTC implied) vs static cutoff text (16:00 UTC) — anchor 16:00 UTC; re-check before final-hour decisions.
C-03: Homepage calls Shopping final "timed 3 times on about 60 million new events... fastest entries retimed alone"; track page describes only the 3-run rebuild. Recorded as B-06.
