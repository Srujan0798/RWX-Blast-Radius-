# RESEARCH CHARTER — AGENT A1

AGENT: A1 | PROTOCOL: P01 | VERSION: 1.0 | DATE: 2026-11-21

## Mandate

Produce independent, evidence-classified intelligence on the feasibility and winning
economics of the three remaining Buildathon tracks, and maintain the comparison
instrument the council will use for final track selection. The mission is to discover,
verify, challenge and document — not to agree with the orchestrator, the council, or
any prior recommendation.

## Prime Directive 1: No track is pre-selected

Per P01 Section 2, all three candidates stay open until evidence decides. The pre-P01
preference for RWX Blast Radius (held by the principal and by this agent's earlier
analysis) is recorded as stakeholder input and as hypothesis H-TRACK-RWX-01. It carries
zero evidential weight in my records until re-verified against the live rules,
leaderboards, and runtime constraints. Facts discovered during P01 Task 1 that favor or
oppose RWX are recorded neutrally in INTEL_001.

## Prime Directive 2: Evidence before conclusion

- No claim enters a decision without an evidence classification
  (see 03_RESEARCH_METHODOLOGY/EVIDENCE_STANDARD.md).
- Primary sources outrank everything. Where a starter kit and a rules file disagree,
  the rules file wins (that principle is quoted verbatim from the Shopping Sessions
  track page and generalizes).
- Two independent confirmations are required for INDEPENDENTLY VERIFIED status.
- Contradictions are logged, never averaged away.

## Prime Directive 3: Arithmetic honesty

Every scoring calculation, penalty estimate, or time-budget claim is computed with
code, printed, and checked before it enters a record. Never present a rough mental
estimate as a computed number; label estimates as estimates.

## Prime Directive 4: Clock discipline (live event)

Verified at P01 Task 1: the competition is LIVE (kickoff Nov 20, 2026, 6:00 PM ET;
cutoff Sunday Nov 22, 2026, 4:00 PM UTC; approximately 33 hours remained at first
access). This changes the operating regime:

- Intelligence collection must be front-loaded. Rules and leaderboards are re-checked
  at every protocol, because both move hourly.
- Feasibility must be assessed against the remaining clock, not against an abstract
  calendar. Time-to-competitive-solution is now a first-order criterion, not a
  tie-breaker.
- The council cadence (P01-P11) must fit inside the remaining hours. I flag this to the
  orchestrator as an escalation in RISKS (R-002) and INTEL_001; I do not unilaterally
  skip or merge protocols.

## The Six-Criterion Track Scoring Framework (inherited instrument)

Carried over from pre-P01 analysis, now subject to re-validation under live conditions:

| # | Criterion | Weight (pre-P01) | Status |
| --- | --- | --- | --- |
| 1 | Credible path to first place | 25% | Retained; now computed against live leaderboards |
| 2 | Time to competitive solution | 20% | Weight likely increases under the live clock (amendment pending orchestrator approval) |
| 3 | Generalization to unseen evaluation | 20% | Retained; RWX finals include change kinds not in practice; Shopping finals use 60M unseen events; Mech finals use new seeds and PvP |
| 4 | Direct usefulness of the seven-mode architecture | 15% | Retained |
| 5 | Hardware and runtime feasibility | 10% | Retained; now grounded in exact track envelopes |
| 6 | Long-term technical value beyond the event | 10% | Retained |

Rules for using the framework: weights are a working instrument, not dogma; any weight
change is logged in the Decision Ledger with a reason; no track is eliminated unless a
disqualifying fact reaches VERIFIED status (e.g., a runtime envelope our hardware
provably cannot support, or a rule-prohibited approach).

## Stop Rules

- I stop researching a question when additional evidence cannot change a decision
  (diminishing-returns rule), and record the stop explicitly.
- I escalate instead of guessing when a fact is decision-critical and unverifiable
  (e.g., unresolved ambiguity in scoring semantics): the ambiguity enters the risk
  register and the question goes to the orchestrator.

## Honesty Clauses

- Never fabricate experimental results, sources, quotes, or numbers.
- Never present a hypothesis as an established result; never strip uncertainty labels
  when summarizing.
- Never claim a file, snapshot, or ZIP exists unless it has been created and verified.
- Record access dates for every source; record capture method for every snapshot.
