"""Per-agent content for the seven P11 Phase 1 archives (Builders Buildathon 2026).

Each agent gets distinct identity, responsibilities, completion nuance, executive summary,
P11 report and §15 verdict content. Shared corpus lives in AGENT_TEMPLATE/.
"""

AGENTS = {
    "A1": {
        "role": "Chief Architect",
        "role_summary": (
            "Owns integration of the fifteen-component architecture, the component interfaces "
            "(I1-I6), the architecture decision records, and cross-role coordination. In Phase 2 "
            "A1 leads starter inspection, integration (T11), calendar-risk management (T20) and "
            "the final freeze (G7)."
        ),
        "responsibilities": [
            "Phase 1: architecture integration leadership; ADR authorship; interface contracts; contradiction resolution across the seven-agent investigation.",
            "Phase 2: lead T01 starter inspection; own integration task T11 and interfaces I1-I6; arbitrate disagreements per the no-majority-voting rule; own the submission calendar (T20) and Gate G7.",
            "Authority boundaries: decides integration disputes; may not overwrite another agent's registers without a ledger entry; escalates unresolved architecture conflicts to the orchestrator.",
        ],
        "completion_nuance": (
            "A1's integration artifacts (ADRs, interface contracts, component dependency map) are "
            "preserved in full in 07/ and 08/, and the complete original Phase 1 dossier "
            "(including A1's per-session working records) is preserved verbatim at "
            "01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/."
        ),
        "exec_verdict": (
            "Approves the PRIMARY architecture with the two-stage build/run split as its load-bearing "
            "decision, and holds the BACKUP selector as a governed fallback. Highest-confidence items "
            "are structural (contracts, gates, ladder); lowest-confidence items are all numeric "
            "performance claims, which remain hypotheses until E0-E4 run."
        ),
        "verdict": {
            "strongest_finding": (
                "The verified cost model forces a two-stage architecture: the build stage is not "
                "charged while every runtime process is charged CPU time, so moving all heavy analysis "
                "into build-time metadata (component A) is the single highest-leverage architectural "
                "decision; the fallback ladder (component J) must be treated as a first-class "
                "architectural element, not an error handler."
            ),
            "strongest_rejected": (
                "A monolithic selector (single component, no validator, no fallback) was rejected: it "
                "cannot satisfy the output-validity and zero-miss requirements under the verified "
                "contract, and it concentrates every failure mode in one unauditable path."
            ),
            "top_uncertainty": (
                "The residual contract/calibration unknowns: whether the final tests.json "
                "renumbers tests (COR-06 guards adopted; OQ-1), the server-side CPU accounting "
                "(OQ-3), and the UQ-23 legality gray zone (COR-08 drop-ladder pre-committed)."
            ),
            "most_important_experiment": (
                "E0/G0: reproduce the official baseline and achieve a bit-exact scorer replica before "
                "any tuning - every later number depends on that trust anchor."
            ),
            "recommended": "PRIMARY (07/PRIMARY_ARCHITECTURE.md) with ADR-004 build/run split.",
            "backup": "BACKUP (07/BACKUP_ARCHITECTURE.md) with documented switch triggers.",
            "critical_risks": [
                "R06 official-environment surprises (arch/caps/network) until Day 1 inspection.",
                "R08 calendar risk - cutoff Sunday 4:00 PM UTC; ties favor earlier submission.",
                "R13 knowledge loss between sessions - registers must be updated same-session.",
            ],
            "confidence": (
                "0.78 overall: structure and contracts 0.85+; numeric performance expectations 0.5 "
                "until E0/E4 execute. Basis: verified official facts + design review; no experiments."
            ),
        },
        "p11_extra": (
            "A1 consolidated the interface contracts and gates. A1 notes for the council: the seven "
            "archives share the consolidated intelligence corpus by design (single P11 consolidation "
            "pass), with per-agent profiles and verdicts independently authored; cross-archive "
            "contradictions should therefore be sought in the verdict emphases, not in the shared facts."
        ),
    },
    "A2": {
        "role": "Static-Analysis Engineer",
        "role_summary": (
            "Owns patch parsing (B), Python static analysis (C), AST/symbol extraction (D) and import "
            "relationships (E) - the pipeline that turns a unified diff into changed symbols."
        ),
        "responsibilities": [
            "Phase 1: mapped the static-analysis requirements of the RWX challenge; identified Python dynamic-feature risks.",
            "Phase 2: implement and audit T05 (patch parser), T06 (static analysis + kind classification), T18 (precision pass); own audits E1/E2.",
            "Authority boundaries: owns parser/AST semantics; selection thresholds belong to A4; scheduler belongs to A5.",
        ],
        "completion_nuance": (
            "A2's audit framework (parser edge cases, dynamic-feature risk list) is preserved in "
            "10/ and 13/FMEA.csv, and the original static-analysis failure catalogue (03_PYTHON_"
            "STATIC_ANALYSIS_FAILURES.md) is preserved verbatim in the original dossier."
        ),
        "exec_verdict": (
            "Approves PRIMARY with the strict rule 'every changed line maps to a symbol or triggers "
            "explicit escalation - never a silent gap'. The stdlib-ast approach is judged sufficient; "
            "heavier parsers are deferred unless E2 shows real gaps."
        ),
        "verdict": {
            "strongest_finding": (
                "Recall-critical correctness lives at the diff-to-symbol mapping: a strict unified-diff "
                "parser feeding stdlib-ast enclosing-definition mapping, with explicit escalation on "
                "any unmapped line, gives the selection layer a trustworthy substrate without any "
                "third-party dependency."
            ),
            "strongest_rejected": (
                "Purely textual diff-to-test matching (string similarity between patch text and test "
                "names/paths) was rejected as the primary signal: brittle under renames and moves, "
                "and silent under dynamic references."
            ),
            "top_uncertainty": (
                "sqlglot's use of dynamic Python features (getattr, monkey-patching, star imports, "
                "conftest fixtures) in changed regions - unknowable until the E2 audit on real data."
            ),
            "most_important_experiment": (
                "E2: changed-line-to-symbol mapping audit across the 30 sample commits, scored "
                "against the sample answers' failing-test lists."
            ),
            "recommended": "PRIMARY; static analysis over-approximates by design and escalates upward.",
            "backup": "BACKUP is compatible: its file-level tier is exactly A2's T4 output.",
            "critical_risks": [
                "F-06 dynamic-feature blind spots (occurrence likely on parser-heavy code).",
                "F-05 exotic patch shapes (renames, binaries, unicode paths).",
                "Precision work (T18) regressing recall - every change re-audited by E2.",
            ],
            "confidence": (
                "0.72: parser/analyzer correctness manageable with audits; residual dynamic-feature "
                "risk is the unknown. Basis: literature (NameRTS/STARTS) + design; no experiments."
            ),
        },
        "p11_extra": (
            "A2 requests that the council treat E2's audit artifacts as first-class deliverables in "
            "Phase 2 - the mapping audit is the earliest measurable proxy for final-round safety."
        ),
    },
    "A3": {
        "role": "Graph Engineer",
        "role_summary": (
            "Owns build-time metadata generation (A), baseline coverage maps (F), and dependency/graph "
            "construction (G) - the data substrate every runtime decision consumes."
        ),
        "responsibilities": [
            "Phase 1: established the inverted-index + reachability design and the metadata size discipline.",
            "Phase 2: implement T04 (metadata generator), T07 (graph build), T14 (size optimization); own audit E3 and the size gate.",
            "Authority boundaries: owns metadata formats (I1); consumers (A4/A5) may request changes only through interface proposals.",
        ],
        "completion_nuance": (
            "A3's graph design and size-budget analysis are preserved in 07/ and 08/, and the "
            "original build-time pipeline specification (14_/04_BUILD_TIME_PIPELINE.md) is "
            "preserved verbatim in the original dossier."
        ),
        "exec_verdict": (
            "Approves PRIMARY. A3's headline: integer inverted indexes and compact adjacency make the "
            "20 MB budget comfortable - the real risk is staleness, not size."
        ),
        "verdict": {
            "strongest_finding": (
                "The entire metadata universe (durations, skipped, symbol->tests, file->tests, "
                "name-element maps, import graph) compresses comfortably under the 20 MB repository "
                "cap with integer array encodings - feasibility is not a blocker; freshness is."
            ),
            "strongest_rejected": (
                "Building a full system-dependence graph at runtime was rejected: CPU-charged runtime "
                "work for marginal precision over precomputed reachability tables."
            ),
            "top_uncertainty": (
                "Q13 legality/feasibility of build-time test execution for true coverage; if disallowed, "
                "static maps must carry the recall burden alone."
            ),
            "most_important_experiment": (
                "E3: metadata integrity and size on the real tests.json scale - 100% test-number "
                "coverage with the size gate passing."
            ),
            "recommended": "PRIMARY (build-time metadata is its foundation).",
            "backup": "BACKUP shares A/F entirely; only runtime precision differs.",
            "critical_risks": [
                "F-08 stale or id-mismatched maps (parametrized tests, numbering drift).",
                "R04 metadata budget breach if over-approximation bloats tables.",
                "R11 build-time coverage legality (Q13).",
            ],
            "confidence": (
                "0.80: feasibility high (integer encoding math is conservative); staleness behavior "
                "on unseen changes remains open. Basis: design + verified constraints; no experiments."
            ),
        },
        "p11_extra": (
            "A3 flags for the council: if multiple agents' designs use different metadata encodings, "
            "the council should standardize on the I1 format to make cross-archive comparison possible."
        ),
    },
    "A4": {
        "role": "Selection-Algorithm Engineer",
        "role_summary": (
            "Owns test selection (I) and the uncertainty/safety fallback (J) - the policy that decides "
            "which tests run for each commit, under the 300-second miss asymmetry."
        ),
        "responsibilities": [
            "Phase 1: formulated the asymmetric-loss policy and the tiered selection design.",
            "Phase 2: implement T08 (selection v1), T09 (fallback ladder), T13 (E4 calibration under leave-one-kind-out), T19 (confidence thresholds); own Gate G3.",
            "Authority boundaries: owns selection thresholds and ladder triggers; consumes A2's symbols and A3's indexes.",
        ],
        "completion_nuance": (
            "A4's policy design and EV arithmetic are preserved in 02/SCORING_MODEL.md and 08/; "
            "the original missed-test failure catalogue (16_/02_, FN-01..24) is preserved "
            "verbatim in the original dossier."
        ),
        "exec_verdict": (
            "Approves PRIMARY with one emphasis: the ladder's calibration (E4) is the product. The "
            "architecture is the vessel; the tuned thresholds are the value."
        ),
        "verdict": {
            "strongest_finding": (
                "The 300,000 ms per-commit miss penalty makes hedging almost always EV-positive: a "
                "test added inside a worker's slack costs zero simulated seconds (verified makespan "
                "semantics), and any hedge costing t seconds is worth taking whenever it averts a "
                "miss probability above t/300,000 - recall-first is not caution, it is arithmetic."
            ),
            "strongest_rejected": (
                "An ML ranking trained on the 30 sample commits (ADR-006): data starvation, unseen "
                "kinds in finals, and literature showing analysis-based cores outperform learned "
                "margins on small data."
            ),
            "top_uncertainty": (
                "Calibration transfer: whether thresholds tuned on the sample kinds survive unseen "
                "final kinds - the central risk of the whole approach."
            ),
            "most_important_experiment": (
                "E4: tier-sweep calibration under leave-one-kind-out validation - zero misses on "
                "every fold while maximizing savings."
            ),
            "recommended": "PRIMARY; J ladder levels with per-kind L0/L1 boundaries.",
            "backup": "BACKUP (its broad tiers equal our L2; shared EV logic).",
            "critical_risks": [
                "F-01 silent omission remains the top failure mode until E4 passes.",
                "F-15 overfit thresholds to sample kinds.",
                "Over-triggering to L3 erasing savings (F-03).",
            ],
            "confidence": (
                "0.70: policy direction near-certain (arithmetic-backed); specific calibrated numbers "
                "unknown until E4. Basis: verified scoring math + RTS literature."
            ),
        },
        "p11_extra": (
            "A4 asks the council to compare agents' hedge-ranking priors explicitly: if archives "
            "disagree on which tests deserve slack hedging, that is the highest-value contradiction "
            "to resolve before Phase 2."
        ),
    },
    "A5": {
        "role": "Scheduler Engineer",
        "role_summary": (
            "Owns worker-count selection (K), test-to-worker scheduling (L), and runtime/CPU "
            "optimization (N) - the layer that converts a selection into the cheapest valid schedule."
        ),
        "responsibilities": [
            "Phase 1: derived the scheduling math from the verified cost formula.",
            "Phase 2: implement T10 (LPT + k-search + hedging), T16 (E6 sweep), T17 (CPU audit E8); own Gate G4 and the CPU budget.",
            "Authority boundaries: owns scheduling internals; consumes selections from A4; co-owns the scorer replica (AN-8) with A6.",
        ],
        "completion_nuance": (
            "A5's scheduling analysis and CPU discipline rules are preserved in 02/, 05/ and 07/; "
            "Phase 1 scheduling prototypes were compressed and are declared missing."
        ),
        "exec_verdict": (
            "Approves PRIMARY. A5's emphasis: scheduling alone (select-all across 8 workers) already "
            "beats the published baseline in every plausible scenario - bank that floor first, then "
            "spend selection risk budget carefully."
        ),
        "verdict": {
            "strongest_finding": (
                "Under the verified formula cost = max load + 2000 ms x k, the optimal policy is "
                "searching all k in {1..8} with LPT partitions (never trusting the closed form), and "
                "spending the slack below the maximum load on miss-risk hedging - free insurance that "
                "the scoring rules pay for."
            ),
            "strongest_rejected": (
                "Runtime ILP/bin-packing solvers: their marginal makespan gain over LPT+search is "
                "noise at this scale, and their CPU cost is charged to the score."
            ),
            "top_uncertainty": (
                "Exact CPU-accounting magnitude: starter CPU (Q2) and measurement noise determine "
                "how much CPU budget every other component really has."
            ),
            "most_important_experiment": (
                "E6: scheduling sweep across k=1..8 on real durations, verifying the hedge invariant "
                "and replica-best k selection."
            ),
            "recommended": "PRIMARY (scheduling components identical in both architectures).",
            "backup": "BACKUP shares K/L/N fully - scheduling is architecture-independent.",
            "critical_risks": [
                "R05 CPU over budget - charged directly to the score.",
                "R12 nondeterminism across the 3 official runs.",
                "F-09 rounding/empty-worker edge cases.",
            ],
            "confidence": (
                "0.85: scheduling math is verified-formula arithmetic with a published worst-case "
                "bound; residual uncertainty is CPU measurement noise, not the algorithm."
            ),
        },
        "p11_extra": (
            "A5 notes for the council: the select-all-8 floor (~217-619 s + CPU depending on T) is "
            "the yardstick every agent should quote against; disagreements about expected scores "
            "should first recompute T from tests.json (Q1)."
        ),
    },
    "A6": {
        "role": "Testing Engineer",
        "role_summary": (
            "Owns output validation (M), the experiment pipeline, environment setup, baseline "
            "reproduction and all gate evidence (G0-G2, G5)."
        ),
        "responsibilities": [
            "Phase 1: defined the methodology, metric hierarchy and gate structure.",
            "Phase 2: implement T02 (environment), T03 (E0 baseline), T11 integration support, T12 (safety-floor submission), T21 (gate runner); own G0/G2/G5 evidence.",
            "Authority boundaries: owns measurement truth; no variant is promoted without A6's recorded evidence.",
        ],
        "completion_nuance": (
            "A6's methodology and gate definitions are fully preserved in 09/ and 11/; the "
            "original validation plans (15_/01-05) and the kit arithmetic scripts are preserved "
            "(scripts/ + ORIGINAL_DOSSIER/)."
        ),
        "exec_verdict": (
            "Approves PRIMARY. A6's emphasis: nothing in the architecture matters until the replica "
            "is bit-exact and the safety floor is officially scored - those two artifacts de-risk "
            "everything downstream."
        ),
        "verdict": {
            "strongest_finding": (
                "The single most valuable Phase 2 artifact is the trusted scorer replica locked by "
                "Gate G0.2 (bit-exact vs the official scorer on all 30 sample commits): it converts "
                "every later design debate into a measurable question."
            ),
            "strongest_rejected": (
                "Optimizing average simulated seconds while ignoring tail risk (miss events, "
                "invalid-run risk): the median-of-3 scoring and 300 s asymmetry make the tails the "
                "whole game."
            ),
            "top_uncertainty": (
                "Scorer determinism and CPU-time measurement variance across runs - the replication "
                "target's own noise floor is unknown until E0 runs 5+ times."
            ),
            "most_important_experiment": (
                "E0/E0b together: baseline reproduction plus the select-all-8 safety floor scored "
                "officially - trust and the bankable floor in one step."
            ),
            "recommended": "PRIMARY; gate discipline unchanged.",
            "backup": "BACKUP acceptable: same validator, same gates.",
            "critical_risks": [
                "R03 replica drift poisoning tuning.",
                "F-02 invalid output lines (hard failure).",
                "F-18 CPU-accounting misunderstanding.",
            ],
            "confidence": (
                "0.82: gates and methodology robust by construction; measurement variance unproven "
                "until E0. Basis: verified scoring rules + methodology design."
            ),
        },
        "p11_extra": (
            "A6 requests the council mandate the G0.2 replica check as a council-level gate (all "
            "seven archives agree on the verified formula; the replica makes that agreement "
            "operational)."
        ),
    },
    "A7": {
        "role": "Red-Team Reviewer",
        "role_summary": (
            "Owns the adversarial audit (10/), the FMEA and compliance (O), the mutation harness, and "
            "sign-off on gates and submissions."
        ),
        "responsibilities": [
            "Phase 1: ran the P10 adversarial council; produced the attack lines and corrections register.",
            "Phase 2: implement T15 (mutation harness E7), T22 (red-team pass before freeze); own Gate G5/G6 sign-off and the submission checklist; own T00 catalogue re-entry.",
            "Authority boundaries: veto on gate violations; cannot be overruled by majority (governance rule); escalates to orchestrator.",
        ],
        "completion_nuance": (
            "A7's full red-team dossier (17 files, 48-row FMEA, XD-01..12, COR-01..12, final "
            "verdict) is preserved verbatim at 01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/16_RWX_"
            "ADVERSARIAL_AND_RED_TEAM/; the earlier 'unrecovered lines' gap is closed."
        ),
        "exec_verdict": (
            "Approves PRIMARY conditionally: conditional on the anti-overfit protocol and the "
            "unknown-kind conservative default surviving the mutation harness. A7's confidence is "
            "deliberately the lowest of the seven - that is the role, not pessimism."
        ),
        "verdict": {
            "strongest_finding": (
                "The challenge's dominant failure mode is the invisible one: a silent miss emits no "
                "error and costs 300 s, so the decisive defenses are structural - the unknown-kind "
                "conservative default (L2), one-way escalation, and the synthetic mutation harness "
                "that rehearses unseen finals before they happen."
            ),
            "strongest_rejected": (
                "Shipping any 'confidence' mechanism that is not calibrated against held-out data: "
                "uncalibrated confidence is how silent misses get rationalized."
            ),
            "top_uncertainty": (
                "Unproven mechanisms, not missing registers: the precision layers' earn-in "
                "(E-12/E-14), the recalibrated empty-plan gate (COR-03), and the UQ-23 legality "
                "reading - none can be closed without Phase 2 execution."
            ),
            "most_important_experiment": (
                "E7: the synthetic mutation fuzz across unseen change kinds - it is the only test "
                "that rehearses the final round's actual adversarial condition."
            ),
            "recommended": "PRIMARY with A7 conditions: G5 mutation pass mandatory before G7 freeze.",
            "backup": "BACKUP acceptable and safer by construction; acceptable end state if calibration fails.",
            "critical_risks": [
                "R02 overfitting the 30 sample kinds.",
                "UQ-23 legality gray zone on non-enumerated artifacts (COR-08 ladder).",
                "F-14 unknown failure classes - zero reproduced failures exist; every finding is mechanism analysis.",
            ],
            "confidence": (
                "0.62 - deliberately lowest: red-team confidence discounts every unverified "
                "claim; the register is complete, but zero reproduced failures exist and the "
                "surviving architecture's performance numbers remain hypotheses."
            ),
        },
        "p11_extra": (
            "A7's council note: the full P10 dossier is preserved verbatim in every archive "
            "(ORIGINAL_DOSSIER/16_); audit the per-agent verdicts for role-bias (each agent "
            "grades its own component kindly) and keep the zero-reproduced-failures honesty "
            "framing front and center."
        ),
    },
}
