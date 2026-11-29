# 00 — P04 EXECUTIVE SUMMARY (capability, resource and skill-to-engineering mapping)

**Protocol:** P04 v1.0 · **Target:** RWX "Blast Radius" · **Seat:** AGENT_01
**Executed:** 2026-11-21 11:05–11:45 UTC · **Track selection:** FINAL

## The question P04 asks, answered in one line

> **WHAT RESOURCE SHOULD PERFORM WHAT TASK, THROUGH WHICH ARCHITECTURE, WITH
> WHAT EXPECTED BENEFIT AND HOW WILL THAT BENEFIT BE VERIFIED?**

**Answer: our own committed artefacts and two verified third-party reports —
not thirty skills, not a framework.** The capability→requirement matrix
(`11_CAPABILITY_REQUIREMENT_MATRIX.csv`) maps 27 concrete rows onto the seven
RWX requirements; **every one names a file, an owner, a measurable number and
a verification command.**

## The five findings

**1. The product is already 90 % built, and it is *not* a capability problem —
it is a *mechanism* problem.** Our selector measures **176.732 s with zero
misses** on the 30 official sample commits. The remaining 82.4 s (109.7 s
scaled) sits in **twelve commits**, eight of which should run nothing. **The
scarcest resource is not intelligence, it is engineering hours** — and the
mapping says exactly which hours go where (§14).

**2. Twelve of the thirty skills earn a place; fourteen do not; four cannot be
vendored at all.** The audit (`02_THIRTY_SKILL_AUDIT.csv`) records, per
skill: verified URL, real capability, supported agents, install cost, licence,
and a decision. **Every one is classified `PUBLICLY AVAILABLE` — none of them
is installed in this environment, and we do not claim otherwise.** Four are
**NOT MIT-safe** and must never be vendored into our MIT competition repo:
`Karpathy Skills` (no LICENSE file), `Agent Skills` (no root LICENSE),
`Anthropic Skills` (no root LICENSE), `OpenMontage` (**AGPL-3.0**).

**3. The capability that actually differentiates us is *not* a skill — it is
the map.** Three of our four shipped artefacts exist because we *built* them
from the pinned commit: the coverage map, the def-use/statement-start index,
and the fixture+dialect maps. A skill could have *helped* build them; it did
not replace them. **This is the central architectural fact of P04: the product
is a data artefact, and the capability that matters is the ability to derive
that artefact soundly.**

**4. The hardware story has one real gap, and it is closable in a day.** All
our measurements were taken on a **2-CPU / 3-GB amd64 Linux sandbox with no
Docker** — *not* the team's M4 Pro, and *not* the scorer's container. Two
consequences: (a) the coverage build OOM-killed an xdist worker at 3 GB, so
the build must use one worker per test file; (b) **the image has never been
built.** P04's Phase 2 plan (§14) makes that the first task, with an explicit
verification gate.

**5. The seven-agent architecture is right, but it must be *sized to the
work*, not to the ambition.** The council/independent seats have already
returned their maximum value: A2 confirmed the scoring model and the
40-commit count with a stronger proof than ours; A3 confirmed the compliance
boundary and challenged one of our rules; A4 found a public 138.1 s
implementation. **The remaining seats should now be execution seats**, because
the intelligence phase is closed: §14 allocates the rest of the window to the
three mechanisms and the held-out set.

## What P04 changes about the plan

| Before P04 | After P04 |
|---|---|
| "activate 10 skills" | **12 recommended, 4 untested, 14 rejected** — and the decisive resource is the *map*, not a skill |
| "build a harness" | a **~250-line orchestrator**, 2-hour hard cap; the state files *are* the harness |
| "run the agents in parallel" | parallelise **mechanisms** (B/C/D) not **documents**; one writer per module, one gate |
| "watch the hardware" | the M4 Pro plan is explicit, the map build is memory-bounded, and the image build is the first Phase 2 task with a gate |
| "30 % of the catalogue is capability" | **the catalogue is ~10 % of our leverage; the map and the three mechanisms are the rest** |

## The honest caveat

P04 asks for a *blueprint*, not a product, and this document is a blueprint.
But we are **28 hours from the cut-off** and P04 is the **last Phase-1
protocol**. The recommendation to the orchestrator is blunt:

> **Close Phase 1 now and move to Phase 2.** The intelligence is done; the
> score is decided by whether the twelve commits close. Every hour spent on
> another protocol is an hour not spent on Mechanism B, Mechanism C, or the
> held-out set — and those three are the entire remaining competitive gap.
