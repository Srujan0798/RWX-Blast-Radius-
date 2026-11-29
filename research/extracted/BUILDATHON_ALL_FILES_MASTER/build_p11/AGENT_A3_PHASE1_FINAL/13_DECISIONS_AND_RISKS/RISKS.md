# RISK REGISTER — AGENT A1

AGENT: A1 | PROTOCOL: P01 | VERSION: 1.0 | DATE: 2026-11-21
SCALE: Likelihood and Impact on L/M/H. Review each protocol. Owner: A1 unless noted.

---

R-001 | RULE AND PAGE VOLATILITY
Live event; rule text, limits, and leaderboards can change hourly.
L: M | I: H
Mitigation: V5/V9 re-verification each protocol; snapshots as evidence of record (D-006).
Status: OPEN.

R-002 | PROTOCOL CADENCE VS EVENT CLOCK — CRITICAL
Approx 33 h remained at access (F-001). An eleven-protocol leisurely cadence cannot fit;
decision-critical intelligence (leaderboards, scoring semantics) is already partially
captured. If the council spends days on P02-P08, the submission window closes first.
L: H (if cadence unchanged) | I: H (mission failure)
Mitigation: escalated to orchestrator with compression recommendation (D-007, INTEL_001
Section 0). A1 keeps all lane outputs executable at hours-scale granularity.
Owner: A1 to escalate; ORCHESTRATOR to decide.
Status: OPEN — ESCALATED.

R-003 | RWX ANCHORING BIAS (COUNCIL-WIDE)
Principal pre-locked RWX; agents may inherit the anchor and under-investigate Shopping
Sessions and Mech Royale.
L: M | I: H
Mitigation: charter Prime Directive 1; question bank forces equal-depth per track; A1
treats RWX as H-TRACK-RWX-01 with zero inherited weight.
Status: OPEN.

R-004 | HARDWARE PARITY (arm64/macOS DEV vs linux/amd64 EVAL)
All three tracks build and score on linux/amd64; absolute budgets (RWX 3-min batch,
Mech 50 ms ticks) punish architectures that differ from the dev box.
L: H (if unmitigated) | I: H
Mitigation: Docker --platform linux/amd64 from first build; margins (e.g., Mech target
< 40 ms); trust only official-scorer numbers for absolute claims.
Status: OPEN.

R-005 | FEEDBACK OPACITY (RWX)
Practice feedback gives miss COUNT but never WHICH commits; stdout is unseen. Strategy
iteration is blind at the commit level; local scorer + sample set is the only ground
truth.
L: H (structural) | I: M
Mitigation: P09 POW design must maximize local-scorer coverage; submission budget (1/h)
must be reserved for hypothesis-level validation, not debugging.
Status: OPEN.

R-006 | DUPLICATED RESEARCH ACROSS SEVEN AGENTS
Parallel lanes may repeat work or produce conflicting claims.
L: M | I: M
Mitigation: A1 question bank Q-A1-xx; scope matrix in RESPONSIBILITIES; conflicts logged
not averaged (V4); orchestrator resolves at merges.
Status: OPEN.

R-007 | PLACEHOLDER OR TEMPLATE LEAKAGE INTO DELIVERABLES
Template artifacts (unfilled brackets, leftover task markers) surviving into the ZIP would
contaminate the council's evidence base.
L: L | I: L
Mitigation: automated scan executed before ZIP sealing (see EXECUTION_HISTORY).
Status: MITIGATED AT P01 (scan passed; re-run each protocol).

R-008 | UNSEEN-CHANGE GENERALIZATION (RWX FINAL)
Finals include "kinds of change not in practice" — selectors tuned to the 30 sample
commits' change distribution can fail exactly where it counts.
L: H | I: H
Mitigation: P05/P07 must include change-kind coverage analysis; P09 must test on
synthetic patches beyond the sample distribution.
Status: OPEN.

R-009 | SHOPPING LEADERBOARD DATA GAP
Board not captured at first fetch; competitive depth for Shopping Sessions unknown
while the other two tracks' boards are captured. Asymmetric intel could bias track
comparison.
L: L (one re-fetch fixes) | I: M
Mitigation: re-fetch at P02 (Q-A1-05, F-106).
Status: OPEN — action registered.

R-010 | TIE-RULE EARLINESS EXPLOITATION BY COMPETITORS
RWX final counts scores within 1 s of the best as tied, ranked by earliest submission.
A rival who reaches an equal score earlier wins. Late-event score-chasing can lose to
earliness.
L: M | I: L-M
Mitigation: submission-timing strategy in P07/P09; earliest competitive submission
should land once a defensible score exists.
Status: OPEN.

---

## P02 updates (append-only)

R-009 STATUS UPDATE | 2026-11-21 | RESOLVED. Shopping leaderboard captured (S012b):
163 teams, best 0.89 s, top cluster 0.89-1.48 s. Asymmetric-intel risk closed.

R-011 | 2026-11-21 | SHOPPING FRONTIER RECALIBRATION — NEW
The visible best (0.89 s on ~20M practice events) is ~193x under the 172 s baseline;
the "generous hardware" track is in fact a deep-optimization race where the top cluster
is separated by hundredths of seconds. Winning requires near-floor engineering (engine
choice, parallelism, IO) AND flawless edge-case correctness.
L: n/a (fact) | I: HIGH for win-probability modeling (P07 input).
Mitigation: P09 engine bake-off on the dev set; P07 feasibility math with measured numbers.
Status: OPEN.

R-012 | 2026-11-21 | RWX AUDIT EXPOSURE — NEW (sharpened from F-041)
"Top entries are read" + the banned-table rule means a compliant-but-aggressive selector
could be judged at the boundary (answer-derived tuning gray zone, A-A1-07 residual).
L: M | I: H (DQ of a winning entry is total loss)
Mitigation: product uses only pinned-commit maps + live analysis; document the derivation
chain of every baked constant; P10 red-team the boundary before submission.
Status: OPEN.

R-002 STATUS UPDATE | 2026-11-21 | STILL OPEN, CLOCK NOW ~32 H to 16:00 UTC cutoff.
P02 was executed immediately after P01; compression recommendation stands (P03 next,
single cycle; P04/P09 immediately behind).

---

## P02 v2.0 updates (append-only)

R-003 STATUS UPDATE | 2026-11-21 | RESOLVED-BY-DECISION. RWX anchoring-bias risk is moot:
the orchestrator locked the track (D-012). Residual converted to R-013.

R-011 STATUS UPDATE | 2026-11-21 | CLOSED-AS-MOOT (track excluded). Retained as
historical intel; Shopping frontier findings no longer influence decisions.

R-013 | 2026-11-21 | SINGLE-TRACK COMMITMENT RISK — NEW
The council is now fully committed to RWX against a live frontier of 149.7 s (164 teams,
snapshot). Winning requires beating the best under the 300 s miss asymmetry with
generalizable, audit-safe selection. No fallback track exists.
L: n/a | I: H (mission)
Mitigation: P07 must produce >=2 technically distinct selector hypotheses; P09 must
validate on the local scorer early; submission earliness strategy for the tie band.
Status: OPEN.

R-012 STATUS UPDATE | 2026-11-21 | REINFORCED. v2.0 Section 8 confirms the compliance
boundary is critical-path; conservative readings adopted (06 G-1..G-3); P10 red-team
scheduled before any submission.

---

## P03 updates (append-only)

R-002 STATUS UPDATE | 2026-11-21 ~10:00Z | STILL OPEN, CLOCK NOW ~30.0 H to 16:00 UTC cutoff.
P03 executed in a single immediate cycle as recommended. Compression recommendation stands:
P04/P09 must run immediately behind P03; intelligence collection has reached diminishing
returns (red-team argument R6 in 09_/11).

R-008 STATUS UPDATE | 2026-11-21 | REINFORCED WITH EVIDENCE. Final-eval mechanics now
fully documented (09_/09): unseen commits ~1.5x with unseen kinds, 5 runs idle machine,
deliberate final-entry selection. Frontier teams publicly practice held-out mutant
validation (shrapnel VALIDATION.md). The +300 s asymmetry makes recall the decisive risk.

R-014 | 2026-11-21 | FRONTIER MOBILITY RISK — NEW
The practice frontier is moving faster than planning cycles: best changed hands 4x in 3.1 h
(149.7 -> 146.3 -> 138.1 -> 136.1 -> 131.5); 61 teams joined in 2.4 h (164 -> 225). Static
targets go stale within hours. A plan built against 131.5 is already obsolete.
L: H | I: M (mis-set targets waste submission slots)
Mitigation: plan against a projected FINAL frontier (<= ~125 s); re-poll standings before
each submission decision; treat practice rank as a confidence signal only.
Status: OPEN.

R-015 | 2026-11-21 | DOCUMENTED SUB-LEADER HEADROOM — NEW
Public repo shrapnel claims 113.9 s locally (non-default config, container-unverified,
held-out validation pending) vs the current leader 131.5 s. If it container-scores and
generalizes, the final frontier may be well below the practice frontier.
L: M | I: H (win-probability model)
Mitigation: treat 113.9 as plausible-not-proven; engineer to sub-120 with proven recall;
monitor that repo for config/verification updates before the cutoff.
Status: OPEN.

R-016 | 2026-11-21 | TIE-BAND TIMING DEPENDENCY — NEW
The final's 1-second tie band converts equal work into earliness contests. A team that
reaches its best score late loses rank to earlier equals. Submission scheduling is now a
first-class strategic variable, not an afterthought.
L: H (structural) | I: L-M
Mitigation: D-016 ladder (early defensible submission; later improvements kept separate;
deliberate final-entry selection by robustness).
Status: OPEN.

---

## P04 updates (append-only)

R-002 STATUS UPDATE | 2026-11-21 ~11:30Z | STILL OPEN, CLOCK NOW ~28.5 H to the displayed
16:00 UTC cutoff. P04 executed immediately behind P03 (compression plan holding). Phase 2
blueprint (10_/14) is timeboxed to the remaining window; T0 blockers identified.

R-019 | 2026-11-21 | DEADLINE TIMESTAMP DISCREPANCY — NEW
Track page prop reads 2026-11-22T17:00:00+00:00 while the displayed close is
11:00 -05:00 = 16:00 UTC (S030 re-verification). A 1-hour ambiguity on a hard cutoff is
mission-critical: earliness strategy (D-016) and final-entry scheduling depend on it.
L: M | I: H (missed cutoff = zero; wasted buffer = rank loss)
Mitigation: D-021 margin policy (treat 16:00 UTC as authoritative; final entry targeted
>=2 h early; no new work inside the last 3 h); monitor for official clarification.
Status: OPEN.

P04 RESOURCE RISKS NOTE | 2026-11-21 | Resource-integration risks (supply-chain mirrors,
proxy interception, license contamination, local-timing overconfidence, catalogue gaps,
memory contention, sandbox recycling) are registered as RES-01..RES-14 in
10_RWX_CAPABILITY_AND_RESOURCE_MAPPING/13_RESOURCE_RISK_REGISTER.md and are
cross-linked here rather than duplicated; RES-08/R-004 and RES-09/R-019 are the same
underlying exposures viewed from the resource side.

## P05 updates (append-only)

R-002 STATUS UPDATE | 2026-11-21 ~12:20Z | STILL OPEN, clock ~27.5 h to the displayed 16:00 UTC cutoff. P05 executed immediately behind P04 (compression plan holding); five research investigations completed in one cycle; Phase 2 experiment queue (11_/16) is timeboxed and gate-gated for the remaining window.

R-020 | 2026-11-21 | RESEARCH TRANSFER VALIDITY — NEW
All quantitative RTS evidence comes from other projects/languages (Ekstazi/STARTS Java; NameRTS 10 Python projects NOT including sqlglot). Import-collapse (EkstaP 7.42% skipping band), skipping rates, and safety behavior may differ materially on the pinned sqlglot.
L: H (unmitigated) | I: M
Mitigation: E-00 pin reproduction + E-01/E-02 measurement-first queue; no paper number enters a threshold; calibration corpus E-04 on self-generated ground truth.
Status: OPEN.

R-021 | 2026-11-21 | LICENSE CONTAMINATION EXPOSURE — NEW
NameRTS = Apache-2.0 with UNFILLED copyright line (attribution target indefinite); vitsalis/PyCG has NO license (all-rights-reserved); STARTS = NCSA. Any vendored code would contaminate the MIT-release requirement and audit posture.
L: M (if unmanaged) | I: H (disqualification-grade)
Mitigation: D-028 zero-vendoring posture; independent re-implementation from papers; license audit file 11_/13; build-time tools limited to clean licenses (UQ-11 pending).
Status: OPEN — posture adopted, audit continues at integration.

R-022 | 2026-11-21 | GRANULARITY GAP (FILE-LEVEL SAFETY VS PER-TEST PENALTY) — NEW
Research safety metrics are predominantly file-level (NameRTS SafeR); the RWX penalty is per-commit on ANY missed failing test. Function-level misses inside unselected files are the exposure channel.
L: M | I: H
Mitigation: file-level selection is conservative in the right direction (selecting a file runs ALL its tests); refinement (E-06) never shrinks membership below file-level; trigger registry (E-05) covers dynamic constructs; gate E-08 only when all layers empty.
Status: OPEN.

R-023 | 2026-11-21 | BUILD-TIME PROBED-RUN BUDGET — NEW
Optional critical-function pruning (H-10/E-03) needs one probed full-suite execution inside the 10-min/4-CPU build; overhead multiplier unknown (NameRTS reports 10.04% total overhead on its corpus but absolute build feasibility on the pin is unverified).
L: M | I: L (optional feature)
Mitigation: E-03 feasibility gate; fallback = E-02 static-core configuration (44-48% skipping band retained) documented as the default posture.
Status: OPEN.

## P06 updates (append-only)

R-002 STATUS UPDATE | 2026-11-21 ~14:0xZ | STILL OPEN, clock ~25.5 h to the displayed 16:00 UTC cutoff.
P06 executed immediately behind P05 (compression plan holding); the P06 output is operating machinery for
Phase 2, not additional collection. Council cadence and install procedures are pre-budgeted to fit the
window (12_/16, 12_/17).

R-024 | 2026-11-21 | COUNCIL TOKEN BURN — NEW
Multi-agent sessions consume ~15x chat tokens (Anthropic measured, S042); unbounded council use would
eat quota and wall-clock without decision value.
L: M | I: M
Mitigation: D-030 caps (4-6 sessions, agenda-gated convening, <=2 drafts + 1 adjudication each); value
measurement with session-reduction trigger after two no-delta sessions (12_/13 Section 6); budget guard
--max-budget-usd on batch runs.
Status: OPEN.

R-025 | 2026-11-21 | MODEL MONOCULTURE (COUNCIL DEGENERACY) — NEW
If the principal supplies no second model family, "independent" council drafts share one model family:
correlated reasoning failures are exactly what the council exists to prevent; cross-vendor diversity
evidence is DIRECTIONAL only (no direct panel study found; S042).
L: H (single-family likely) | I: M
Mitigation: degenerate-council rule (isolated contexts + divergent framing + correlated-failure
checklist, 12_/02 Mode 1); results labeled UNMEASURED-for-diversity; mutant-suite miss=0 remains the
binding backstop (a council approval never overrides a failed gate).
Status: OPEN — depends on OQ-01.

R-026 | 2026-11-21 | HOOK/SETTINGS MISCONFIGURATION BLOCKING THE LOOP — NEW
Claude Code hooks run with FULL user permissions and repo-committed hooks execute without a trust
dialog in -p/SDK sessions; a faulty PreToolUse deny or a stale worktree-path assumption can block all
lanes silently.
L: M | I: M
Mitigation: hooks are reviewed artifacts (any change = proposed ledger entry, 12_/12 Section 2);
hook paths read cwd from input JSON (worktree caveat encoded); disableAllHooks escape documented;
first-lane smoke at T0 exercises every hook.
Status: OPEN.

R-027 | 2026-11-21 | MEMORY DIVERGENCE (AGENT-INVENTED STATE) — NEW
With seven lanes and compaction, an agent could act on conversation-memory state that contradicts the
tree (duplicate work, conflicting constants).
L: M | I: M
Mitigation: F8 single-source-of-truth rules (12_/09 Section 3): briefs pass paths not recollections;
durable conclusions written to files BEFORE compaction; single-writer ownership; ledger merges central;
event log is the recovery truth (file 10).
Status: OPEN.

R-028 | 2026-11-21 | EXTERNAL MODEL ACCESS UNVERIFIED (ROUTING DEPENDENCY) — NEW
The routing plan's cross-family tiers, DeepSeek cheap-tier fallback, Hermes council lane, and Grok
Build all assume principal-supplied keys/accounts that do not exist in the record (all UNTESTED).
L: H (unconfirmed) | I: M (plan degrades, does not fail)
Mitigation: graceful degradation ladder (12_/03 Section 8: single-family tiers + degenerate council);
no protocol decision depends on unverified access; OQ-01/OQ-02/OQ-04 track resolution.
Status: OPEN — awaiting principal input.

## P07 updates (append-only)

R-002 STATUS UPDATE | 2026-11-21 ~15:0xZ | STILL OPEN, clock ~24 h to the displayed 16:00 UTC cutoff.
P07 executed immediately behind P06 (compression plan holding); P07 output is the design layer Phase 2
builds against; no further collection protocols are decision-critical — P08+ should not consume build time.

R-029 | 2026-11-21 | INTRA-FILE PRECISION VS SAFETY ON HEAVY FILES — NEW (P07 central trade)
Kit arithmetic: intra-file precision is worth ~216 simulated s per 40-commit batch (oracle 125.8 vs
file-oracle 342.0 est.), concentrated in the heavy-4 test files (84.7% of suite time). But refinement
inside those files is exactly where the miss channels live (uncovered branches, import cascades,
registry dispatch). A 300 s miss erases ~24 optimizer-file commits of savings.
L: M | I: H
Mitigation: refinement is legal only inside safety shells — union core (BULWARK), import-failure
insurance rule (whole-file importers on structural/import-risk patches), trigger registry, E-14
mutation corpus with misses=0 as a hard gate; LANCE variant corpus-gated, OFF by default.
Status: OPEN — resolved by E-14/E-17/E-18 outcomes.

R-030 | 2026-11-21 | BATCH-SIZE/SCALE AMBIGUITY (H-B1) — NEW
Practice batch is ~40 commits by arithmetic decomposition (40 x 40.349 = 1613.96 vs board 1614.1),
not 30; final ~60. If wrong, all x40/x60-scaled estimates (oracle 125.8/342.0 s, wall budget 4.5
s/commit, CPU targets) shift proportionally.
L: L (strong arithmetic) | I: M (target-setting, not design validity)
Mitigation: H-B1 falsification via E-20 (one instrumented practice submission); all estimates carry
the assumption label; relative economics (300 s asymmetry) are n-independent.
Status: OPEN — P09 decides whether a submission slot is spent on confirmation (UQ-24).

R-031 | 2026-11-21 | FRONTIER-TO-ORACLE PROXIMITY — NEW (diminishing returns + tie-band)
Practice frontier 131.5 s vs estimated test-oracle ~125.8 s (sample-mix assumption): top teams appear
to play near the floor. Remaining competitive margin = zero misses + intra-file precision + CPU thrift
+ 1 s tie-band earliness (earlier submission wins ties). A late, equal score loses.
L: H (structural) | I: M
Mitigation: D-016 earliness ladder reaffirmed — SENTINEL+PIVOT lands early; INTEGRAL only past gates;
final-entry selection by worst-case robustness; CPU cap D-038.
Status: OPEN — strategic, owned by orchestrator/P09.

R-032 | 2026-11-21 | SAMPLE-MIX ASSUMPTION IN CALIBRATION AND ESTIMATES — NEW
Oracle bounds, replay targets, and the gate calibration all lean on the 30-sample commit mix
(kinds: 16 code / 8 fixture / 3 multi / 3 comment; 12/30 zero-fail). The final batch's unseen kinds
may sit outside this support; calibration then misfires exactly where it matters.
L: M | I: H (gate miscalibration = empty-plan miss = 300 s)
Mitigation: E-17 unseen-kind stress corpus; final-build recalibration (E-10); conservative theta0
(2x safety factor); disable-on-thin-evidence; layered supersets as the structural answer.
Status: OPEN — binding gate at final build.

## P08 updates (append-only)

R-002 STATUS UPDATE | 2026-11-21 ~16:0xZ | STILL OPEN, clock ~23 h to the displayed 16:00 UTC cutoff.
P08 executed immediately behind P07 (compression plan holding); the blueprint is now implementation-
ready — P09+ should RUN the DAG (14_/17), not collect further.

R-033 | 2026-11-21 | MODULE-CONTRACT DRIFT DURING IMPLEMENTATION — NEW
Frozen contracts (14_/07) can drift under time pressure: an agent "temporarily" widens a schema or
hardcodes a policy constant, silently breaking M4/M5/M6 compatibility and the audit chain.
L: M | I: H (incompatible module implementations = integration failure at T-20)
Mitigation: CI import-linter (acyclicity) + contract tests in tests_unit/test_contracts.py; contract
change = new DECISIONS entry + downstream re-validation (P04 rule 4); protected-path deny hooks on
policy.py and maps/.
Status: OPEN — binding from T-02.

R-034 | 2026-11-21 | SCHEDULE COMPRESSION VS IMPLEMENTATION SCOPE — NEW
The 24-task DAG (14_/17) is sized for the remaining ~23 h window (R-002) but the T4/T5 refinement and
adversarial phases are the first casualties of slippage; scope creep on L2/LANCE polish would eat the
mutant-corpus gate (E-14) — the binding safety gate.
L: H (single-track live event) | I: H (unsafe submission or missed cutoff)
Mitigation: priority order fixed in 19_ §1 (drop T-23 breadth first, never T-21); T-19 backup
submission OFF critical path (D-016 earliness); stop rules 1-4 binding; gate failures fall back to
last green config (g7), never waived.
Status: OPEN — orchestrator monitors at each phase boundary.

## P09 updates (append-only)

R-002 STATUS UPDATE | 2026-11-21 ~16:4xZ | STILL OPEN, clock ~23 h to the displayed
16:00 UTC cutoff. P09 executed immediately behind P08: the validation methodology is
now specified (120 experiments, 7 gates) but execution is Phase 2 work — the critical
path is unchanged (14_/17) and the compression plan holds (cut order fixed by D-053).

R-035 | 2026-11-21 | LOCAL EVALUATOR DRIFT VS OFFICIAL SCORER — NEW
Our Phase 2 decisions all flow through tools/local_scorer.py; if it drifts from kit
score.py semantics (ms rounding, rule order, empty-worker drop, median-of-3, µs
rounding), every comparative conclusion is silently wrong.
L: M | I: H (all Stage E/G decisions corrupted)
Mitigation: E-21 100%-parity battery as a P0 gate; E-30 rejection-parity corpus;
any scorer change re-runs E-21 automatically (CI regression); kit score.py stays the
reference implementation.
Status: OPEN — binding from T0.

R-036 | 2026-11-21 | EXPERIMENT TIME-SINK VS EVENT CLOCK — NEW
120 specified experiments exceed the remaining window if run naively; benchmark
tourism (running P2/P3 while P0 is red) would burn the clock.
L: H (single-track live event) | I: M (lost differentiation, not lost validity)
Mitigation: D-053 P0-first + cut order; timeboxes per 15_/16 §1; stop rules
STOP-RULE-CLOCK (2× timebox = BLOCKED with recorded loss); AG-2 sequences, AG-4
enforces.
Status: OPEN — orchestrator monitors each timebox boundary.

R-037 | 2026-11-21 | SAMPLE-OVERFIT / PROHIBITED-MAPPING LEAKAGE — NEW
Calibration thresholds, trigger lists, or artifacts could silently encode the 30
sample commits' answers (a de-facto lookup table), which is prohibited (S009) and
would collapse on the final batch's unseen kinds (R-032).
L: M | I: H (disqualification risk + zero generalization)
Mitigation: E-91 triple audit (grep for patch ids/hashes; id-shuffle invariance;
artifact provenance chain); ground-truth policy (03_ §1); structural defenses
preferred over tuned thresholds; fold discipline E-86/E-87 (no tuning on failing
folds).
Status: OPEN — binding at every artifact build.

R-038 | 2026-11-21 | CPU MEASUREMENT INSTABILITY ACROSS RUNS — NEW
The scored CPU term is container-total user+sys; scheduler noise, import variance, or
host contention can move it run-to-run, flipping 1-2 s decisions inside the tie-band.
L: M | I: M (sub-optimal config choice; tie-band earliness degraded)
Mitigation: median-of-3 discipline (E-98); official-envelope-only measurements (E-85);
spread documented before threshold decisions; CPU budgets carry margins (10 s target /
20 s cap, D-046).
Status: OPEN — measured at E-98, revisit margin if spread > 2 s.

R-039 | 2026-11-21 | GROUND-TRUTH SCARCITY FOR GENERALIZATION CLAIMS — NEW
Only 30 official sample failing-sets exist; all other safety evidence is
self-generated (mutation/structural corpora). If the final batch's kinds sit outside
both the sample support and our corpus support, empirical misses=0 does not transfer.
L: M | I: H (a single unseen miss = 300 s)
Mitigation: structural defenses (tiers/unions/fallback) as the primary answer, corpus
evidence as secondary (04_ evidence classes); E-93 offline-only labeling prevents
rule breaches while widening corpora at build time; conservative theta0 and
disable-on-thin-evidence retained (E-08 lineage).
Status: OPEN — permanently open by nature; reviewed at final build (E-10 refresh).

## P10 updates (append-only)

R-002 STATUS UPDATE | 2026-11-21 ~17:3xZ | STILL OPEN, clock ~22 h to the displayed
16:00 UTC cutoff. P10 executed as analysis-only (no implementation time consumed); its
corrections re-scope Phase 2 work (COR-02/03/05/06/07 are new P0/P1 tasks inside the
existing DAG) — compression plan unchanged; cut order fixed by D-053.

R-040 | 2026-11-21 | CONTRACT-VOID EMITTER HAZARDS — NEW
missing_commit (fail-safe keyed on parsed commits instead of the /data/commits directory)
and unknown_test (number-keyed artifacts vs renumbered final tests.json) each VOID ALL
3 RUNS — higher consequence than any analysis bug.
L: M | I: H (submission voided)
Mitigation: COR-05 directory-first enumeration; COR-06 ID-keyed artifacts + live join +
number validation; E-108/E-146/E-149 batteries as gate g2.
Status: OPEN — binding from T-02 (M1 implementation).

R-041 | 2026-11-21 | EMPTY-PLAN GATE MISCALIBRATION — NEW
The gate is the only component that can produce a miss without an exception; its P07
threshold derivation used the wrong plan-cost constant (desk arithmetic C4).
L: M | I: H (+300 s per affected commit)
Mitigation: COR-03 re-derivation per defensive-plan class (θ0 band 0.33–1.67%); gate
default-OFF; never unconditional empty plans (ADV-14); E-08 lineage re-run + E-141/E-154.
Status: OPEN — binding before any gate enable.

R-042 | 2026-11-21 | SCHEDULER SUBOPTIMALITY (LPT-EXACTNESS CLAIM FALSE) — NEW
LPT is a 4/3-approximation; kit-data cost gaps up to 2,000 ms/commit; 21 W-argmin flips;
18.4 s/40 upper bound — small vs 300 s but larger than the frontier-oracle margin.
L: M | I: M (lost seconds, not lost safety)
Mitigation: COR-02 exact W≤2 bitset DP + pass-bounded local search; CPU < 5 ms/commit
budget; E-142/E-143 validate gap and cost.
Status: OPEN — binding at M8 implementation.

R-043 | 2026-11-21 | UNRESOLVED AUDIT READING OF NON-ENUMERATED ARTIFACTS (UQ-23 POSTURE) — NEW
A5/A6/A7 legality rests on a broad reading of S002 L47 that cannot be closed by us; an
adverse audit reading is a DQ-level unknown while the score cost of dropping them is
bounded and documentable.
L: UNKNOWN (adjudication) | I: H (DQ) vs M (documented score cost)
Mitigation: COR-08 pre-committed drop-ladder (A7→A6→A5; final posture = three enumerated
maps + arithmetic layers if any doubt at final build); derivation chains documented
in-repo; conservative default until adjudication.
Status: OPEN — permanently open until organizer adjudication; reviewed at final build.
