# PHASE1_AGENT_01 — Cumulative Intelligence Dossier

**Protocol:** P01 — Agent Initialization & Research Charter · Version 1.0
**Agent:** `AGENT_01` — Systems Architect & Evaluation Authority
**Mission:** Builders Buildathon 2026 — strongest credible path to first place
**Dossier opened:** 2026-11-21 06:11 UTC · **Last updated:** 2026-11-21 10:05 UTC
**Status:** P01 complete. Cumulative dossier open for P02–P11.

> **This is a living dossier, not a disposable report.** Every file here is
> versioned and carried forward. New protocol phases append to
> `04_INTELLIGENCE_RECORDS/`, `05_DECISION_LEDGER/`, `06_RISK_REGISTER/` and
> `07_PROTOCOL_LOG/EXECUTION_HISTORY.md`. Nothing is deleted; superseded
> conclusions are marked, not erased.

---

## 1. Read this first — the honest position of this dossier

The charter's premise is that P01 agents produce **independent** intelligence
and that the orchestrator reconciles. Two facts must be on the record before
any of my findings are used:

1. **This dossier was authored in a single working session in which the same
   agent also wrote the implementation it evaluates.** It is therefore *not*
   independent of the Track A implementation. Every Track A number in this
   dossier is reproducible from the artefacts in the workspace (see
   `03_RESEARCH_METHODOLOGY/VERIFICATION_RULES.md` for the exact commands) and
   can be re-run by any agent, but it has not been reproduced by a second
   party. **Treat the Track A performance figures as
   `EXPERIMENTALLY VALIDATED` (reproducible) but `NOT INDEPENDENTLY VERIFIED`.**
2. **The Track selection is not treated as settled.** §4 of
   `05_DECISION_LEDGER/DECISIONS.md` (D1) records the selection with its
   reasoning and its *falsification conditions*. `06_RISK_REGISTER/RISKS.md`
   R1 and the Track B / Track C records state what evidence would overturn it.
   **Any of the remaining six agents that can produce that evidence has
   priority over this dossier.**

## 2. What is already established (evidence index)

| Record | Subject | Class |
|---|---|---|
| INTEL-001 | Three-track comparison | VERIFIED FACT + TECHNICALLY VALIDATED |
| INTEL-002 | The scoring model and the **40-commit** practice set | EXPERIMENTALLY VALIDATED |
| INTEL-003 | The three measurement traps (coverage attribution) | EXPERIMENTALLY VALIDATED |
| INTEL-004 | Track B proof of work: a correct pipeline, and a runtime gap | EXPERIMENTALLY VALIDATED |
| INTEL-005 | Track C proof of work: the metric is 97 % uncontrollable | EXPERIMENTALLY VALIDATED |
| INTEL-006 | Leaderboard and competitor forensics | VERIFIED FACT (retrieval time-stamped) |

## 3. Headline

**Track A (RWX "Blast Radius") is the primary; Track B (Databricks "Shopping
Sessions") is the backup; Track C (Mech Royale) is not selected.**
A working selector exists and measures **238.349 simulated seconds with zero
misses** on the 30 official sample commits, against an oracle floor of
94.351 s and a current leader of 149.7 s.

## 4. Where everything lives

| Path | What it is |
|---|---|
| `/workspace/REPORT.md` | The full 16-section decision report |
| `/workspace/BLUEPRINT.md` | 21 execution protocol calls, gates, merge slots |
| `/workspace/GOVERNANCE.md` | `PROJECT_STATE`, `TASK_GRAPH`, three ledgers |
| `/workspace/brkit/` | The Track A implementation and its builders |
| `/workspace/harness/` | The contract, the golden harness, the state files |
| `/workspace/product/` | The submittable image tree (5.1 MB, MIT) |
| `/workspace/research/` | Five independent research briefs |
| `/workspace/ss_work/`, `/workspace/mech_work/` | Track B and Track C proof of work |
| `/workspace/PROTOCOL_CROSSWALK.md` | P01↔P11 integration with the master protocol |

---

# APPENDIX — P02 (RWX official intelligence & technical reverse engineering)

**Protocol:** P02 v2.0 · **Executed:** 2026-11-21 10:05–10:40 UTC · **Seat:** AGENT_01
**Track selection:** FINAL — RWX "Blast Radius" only (P02 §1). Not reopened.
**New dossier section:** `08_RWX_OFFICIAL_INTELLIGENCE/` — 13 files.

## What P02 added

| | |
|---|---|
| **The complete scoring mathematics** | `08_.../02_SCORING_MATHEMATICS.md` — one formula, all variables, boundary conditions, 12 worked examples each verified by running the organisers' `score.py`, and the marginal-value rule with break-even probabilities |
| **The input / output contracts** | `03_INPUT_CONTRACT.md`, `04_OUTPUT_CONTRACT.md` — including the *derived* fact that the organisers' test numbering aligns 1:1 with a locally measured collection, and the full 10-rule rejection checklist with our guard for each |
| **Failure semantics** | `05_FAILURE_SEMANTICS.md` — the five failure mechanisms, the comment-only warning, and the **safe zero-test decision vs unsafe omission** distinction |
| **The compliance boundary** | `06_ALLOWED_AND_PROHIBITED_ANALYSIS.md` — the sharp test ("is the artefact a function of the pinned repository or of a patch?"), the permitted and prohibited categories, the specific judgement calls marked UNRESOLVED where they are, and an auditable repository design |
| **Build and runtime** | `07_BUILD_AND_RUNTIME_LIMITS.md` — including that **CPU seconds are a scored quantity**, and the measured 2.6 s wall / 1.8 s CPU fit |
| **The final evaluation** | `08_FINAL_EVALUATION.md` — the 1-second band and submission-time tie-break as a *strategy*, and a table of which approaches overfit practice |
| **Traceability, gaps, implications** | `09_…`, `10_…`, `11_…` |

## Two findings that change what Phase 2 is

1. **A phase-boundary divergence, disclosed.** P02 §2 forbids building the
   solution, executing the starter archive and processing the complete kit.
   **All three had already happened.** The kit is analysed, the coverage map
   is built, and a working selector measures **238.349 s with zero misses**.
   Phase 2 is therefore *harden, generalise and ship* — not *build*.
2. **The evidence taxonomy changed.** P02 §16 replaces P01's six classes with
   VERIFIED FACT / CROSS-VERIFIED / INFERENCE / HYPOTHESIS / UNRESOLVED /
   REJECTED. The mapping and the supersession rule are in
   `03_RESEARCH_METHODOLOGY/EVIDENCE_STANDARD.md` (appended, not overwritten).
   Notably, P01's "INDEPENDENTLY VERIFIED" becomes P02's "CROSS-VERIFIED",
   which is a *weaker* guarantee — it means "two methods", not "two parties".
   Our Track A numbers are therefore **CROSS-VERIFIED** (our arithmetic vs the
   organisers' `score.py`) and **not** independently reproduced by a second
   party — which is exactly what the two parallel A-seat verification agents
   are now closing.

## The independent-verification control (RISK R13) is being closed

Two seats are running **under an independence rule that forbids them from
reading our numbers first**:
- **A2** — re-derives the scoring mathematics, the practice-set size and the
  worker policy from the official files alone.
- **A3** — produces an independent judgement of the compliance boundary.

Their outputs land in `verify/` and are appended to `02_SCORING_MATHEMATICS.md`
§2.9 and `06_ALLOWED_AND_PROHIBITED_ANALYSIS.md` §6.8 when they complete —
**including any disagreement**, which is the point.

---

# APPENDIX — P03 (competitive intelligence & leaderboard reverse engineering)

**Protocol:** P03 v1.0 · **Executed:** 2026-11-21 10:30–11:20 UTC · **Seat:** AGENT_01
**New dossier section:** `09_RWX_COMPETITIVE_INTELLIGENCE/` — 13 files.
**Track selection:** FINAL (RWX only; not reopened — P03 §1).

## What P03 changed about the plan

1. **The board moved 149.7 → 131.5 s in four hours**, and one team (*67*) now
   leads **three** of the four boards. The front is improving ≈5 s/hour and the
   leader's remaining headroom is only **5.7 s** above the oracle floor.
2. **We are currently outside the published top 50** (≈235.6 s scaled against
   a worst-visible 184.8 s). The gap is **twelve commits**, eight of which
   should run nothing.
3. **The platform has ~3× spare capacity and an empty queue** (177 telemetry
   samples: queue 0 in 168, utilisation 27–50 %, wait 180 ms), so the
   1-submission-per-hour limit may be looser than advertised — and **our
   feedback latency is ~90 s**, so iteration speed is not the constraint.
4. **3.8 % of all runs are rejected.** A rejected submission never changes our
   best score but does consume a slot ⇒ **never submit an unvalidated output.**
5. **The 1-second tie band is likely to be the deciding mechanism** for a
   packed field, which promotes "submit early" from a nicety to a first-order
   strategy.
6. **There is no safe-but-slow strategy.** Measured: file-level selection
   scores ≈342 s scaled and whole-file ≈602 s — both outside the visible
   top 50. Conservative selection is a way of losing slowly.

## The red team's one accepted correction

**Past the oracle, more sophistication has negative expected value.** The
marginal gain is ≤5.7 s while the marginal risk of a mis-firing rule is a
300 s miss. So the plan must **switch from "add precision" to "stop and
bank"** once we reach the floor — and the remaining effort goes to the
held-out set, the compliance ruling, and the timestamp.

## The dossier's P03 artefacts

| File | What it holds |
|---|---|
| `01_LEADERBOARD_SNAPSHOT.md` | what is publicly accessible (50 of 162; no pagination, no API) and the rank-order verification |
| `02_COMPLETE_SCORE_REGISTER.csv` | all 50 visible RWX rows with rank, score, submission timestamp, source and coverage disclosure |
| `03_SCORE_DISTRIBUTION.md` | order statistics, clustering, and where we would sit |
| `04_COMPETITIVE_GAP_ANALYSIS.md` | six performance-target scenarios, each labelled by what is proven and what is not |
| `05_SUBMISSION_ACTIVITY.md` | 177 timestamped telemetry samples: capacity, queue, throughput, latency, rejections |
| `06_PUBLIC_COMPETITOR_INTELLIGENCE.md` | what is publicly known about competitors — and what is not |
| `07_COMPETITOR_APPROACH_CLASSIFICATION.md` | the A–L technique space, and the score→method inference ladder |
| `08_SCORE_ECONOMICS.md` | the equation, the four terms, why more workers and fewer tests both fail, and the eight exploitable opportunities |
| `09_FINAL_EVALUATION_RISKS.md` | P03 §7's seven questions answered, plus a ten-item final-specific risk register |
| `10_STRATEGIC_OPPORTUNITIES.md` | nine ranked opportunities with principle, scoring mechanism, cost, evidence, unknowns, risk and the Phase 2 experiment |
| `11_RED_TEAM_REPORT.md` | the challenge to the assumption that practice improvement guarantees victory |
| `12_SOURCE_TRACEABILITY.csv` | every source with what was inspected, when, and its class |

---

# APPENDIX — P04 (capability, resource and skill-to-engineering mapping)

**Protocol:** P04 v1.0 · **Executed:** 2026-11-21 11:10–11:50 UTC · **Seat:** AGENT_01
**New dossier section:** `10_RWX_CAPABILITY_AND_RESOURCE_MAPPING/` — 15 files.

## The three findings that matter

1. **The product is 90 % built and the scarce resource is engineering hours,
   not intelligence.** The selector measures **176.732 s with zero misses**;
   the remaining 82.4 s local (109.7 s scaled) sits in **twelve commits**.
   `12_INTEGRATION_COSTS.md` prices the remaining work at **≈12–14 single-agent
   days against a 28-hour window** — so the plan must run **four lanes in
   parallel** and, if only three lanes fit, the cut is (1) held-out ground
   truth, (2) the branch rebuild, (3) packaging and first submission.

2. **Twelve of the thirty skills earn a place, fourteen do not, and four must
   never be vendored at all.** `02_THIRTY_SKILL_AUDIT.csv` records per skill:
   verified URL, real capability, supported agents, install cost, **licence**,
   and a decision. Every entry is classified `PUBLICLY AVAILABLE` — **none is
   installed in this environment, and we do not claim otherwise.** **Not
   MIT-safe, never to be vendored:** `Karpathy Skills` (no LICENSE file),
   `Agent Skills` (no root LICENSE), `Anthropic Skills` (no root LICENSE),
   `OpenMontage` (**AGPL-3.0**). Our repo must be MIT.

3. **The capability that actually differentiates us is the map, not a tool.**
   Three of our four shipped artefacts exist because we *built* them from the
   pinned commit. A skill could have helped build them; none replaced them.
   **The product is a data artefact, and the ability to derive that artefact
   soundly is the capability.**

## The recommendation the chief architect needs to hear

**P04 should be the last Phase 1 protocol.** The intelligence is done — the
scoring model is cross-verified, the compliance boundary is understood, the
competitive landscape is mapped, the resources are audited. **Every hour
after this one must either close a commit or protect the score.** The
red team's conclusion applies unchanged: *past the oracle, more sophistication
has negative expected value.*

The Phase 2 blueprint (`10_.../14_PHASE2_RESOURCE_BLUEPRINT.md`) sets out four
parallel lanes, an hour-by-hour schedule anchored to T+ offsets from
**T0 = 2026-11-21 11:10 UTC**, seven gates with a stated response for each
failure, and the three sentences to remember at 03:00 tomorrow:

1. **One miss is 300 s. Never trade recall for speed.**
2. **Past the oracle, more sophistication has negative expected value.**
3. **The target is the oracle, and the tie-break is by submission time** — so
   submit the best validated candidate **early**, and at the cut-off pick the
   earlier entry if it is within 1.0 s of the best.


---

# APPENDIX — P04 addendum (seat A5's deliverables, and the labelling-environment result)

## What seat A5 contributed

| Deliverable | Where | Headline |
|---|---|---|
| The **hardware and compute plan** for the M4 Pro | `verify/hardware_compute_plan.md` (43 KB) | a copy-only Dockerfile, three Apple-Silicon mechanisms, the emulation trap, a T-72/T-24/T-2 h checklist, and **ten explicitly UNTESTED claims each with its experiment** |
| The **graph engineering map** | `verify/graph_engineering_map.md` (38 KB) | a real coverage→graph instrument, run over the 30 practice commits, that **measures** what each graph is worth — and an independent confirmation of our child-process blind spot from the other direction |
| The **Python 3.11 vs 3.13 question** | resolved by measurement | see below |

## The labelling-environment result — the most important measurement in P04

**Seat A5 recommended rebuilding the coverage map on Python 3.13** (ours is
3.11; the starter's image is `python:3.13-slim`). **We ran the experiment
instead, and the recommendation was withdrawn.**

| | CPython **3.11.2** (our shipped map) | CPython **3.13.15** |
|---|---|---|
| Suite result | **1620 passed, 1 skipped** | 1621 passed, 0 skipped |
| Coverage edges (test → line) | 2 551 597 | 2 524 991 |
| **Map scored by the official scorer** | **176.732 s — 0 misses** | **1891.546 s — 6 misses** |

`tests.json` lists exactly **1620** numbered tests and names
`test_variadic_iif_execution` in **`skipped`** — skipped *only* under 3.11
(the bundled sqlite3 predates variadic IIF). **The organisers' labelling
environment behaves like ours.** The 33 604 differing edges are concentrated in
`parser.py`, `generator.py` and `tokenizer_core.py` — interpreter tracing
behaviour, not a rounding detail.

**Consequences:** (1) **do not rebuild the map on 3.13** — it would have
replaced a 0-miss map with a 6-miss one, a **1 800 s** regression; (2) **our
container's Python version is irrelevant to correctness**, because our program
never runs a test — it reads `tests.json` and emits selections.

> **The transferable rule:** when a published artefact enumerates a set that a
> runtime would produce — a test list, a manifest, an index — **treat it as
> evidence about the runtime, and check it before optimising anything.**

## A5's independently-measured ranking of the graph options

| Rank | Option | Cost | Measured value |
|---|---|---|---|
| 1 | Fixture dependency graph | 20 min | 15 → 5 misses; **−2 980 s** (we have it) |
| 2 | Change-impact layer 2 (line → scope) | 1 h | enables scope precision (we have it) |
| 3 | Import-time state edge type | 2–3 h | 5 → 4 misses; **−300 s** (**adopt, P8e**) |
| 4 | Fork + `sys.monitoring` re-map | 3–4 h / 6 h | 4 → 0–1 misses; **−1 200 s** (highest ceiling, riskiest) |
| 5 | Full fork re-map of the suite | 6 h | same, more robust |
| 6 | Import graph | 75 min | **0 — REJECTED** (selects everything) |

**A5's sharpest line, which we adopt:**

> "even 1 miss costs 300 s, so the leaderboard's best scores imply **0 misses
> and a very tight selection**; the competitive goal is therefore not 'few
> misses' but **exactly the failing set, every time**."

## The P04 artefacts

`10_RWX_CAPABILITY_AND_RESOURCE_MAPPING/` — 15 files: the executive summary,
the nine-part mapping, the **30-skill audit CSV** (with licences and an
honest "not installed" availability class), the model-allocation matrix, the
seven-agent responsibility matrix, the plugin/tool inventory, the harness map,
the **graph engineering map**, the research resource map, the **hardware and
compute plan**, the development-vs-product separation, the **capability→
requirement matrix CSV** (27 rows, every one with a measurable benefit and a
verification method), the integration costs, the resource risk register, and
the **Phase 2 resource blueprint** (four parallel lanes, an hour-by-hour
schedule anchored to T+ offsets, seven gates with a stated response for each
failure, and the three sentences to remember at 03:00 tomorrow).
