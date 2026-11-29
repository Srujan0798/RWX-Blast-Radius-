# RESEARCH PLAN — AGENT A1 (P02-P11 LANE PLAN + QUESTION BANK)

AGENT: A1 | PROTOCOL: P01 | VERSION: 1.0 | DATE: 2026-11-21

## 0. Operating context discovered at P01 (drives everything below)

The competition is LIVE: kickoff Nov 20, 2026 6:00 PM ET; cutoff Sunday Nov 22, 2026
4:00 PM UTC. At first access (2026-11-21 07:25-07:35 UTC) approximately 33 hours
remained. Consequence: this plan is written for an hours-scale cadence. The protocol
sequence must be compressed by orchestrator decision (escalation R-002); the plan below
remains valid as the logical sequence regardless of compression.

## 1. A1 lane plan by protocol

| Protocol | Objective (A1 lane) | Primary inputs | Output artifacts | Acceptance |
| --- | --- | --- | --- | --- |
| P02 official intel | Resolve ambiguities A-A1-01..06; fetch S005/S006/S007; capture status page; snapshot rule text in archive | S001-S004 snapshots; linked docs | INTEL_002 rules dossier; updated SOURCE_VALIDATION | Every P0 ambiguity resolved or escalated |
| P03 competitive intel | Leaderboard economics: score distributions, submission-velocity patterns, competitive-cluster size per track | Live boards (re-fetched); S012 | INTEL_003 leaderboard economics | Distribution + top-cluster read for all three tracks |
| P04 capability mapping | Local benchmarking plan; Docker linux/amd64 parity procedure; skills activation proposals | HARDWARE_CONTEXT; catalogue | INTEL_004 capability/feasibility matrix | Parity procedure executable; per-skill activate/skip with reasons |
| P05 research integration | Feasibility filter on paper-derived techniques per track | P05-lane papers | INTEL_005 feasibility-of-techniques | Each technique: fits-envelope yes/no with arithmetic |
| P06 harness investigation | Extract harness requirements from track feedback structure | Track rules | INTEL_006 harness requirements | Observable, feedback cadence, recovery constraints documented per track |
| P07 winning hypotheses | Score council hypotheses in the six-criterion framework under live clock | P07-lane hypotheses | INTEL_007 scored feasibility matrix | Every hypothesis scored with computed time-to-competitive estimates |
| P08 architecture | Runtime constraint sheet for chosen architecture | P08-lane design | INTEL_008 constraint sheet | Every envelope limit mapped to a design rule |
| P09 POW | Acceptance thresholds + pass/fail for experiments (starter kits on sample sets) | Starter kits S009-S011 | INTEL_009 POW thresholds | Thresholds computable from local scorer output |
| P10 red team | Submit framework, weights, feasibility claims for attack | All prior | INTEL_010 challenges + revisions | At least 3 adversarial attacks addressed with evidence |
| P11 final selection | Feasibility memo + handoff | All prior | INTEL_011 memo | Orchestrator-consumable; all classifications intact |

## 2. Question bank (A1-owned; every record references these)

| ID | Question | Status at P01 |
| --- | --- | --- |
| Q-A1-01 | Prize structure per track? | RESOLVED: $5,000 per track winner-takes-all; multi-track entry and multi-track wins allowed (S001) |
| Q-A1-02 | Team size and eligibility? | RESOLVED: up to 2 people or solo; any current student, any country; one team per person (S001) |
| Q-A1-03 | Exact cutoff and submission windows? | RESOLVED anchor: submissions close Nov 22 11:00 AM ET = 16:00 UTC; cutoff Sun 4:00 PM UTC per track pages; countdown discrepancy approx 1 h flagged (A-A1) |
| Q-A1-04 | RWX exact scoring semantics? | PARTIAL: formula captured from S002; CPU-seconds measurement and worker-cost edge cases pending SCORING.md (S005) |
| Q-A1-05 | Shopping Sessions leaderboard + metric semantics? | OPEN: board not captured; "median of 3 under 20 s" needs rules.md (S006) |
| Q-A1-06 | Mech Royale final-format risks? | PARTIAL: format captured; PvP meta and seed-risk analysis pending (P03/P07) |
| Q-A1-07 | Evaluation hardware identity and margins? | OPEN: CPU model unknown; idle-machine behavior known only for RWX final re-score |
| Q-A1-08 | Leaderboard standings and history per track? | PARTIAL: RWX + Mech captured at 2026-11-21; Shopping missing; no history (boards are live-only) |
| Q-A1-09 | Tie-rule strategic implications? | CAPTURED: RWX final treats scores within 1 s of best as tied, earliest submission wins; all tracks: equal scores rank earlier first |
| Q-A1-10 | Multi-track participation allowed? | RESOLVED: yes; teams can win multiple tracks (S001) |
| Q-A1-11 | True competitive depth per track (how many credible contenders)? | OPEN (P03) |
| Q-A1-12 | What is buildable to competitive level in the remaining hours, per track? | OPEN (P07/P09); drives the live-clock amendment to the framework |

## 3. Prioritization (live clock)

1. Anything that blocks track selection (Q-A1-04, Q-A1-05, Q-A1-11, Q-A1-12).
2. Anything that blocks the first submission (scoring semantics, starter kits, POW).
3. Anything that refines strategy after the first submission (P03 depth, P10).

## 4. Anti-duplication mechanics

- One question, one owner: Q-A1-xx are mine; other lanes' banks are theirs.
- Before any new research: grep INTEL records for the topic; extend an existing record
  instead of opening a new one; new records get monotonic IDs.
- Every claim carries SOURCE_ID + access date; every record carries a protocol tag.

## 5. Uncertainty preservation

Open questions and ambiguities are never silently dropped: they move between records
with status tags (OPEN / PARTIAL / RESOLVED / ESCALATED). A resolved question keeps its
evidence citation. An escalated question names the decision it blocks.
