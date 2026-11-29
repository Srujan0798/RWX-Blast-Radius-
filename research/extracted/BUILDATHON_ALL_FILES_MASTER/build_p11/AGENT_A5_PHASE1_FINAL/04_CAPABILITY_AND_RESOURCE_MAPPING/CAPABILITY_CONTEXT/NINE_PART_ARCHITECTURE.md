# NINE-PART OPERATING ARCHITECTURE — A1 UNDERSTANDING AND LANE MAPPING

AGENT: A1 | PROTOCOL: P01 | VERSION: 1.0 | DATE: 2026-11-21

This document records my working understanding of the nine-part architecture and how
each part touches MY lane. It is an understanding statement, not a design: full
architecture work is P08 scope, harness investigation is P06 scope.

## CORE MODE 1 — COUNCIL OF KANGS

Independent reasoning across multiple high-capability models; critical disagreement;
evidence-based resolution; no blind majority voting.

My lane relationship: I am one independent reasoner inside that council. My six-criterion
framework and feasibility findings are INPUTS to council synthesis, not votes. When my
conclusions conflict with another agent's, the conflict is recorded (not averaged) and
resolved by evidence or by the orchestrator.

## CORE MODE 2 — HIERARCHICAL MULTI-AGENT ORCHESTRATION

Senior layer (architecture, research direction, critical decisions, QA), specialist
layer (domain investigation, algorithm design, optimization), execution layer (bounded
tasks with acceptance criteria).

My lane relationship: A1 sits at the specialist layer (domain investigation: track rules,
scoring economics, feasibility). My outputs must be bounded, acceptance-tested documents
that a senior agent can consume without re-deriving my research. Anti-duplication is my
responsibility at my boundary: every record I produce references a question ID I own
(Q-A1-xx).

## CORE MODE 3 — RESEARCH-PAPER INTEGRATION

arXiv, academic papers, established algorithms, official engineering documentation —
producing implementable advantages, not paper collections.

My lane relationship: I do not own paper investigation (P05 lane), but I own the
feasibility filter: a technique that cannot run in the track envelope (2 cores / 4 GB /
3 minutes for RWX, etc.) is infeasible regardless of its paper quality. First-order
pointers relevant to my economics lane: test-selection and change-impact-analysis
literature (RWX), sessionization/attribution pipeline optimization (Shopping),
real-time game-bot decision-making under tight latency budgets (Mech).

## CORE MODE 4 — SPECIALIZED SKILLS, TOOLS AND PLUGINS (30-repo inventory)

Supplied capability catalogue; relevance, compatibility, installation cost, and benefit
must be investigated before activation.

My lane relationship: I maintain the A1-lane relevance tier table
(02_CAPABILITY_CONTEXT/RELEVANT_SKILLS.md). Nothing is activated at P01. Activation
decisions belong to the P04 lane; product-time inclusion is further restricted by
Mode 7.

## CORE MODE 5 — HARNESS AND LOOP ENGINEERING

Execution environments, persistent context, tool management, subagent execution,
feedback loops, evaluation, observability, failure recovery.

My lane relationship: at P01, my harness is this dossier + ledgers (a manual loop:
PLAN-PER-PROTOCOL, EXECUTE, OBSERVE-EVIDENCE, RECORD). At P06 I extract harness
REQUIREMENTS from track rules: e.g., RWX gives score feedback (simulated seconds, CPU
seconds, miss count — never which commits), which defines the observable the harness
must optimize against; Mech gives per-match placement feedback 4x/hour.

## CORE MODE 6 — GRAPH ENGINEERING

Dependency graphs, task DAGs, relationship modelling — only where genuinely beneficial.

My lane relationship: RWX is intrinsically graph-shaped (AST/import graphs, coverage
maps, test-to-code dependency). My feasibility question is quantitative: can graph
construction and lookup fit inside 2 cores / 4 GB / 3 minutes for the whole batch, and
does graph precision pay for its CPU-seconds cost? Graphify (inventory #8) is the
relevant catalogue entry.

## CORE MODE 7 — DUAL-LAYER INTEGRATION

Development-time AI infrastructure stays out of the product; only algorithms,
representations and mechanisms that satisfy offline runtime constraints ship.

My lane relationship: this mode IS my feasibility lane's hard wall. Every winning
hypothesis must be checked against: no network at run time, exact CPU/RAM/time limits,
read-only disks, empty 64 MB /tmp, process ceilings, user-isolation rules, and the
rebuild-from-nothing rule (every submission rebuilt; only public-registry downloads
allowed at build time).

## FOUNDATION 8 — MEMORY AND STATE ENGINEERING

Persistent project state, research ledgers, versioned decisions, knowledge continuity.

My lane relationship: implemented concretely as this dossier: versioned intel records
(INTEL_xxx, append-only), Decision Ledger, Risk Register, Protocol Log, evidence
snapshots. Nothing lives only in conversation memory; everything decision-relevant is
written down with dates and classifications.

## FOUNDATION 9 — DETERMINISTIC ORCHESTRATION AND CONTROL

State machines, task graphs, delegation, retry/recovery, execution authority,
observability.

My lane relationship: the P01-P11 protocol sequence is the deterministic control layer.
My compliance rules: do not skip protocols; do not execute future protocols early; wait
for the orchestrator's next instruction; log every execution step in 07_PROTOCOL_LOG.
The one tension — the live-event clock vs. an eleven-protocol cadence — is escalated
through the risk register, not solved by silent protocol-skipping.

## Coherence check (the nine must function as one system)

Information flow I commit to: official sources (S-register) -> evidence-classified intel
records -> my feasibility decisions (ledger) -> scored framework outputs for the council
-> constraints imposed on architecture (P08) and product (Mode 7 wall). Each arrow is
auditable through the manifest and the protocol log.
