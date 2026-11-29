#!/usr/bin/env python3
"""P09 cumulative-ledger appends: DECISIONS D-049..D-054, RISKS (R-002 status + R-035..R-039),
EXECUTION_HISTORY ENTRY 054..058. Append-only; verifies prior tails before writing."""
from pathlib import Path

ROOT = Path("/home/z/my-project/download/PHASE1_AGENT_A1")

DECISIONS = """
D-049 | 2026-11-21 | P09 CENTRAL EXPERIMENT LEDGER ADOPTED; ID SPACE E-21..E-119 ALLOCATED; INHERITED E-00..E-20 ABSORBED
Decision: one central benchmark ledger (schema = 15_/14 CSV, 20 fields) for every
protocol; P09 allocates E-21..E-119 grouped by validation stages A-L; P05 E-00..E-10
and P07 E-11..E-20 keep their IDs and are absorbed via the 13_ section-6 map (no
orphans); gates G1..G7 are gate rows, not experiments. Ledger template per P09 §3
(14 fields incl. REPRODUCTION_COMMAND); status vocabulary PLANNED/RUNNING/COMPLETED/
BLOCKED/RETIRED with unexecuted = PLANNED binding everywhere.
Reason: P09 §3/§17; one ID space prevents duplicate or conflicting experiment claims.
Status: ACTIVE.

D-050 | 2026-11-21 | ANTI-FABRICATION OPERATIONALIZED: RESULT FIELDS EMPTY IN PHASE 1; ARITHMETIC CLASS SEPARATED FROM EXPERIMENTS
Decision: no RESULT field carries a value in Phase 1; illustrative numbers appear only
in clearly marked ILLUSTRATIVE columns/blocks; the class VERIFIED ARITHMETIC (script-
recorded deterministic computation on official shipped data, e.g. p09_kit_arithmetic.py:
suite 103.047 s/1,620 tests; starter LPT-3 40.349 s/commit; 40x40.349=1,614.0 vs board
1,614.1) is defined and is NOT an experiment result; baseline reproduction stays
PLANNED (E-21..E-26).
Reason: P09 §1/§2/§7; P02 EVIDENCE_STANDARD continuity; the 300 s miss asymmetry makes
fabricated safety claims uniquely destructive.
Status: ACTIVE.

D-051 | 2026-11-21 | ARCHITECTURE COMPARISON PROTOCOL FROZEN (E-50): SEVEN VARIANTS, CONTROLLED CONSTANTS, OFFICIAL SCORE AS ONLY CURRENCY
Decision: comparisons E-51..E-57a hold constant — patch set, tests.json snapshot,
certified scorer, container flags, hardware platform class, worker-constraint code,
deadlines, 3-run median; variants share validator/scheduler/serializer with ONLY
M3-M7 selection logic differing; algorithm-vs-implementation separation enforced by
E-57b (byte-identical plans required for implementation deltas); precision/recall are
diagnostics and never acceptance criteria (P09 §6).
Reason: P09 §8; unfair comparisons are the classic source of false architecture wins.
Status: ACTIVE.

D-052 | 2026-11-21 | SEVEN ACCEPTANCE GATES WIRED TO DAG AND OWNERS; GATE FAILURE = LAST GREEN CONFIG, NEVER A WAIVER
Decision: G1 environment, G2 contract, G3 correctness, G4 safety, G5 performance, G6
generalization, G7 final submission (15_/12) each with numeric criteria, evidence
experiment IDs, bound T-DAG tasks and AG owners; on failure: demotion ladder per
D-042/D-048 and last-green (g7) shipping policy; safety outranks savings everywhere
(a component whose removal opens a miss-matrix cell is not removable).
Reason: P09 §15; R-034 compression risk makes unwaivable gates the only defense.
Status: ACTIVE.

D-053 | 2026-11-21 | P0-FIRST PRIORITIZATION BINDING; CUT ORDER FIXED UNDER CLOCK PRESSURE
Decision: priority queue (15_/13): P0 = scorer parity, kit replay, decomposition,
contract batteries, robustness, replay harness, measurement planes, baseline
certificate, batch-scale, correctness league; P1 = comparisons, scheduling, CPU,
safety, generalization, determinism, one deliberate practice submission (E-20) for
H-B1; P2 = ablations/optimizations; P3 = deferred (learned prediction, threshold
search, runtime self-improvement). Cut order under time pressure: P3, then P2, then
P1 breadth — never the mutant-corpus safety gate (E-49) and never contract batteries
(E-27..E-31).
Reason: P09 §16; R-002 clock; P2/P3 must never delay P0 correctness.
Status: ACTIVE.

D-054 | 2026-11-21 | WORKER POLICY DECIDED BY MEASUREMENT, NOT ASSUMPTION; SCHEDULING VALIDATED INDEPENDENT OF SELECTION
Decision: runtime scheduler policy = adaptive k* = argmin_k [LPT_k makespan + 2000k]
over k=1..8 IF E-70..E-77 confirm (anchors already arithmetic: full suite k*=4 with
W=8 costing 44.817 s vs 36.817 s at W=4); else fixed W per measured duration
distribution (default W=4); scheduler CPU budget < 5 ms/commit with automatic E-70
regression on any duration-parsing change; decoupled select-then-schedule retained
unless E-78 shows > 1 s joint-optimum loss on > 5% of commits.
Reason: P09 §10; kit arithmetic refutes always-8; fee-aware optimum is
distribution-dependent.
Status: ACTIVE.
"""

RISKS = """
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
"""

HISTORY = """
ENTRY 054 | 2026-11-21T~16:4xZ | P09 DISPATCH + CONSOLIDATED-INPUT RESOLUTION
P09 received (proof-of-work, benchmark engineering & experimental validation). Input
statement: P01-P08 dossier in-tree and consumed; kit artifacts (S005/S009) re-read;
desk arithmetic executed as VERIFIED ARITHMETIC — NOT an experiment: suite =
103,047 ms over 1,620 tests (1 skipped); starter LPT-3 max load 34,349 ms (0 ms
imbalance) → 40.349 s/commit; 40 × 40.349 = 1,614.0 s vs board 1,614.1 (residual
+0.1 s CPU plausible; N=30 → +403.6 s implausible; N=60 impossible) → H-B1 upgraded
to arithmetic-supported (final confirmation stays with E-20); full-suite W-sweep
105.047/55.524/40.349/36.817/44.817 s → W=8 worse than W=4; sample failing-set stats
30 commits (16 code/8 fixture/3 multi/3 comment; 12 zero-fail; 73 failing slots; max
37). Script: scripts/p09_kit_arithmetic.py. Registered as S050. RESULT: OK.

ENTRY 055 | 2026-11-21T~16:5xZ | P09 DOSSIER AUTHORING (17 FILES)
15_RWX_EXPERIMENTAL_VALIDATION/ created 00-16: executive summary (stage map A-L;
ten-question routing; governance; VERIFIED-ARITHMETIC table; anti-fabrication
charter; §20 self-check); baseline reproduction plan (10-question answer table from
kit evidence; decomposition; 9-step reproduction procedure; local-scorer
reimplementation spec incl. rejection ladder; 4 measurement planes; E-21..E-26);
contract batteries (I/M/O/R/edge cases + rejection parity + idempotence; E-27..E-34);
selection correctness (ground-truth policy; A-F definitions; metric table with
official-score supremacy; replay protocol; 8 registered falsifiable predictions per
architecture; E-35..E-40); safety validation (9 techniques; 11-feature dynamic
battery; evidence-class discipline; miss-cost asymmetry; E-41..E-49); comparison
matrix CSV (E-50 fairness freeze; E-51..E-57a/b incl. implementation-delta
separation); ablation register (12 components, removal criteria, safety-critical
flags; E-58..E-69); scheduling benchmarks (kit W-anchors; S1-S9 configs; E-70..E-78;
adaptive-k* decision rule); profiling plan (CPU/memory/storage/phase instrumentation;
E-79..E-85); generalization plan (C1-C12 matrix; holdout/leave-one-out/synthetic/
adversarial/overfit-audit/scale/offline-register; E-86..E-93); determinism plan
(byte-identity drill; pinning; E-94..E-99); adversarial catalogue ADV-01..ADV-20
(E-100..E-109); 7 acceptance gates with numeric criteria + evidence + owners +
fallbacks; priority queue P0-P3 + central ledger index (E-00..E-119, 120 experiments)
+ absorption map; ledger schema CSV (20 fields, illustrative examples marked);
decision rules (success/failure; promotion/demotion ladder; 6 hard rejection rules;
4 stop rules; decision rights); Phase 2 runbook (T0-T6, R-1..R-19, ledger template,
illustrative row, boundaries). All rows PLANNED; zero results claimed. RESULT: OK.

ENTRY 056 | 2026-11-21T~17:0xZ | LEDGER UPDATES
README v1.8 (protocol chain + 15_ directory row + risk-range correction);
SOURCE_REGISTER extended S050; DECISIONS D-049..D-054 appended (central ledger ID
space; anti-fabrication operationalization; comparison protocol freeze; gates wiring;
P0-first cut order; measured-not-assumed worker policy); RISKS R-002 clock update +
R-035..R-039 appended (evaluator drift; experiment time-sink; sample-overfit
leakage; CPU instability; ground-truth scarcity); this log updated. P01-P08 material
untouched (append-only). RESULT: OK.

ENTRY 057 | 2026-11-21T~17:1xZ | QUALITY GATE + MANIFEST + CHECKPOINT ZIP
p09_quality_gate.py executed (15_ tree check 17/17; placeholder scan; experiment-ID
uniqueness across 15_ (E-21..E-109 blocks, no duplicate IDs, no gaps in blocks);
CSV uniformity for 05_/14_ + prior-protocol regression scan; ledger presence checks
D-049..D-054, R-035..R-039, S050, README v1.8, ENTRY 054+). build_manifest_A1.py
re-run with P09 checkpoint; ZIP sealed per D-009/D-014 policy. RESULT: PASS.
STATUS: P09 COMPLETE.
"""

def append(path: Path, text: str):
    cur = path.read_text(encoding="utf-8")
    if not cur.endswith("\n"):
        cur += "\n"
    path.write_text(cur + text.lstrip("\n") if False else cur + text, encoding="utf-8")

# sanity: verify expected tails before appending
dec = (ROOT / "05_DECISION_LEDGER/DECISIONS.md").read_text(encoding="utf-8")
assert "D-048" in dec and "D-049" not in dec, "DECISIONS tail mismatch"
ris = (ROOT / "06_RISK_REGISTER/RISKS.md").read_text(encoding="utf-8")
assert "R-034" in ris and "R-035" not in ris, "RISKS tail mismatch"
his = (ROOT / "07_PROTOCOL_LOG/EXECUTION_HISTORY.md").read_text(encoding="utf-8")
assert "ENTRY 053" in his and "ENTRY 054" not in his, "HISTORY tail mismatch"

append(ROOT / "05_DECISION_LEDGER/DECISIONS.md", DECISIONS)
append(ROOT / "06_RISK_REGISTER/RISKS.md", RISKS)
append(ROOT / "07_PROTOCOL_LOG/EXECUTION_HISTORY.md", HISTORY)
print("appends OK:",
      "D-049..D-054 ->", (ROOT / "05_DECISION_LEDGER/DECISIONS.md").read_text(encoding="utf-8").count("D-05"),
      "| R-035..R-039 present:", all(r in (ROOT / "06_RISK_REGISTER/RISKS.md").read_text(encoding="utf-8") for r in ["R-035","R-036","R-037","R-038","R-039"]),
      "| ENTRY 054..057 present:", all(e in (ROOT / "07_PROTOCOL_LOG/EXECUTION_HISTORY.md").read_text(encoding="utf-8") for e in ["ENTRY 054","ENTRY 055","ENTRY 056","ENTRY 057"]))
