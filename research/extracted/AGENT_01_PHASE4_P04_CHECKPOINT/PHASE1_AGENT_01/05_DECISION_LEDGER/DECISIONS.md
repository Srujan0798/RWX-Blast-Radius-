# DECISION LEDGER — AGENT_01

Format: decision · alternatives · supporting evidence · rejected · reason ·
**conditions for reconsideration**. Decisions are never deleted; a reversal is
a new row that supersedes an earlier one.

---

## D1 — Track A (RWX "Blast Radius") is the primary; Track B is the backup; Track C is not selected

**Alternatives:** B primary, C primary, build all three.

**Supporting evidence**
- Weighted scorecard **84.3 / 65.3 / 55.5** (weights per the master protocol).
- Track A's risk is the only one of the three that is **tunable**: a missed
  test costs 300 s, but extra test seconds can be spent to buy down
  uncertainty on the specific commits we are unsure about. Track B's cliff is a
  step function (one wrong row ⇒ zero) with no such dial.
- Track A is the only track with an **exact, instant** feedback loop: the
  organisers' own scorer, 30 labelled commits, and our reproduction of their
  test collection byte-for-byte.
- The **winning gap is 16–19 % above a perfect oracle**, not 10× above the
  baseline — so the contest is a precision contest, and precision is exactly
  what our graph engineering (Mode 6) produces.
- Track B's correctness objection is **solved** (INTEL-004), but its remaining
  gap is an **order-of-magnitude native rewrite** (0.63 s ⇒ 2.9 GB/s).
- Track C's deciding quantity is **97 % third-party kills** (INTEL-005).

**Rejected:** B primary — a correct-but-10×-slow entry scores nothing, the
same cliff as Track A but harder to escape. C primary — the deciding metric
is mostly outside our control, and the board is mostly noise.

**Reason:** the binding constraint is *decision quality per hour*, and only
Track A rewards the capability we actually have.

**Conditions for reconsideration (any one is sufficient)**
1. **T+12 h** — the coverage map is not complete and verified against all
   1620 numbered tests.
2. **T+16 h** — the held-out mutation set shows a non-zero miss rate for the
   minimal policy **and** the insurance policy cannot bring it to zero at
   < 15 % overhead. A 300 s penalty per miss makes a non-zero miss rate fatal
   regardless of the score.
3. **T+18 h** — the sample score is worse than ~185 s (below the current
   top-20 on the practice board) *and* we are prepared to write the native
   Rust pipeline for Track B.
4. **Any mechanical failure** of the submission path (repo not public, image
   does not build in 10 min on `linux/amd64`, repo > 20 MB, run > 3 min,
   output rejected) that cannot be repaired within 90 minutes.

**Switching to Track C is not a recovery.** Its switch condition is: *the
local FFA self-play harness shows our bot beating the coordinated house squad
by ≥ 2 placement points.*

---

## D2 — Coverage-based selection, not import-graph reachability, not ML prioritisation

**Evidence:** import-graph reachability measures **4524.228 s** and still
misses. File-level selection measures **451.4 s** at one worker (256.5 s at
the optimal split). A ranker cannot help a **flat per-commit** penalty: a
top-1 ranker that misses costs the same 300 s as a random selector.

**Reason:** coverage is *sound* (it cannot produce a false negative); its
false positives are what we pay for soundness, and they cost milliseconds.

**Reconsider if** a soundness gap is found in the coverage map.

---

## D3 — Select at **test** granularity, never at file granularity

**Evidence:** file-level oracle **256.5 s** vs test-level **94.351 s**, both
with zero misses — a 2.7× difference, entirely precision.

**Reason:** recall is worth 300 s per commit and precision is worth
milliseconds, so once recall is guaranteed the whole remaining budget goes to
precision.

---

## D4 — Choose the worker count per commit to minimise `max_load + 2000·W`

**Evidence:** on the same oracle selection, per-commit optimal `W` gives
**94.351 s** against **107.194 s** for a fixed single worker — a **12.8 s
(12 %)** improvement that requires no better map, only a cost model that is
already written down in `SCORING.md`.

**Reason:** the 2 s fee dominates small selections; break-even is a makespan of
2 s, so most commits must use one worker.

**Reconsider if** the selected sets become much larger.

---

## D5 — Build the coverage map **once, locally**, and commit it as a plain file

**Evidence:** the build limit is 10 minutes; our coverage build takes
**36–40 minutes**. The rules explicitly permit committing maps: *"A map you
make once and commit builds in seconds."*

**Reason:** a build-time map is a coin flip on every one of ~30 submissions;
a committed map builds in seconds.

**Reconsider if** the team's M4 Pro cannot produce the map inside the time
budget — in which case we buy the map differently, not by building it in the
Dockerfile.

---

## D6 — Ship the pinned sqlglot source inside the repository

**Evidence:** 3.5 MB of Python against a 20 MB cap; the whole tree is
**5.1 MB**.

**Reason:** the source is what lets the runtime reconstruct the *patched*
file, detect a **syntax error** (an import error is the one failure mode a
coverage map cannot see), classify a changed line's scope, and derive the
exact fixture→test map.

**Reconsider if** the total exceeds 20 MB.

---

## D7 — Submit the first credible candidate **early**

**Evidence:** the final tie rule — *"a score at most 1 second behind the best
counts as equal to it: those entries rank by when each was submitted, earliest
first."*

**Reason:** a timestamp is a free option. If the band engages we win the
tiebreak; if it does not, the early submission cost nothing.

**Constraint:** never let a weak submission consume one of the ~30 hourly
slots; the submit / do-not-submit decision is recorded in the benchmark ledger.

---

## D8 — Build our **own** held-out commit set

**Evidence:** the 30 practice commits are synthetic mutations of the pinned
tree, and the final has *"kinds of change not in practice."* 30 labelled
commits cannot measure a 60-commit generalisation gap.

**Method:** mint our own mutations across ≥ 12 kinds and label them with the
**real test suite** (`brkit/oracle_run.py`), not with our own reasoning.

---

## D9 — Confidence-tiered insurance, not a fixed policy

**Evidence:** one miss = 300 s = **2.9× the whole suite**. Insurance costs
seconds.

**Tiers:** T0 exact coverage hit → minimal selection · T1 file/function scope
→ the whole affected test file(s) · T2 unknown file, new module, test-file
edit, or an unparseable patched file → **all tests**.

**Reconsider if** the held-out miss rate is non-zero even at T2 — which would
mean an unmodelled patch kind, and the correct response is to re-read the
official *"What fails means"* clause, not to add more tests.

---

## D10 — No agent framework; a ~250-line orchestrator over model CLIs

**Evidence:** the harness review concluded that iteration rate, not framework
sophistication, decides a 34-hour sprint. A 2-hour framework build is a
2-hour loss.

**Borrowed, not adopted:** progressive-disclosure `AGENTS.md`; gates whose
error messages carry remediation; minimal blocking gates; Qwen's Arena/Goals
semantics; mini-swe-agent's minimalism; Aider's ranked dependency map.

**Rejected:** LangGraph, Temporal, DSPy, Agentless, OpenHands, Hermes, DeepSeek
Harness, Grok Build as frameworks (their CLIs are fine as **model executors**).

---

## D11 — Rebuild the map with **branch coverage** next

**Evidence:** coverage records only a statement's *first* line, so for `2haz`
— a change to the condition of a wrapped assignment in the base `Dialect`
class — the map attributes the whole assignment's 1593-test coverage. Branch
arcs give per-continuation-line attribution (86 tests for that line).

**Reason:** one 40-minute rebuild attacks the single most expensive remaining
commit (36.8 s of a 238 s total).

---

## D12 — Attribute a dialect's class attributes to the dialect's **users**, not to every importer

**Evidence:** measured, the dialect rule is worth **130 s** on the sample set
(398.9 s → 268.2 s) with **no new miss**.

**Method:** `brkit/build_dialect_map.py` — the dialect's own test file plus
every optimizer fixture that declares `# dialect: <name>` (910 snowflake,
524 bigquery, 212 duckdb, 24 tsql markers).

**Reconsider if** a dialect has no index; then fall back to file-level coverage.

---

## D13 — Keep the Shopping Sessions pipeline warm, at low intensity, from hour 0

**Evidence:** the red team's "delay trigger" objection — a switch at T+18 h is
not a recovery, it is a panic with a Docker build in it.

**Reason:** a warm backup means a switch is a *continue*, not a *start*. The
correctness work is already done (36/36, 8/8 seeds); the only cold part would
be the native rewrite, which is the acknowledged cost of switching (D1.3).

---

## D14 — Issue **no** first-place probability

**Reason:** the field is dense, the final is unseen, and a probability without
an error bar is the easiest way to make a whole dossier worthless. We publish
a ranking with reasons, a falsification condition, and a measured gap.

---

# P02 APPENDIX — decisions taken on the official-intelligence pass

## D15 — The P02 evidence taxonomy supersedes the P01 taxonomy

**Decision:** use P02 §16's six classes (VERIFIED FACT / CROSS-VERIFIED /
INFERENCE / HYPOTHESIS / UNRESOLVED / REJECTED) for all P02 and later work,
with the mapping recorded in `03_RESEARCH_METHODOLOGY/EVIDENCE_STANDARD.md`.

**Note the weakening:** P01's *INDEPENDENTLY VERIFIED* becomes P02's
*CROSS-VERIFIED*, which means "confirmed by two methods", **not** "confirmed
by two parties". Our Track A numbers are CROSS-VERIFIED (our arithmetic vs
the organisers' `score.py`) and NOT independently reproduced by a second
party. **The A2/A3 verification passes are the control that closes this.**

## D16 — The fixture → pytest-function map is a PERMITTED artefact

**Decision:** ship it, and make the argument auditable rather than merely
argued.

**Reasoning:** the sharpest available test is *"can this artefact be built
without ever seeing a patch?"* The fixture map can — it is a property of the
pinned tree's own test framework — and the organisers explicitly permit
"fixture maps". The prohibited category is a table *from a patch or from a
kind of edit* *to the tests it breaks*.

**Risk:** "Top entries are read", and a human reviewer could misread it.
**Mitigation:** (a) ship the generator script; (b) state in the README that
the map is a function of the pinned repository alone; (c) make the README
show that nothing in the repo is keyed by a patch. See
`08_.../06_ALLOWED_AND_PROHIBITED_ANALYSIS.md` §6.5 and §6.7.

**Reconsider if** the A3 independent judgement disagrees, or if the
organisers say otherwise (U3).

## D17 — The empty answer `[]` is used only for provably-inert changes

**Decision:** output `[]` only when every changed line is a comment that is
(a) not inside a docstring's text and (b) not a directive comment.

**Reasoning:** the rules warn that a comment change is "not promised to be
harmless", and the asymmetry is 300 s against ~2 s — a 150:1 ratio favouring
one extra test. A comment at a docstring's *first* line is inert (Python's
compiler ignores comments, so the string remains the first statement); a
comment *inside* the docstring's text changes `__doc__`.

**Reconsider if** the held-out set shows a miss on a comment-only commit.

## D18 — Submit early, and pick the EARLIER entry when two are within 1 second

**Decision:** the first credible candidate is submitted within hours of the
selector passing the golden gate, and the final pick is made under the 1-second
band rule — the earlier entry wins a tie.

**Reasoning:** the band is a free option (worth first place if it engages,
worth nothing if it does not). The only cost is a submission slot, which is
protected by the submit / do-not-submit gate.

**Reconsider if** the practice board's top-10 spread widens beyond ~10 %,
which would suggest the final spread will too and the band will not engage.

---

# P03 APPENDIX — decisions from the competitive-intelligence pass

## D22 — The competitive target is the ORACLE, not the leader

**Decision:** aim for ≈**125.9 s scaled** (the oracle floor), not for the
leader's 131.5 s, and treat the leader's 5.7 s of headroom as *their* problem,
not the finish line.

**Reasoning:** the leader is 5.7 s above the floor; we are 109.7 s above it.
Closing our gap lands us at 125.9 s — *ahead* of today's leader — and then the
1-second tie band decides. Aiming at the leader's current number would make
us chase a moving target (≈5 s/hour) and stop one step short of the floor.

**Consequence:** the plan switches from "add precision" to "stop and bank"
once the floor is reached (§11 of the P03 dossier).

## D23 — Publish a **stability** property, not only a best score

**Decision:** our own objective is the **worst case over our held-out
mutations**, not the best practice score.

**Reasoning:** the board is a best-of-N per team with **no submission
history**, and 3.8 % of runs are rejected. A leader's 131.5 s may be the
maximum of several draws from a method with real variance; the final scores
**one commit per team**, so the variance advantage disappears. A method with a
tight per-commit distribution is worth more on the final than its practice
score suggests.

**Reconsider if** the held-out set shows our per-commit spread is wide.

## D24 — Never submit an unvalidated output

**Decision:** the official `score.py` must accept our output locally, with
zero rejection codes, before every submission.

**Reasoning:** measured rejection rate ≈3.8 % of all runs; a rejection never
changes our best score but **does consume one of our hourly slots**. With
~28 slots and a 28-hour clock, a wasted slot is ~4 % of our iteration budget.

## D25 — Assume the submission-rate limit may be raised, and probe it once

**Decision:** plan for 1/hour, but **probe** a second submission in an hour
deliberately, with a validated output, once we have a candidate.

**Reasoning:** 177 telemetry samples show queue depth 0 in 168 of them,
utilisation 27–50 %, a median queue wait of 180 ms and zero infrastructure
failures — while the track page states the limit is raised *"if the queue stays
short"*. A successful probe doubles our iteration budget; a rejected probe
costs one slot and, per §5.4, nothing else.

## D26 — Treat the visible board as a **sample**, never as the population

**Decision:** every competitive statistic is labelled as "visible sample of
50 of 162"; we never claim the complete ranking.

**Reasoning:** there is no pagination and no API; the payload contains exactly
50 rows per board. The visible sample is the **top** 50, so its median is a
*lower bound* on the population median and its spread is *understated*.

## D27 — There is no safe-but-slow strategy; precision is the only competitive posture

**Decision:** do not adopt a conservative fallback selector as a hedge.

**Evidence (measured, official scorer):** running every test ≈1614 s scaled;
running the whole failing file(s) ≈342 s scaled; running the failing test and
its file ≈602 s scaled; the oracle ≈125.8 s. **All the conservative options
land outside the visible top 50.** Conservative selection loses slowly rather
than safely.

---

# P04 APPENDIX — decisions from the capability/resource pass

## D28 — Our own artefacts are the capability; the skill catalogue is an aid, never a dependency

**Decision:** every capability in the capability→requirement matrix is either
**ours** (a `brkit/` script, a committed map, or the golden gate) or
**explicitly unverified** (a public skill, `PUBLICLY AVAILABLE`, not installed).

**Reasoning:** the product is a data artefact; a skill could have helped build
it but cannot replace it, and **nothing in the catalogue may become a runtime
dependency of the container** (no network, CPU seconds scored, 20 MB cap).

## D29 — Four skills are permanently excluded from our repository

**Decision:** `Karpathy Skills`, `Agent Skills`, `Anthropic Skills` and
`OpenMontage` are never vendored — no LICENSE file, no root LICENSE, or
AGPL-3.0 respectively. Our competition repo is MIT.

**Reasoning:** the competition requires MIT; copying or vendoring
default-copyright or AGPL code into it is a licence violation regardless of
whether the code is useful.

## D30 — The orchestration is a ~250-line script, not a framework, with a 2-hour hard cap

**Decision:** building the harness is capped at **two hours**; past that the
orchestrator is abandoned and the five state files carry the load.

**Reasoning:** in a 28-hour window the binding constraint is iteration rate.
A framework makes it worse, not better. Six transferable ideas are borrowed by
name (progressive-disclosure `AGENTS.md`, remediation-carrying gates, minimal
blocking gates, Arena/Goals semantics, mini-swe-agent minimalism, Aider's
ranked dependency map) and no framework is installed.

## D31 — Phase 2 runs as four parallel lanes behind one gate, and the list is cut if needed

**Decision:** L1 coverage (branch rebuild), L2 graph (the two mechanisms), L3
test (held-out ground truth), L4 systems (image + compliance email + final
packaging); A4 merges behind the golden gate; A1 owns scope and the final
pick; A7 attacks independently.

**Cut order if only three lanes fit:** (1) held-out ground truth, (2) the
branch rebuild, (3) packaging and first submission. **Never** cut: the
compliance email or the first submission.

**Reasoning:** the total remaining work prices at ≈12–14 single-agent days
against a 28-hour window, so serial execution is arithmetically impossible and
the *scope* must be cut, not the parallelism.

## D32 — Never copy a competitor's code; techniques are fair, code is not

**Decision:** the public `jklein07/blast-radius` implementation is a
**technique reference only**. Every mechanism we ship is implemented by us from
the pinned commit, and the README shows our own provenance for every artefact.

**Reasoning:** the rules disqualify a duplicate repository and say top entries
are read and explained. A result we cannot explain line-by-line is a result we
cannot defend — and a disqualification is worth zero.
