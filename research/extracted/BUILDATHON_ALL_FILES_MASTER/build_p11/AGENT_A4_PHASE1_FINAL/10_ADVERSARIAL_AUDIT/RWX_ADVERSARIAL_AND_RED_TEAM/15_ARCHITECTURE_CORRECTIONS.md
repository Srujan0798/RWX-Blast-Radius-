# 15 — ARCHITECTURE CORRECTIONS

P10 FILE 15 | CONSOLIDATED: all lanes + Stage B adjudication | 2026-11-21
Protocol P10 §17-B. Every component requiring alteration, simplification, or additional
safeguards before Phase 2 implementation. Each correction carries: the triggering finding,
the concrete change, the validating experiment, priority, and cost. Corrections are the
delta from P08 as-filed to P10-as-corrected; the surviving architecture (16_) is P08 +
these corrections.

---

## 2. Correction register

| ID | Component | Finding that triggers it (source) | Required change | Validating experiment | Priority | Cost |
| --- | --- | --- | --- | --- | --- | --- |
| COR-01 | A5 name graph | Ambiguous-name narrowing risk (03_ §2; FN-03) | Strict Visible scoping with ambiguity → module-tier widening; never narrow on unresolved binding | E-122 | P0 | small (rule already drafted; make it an invariant + fixture) |
| COR-02 | M8 scheduler | LPT-exactness false; kit-data gaps ≤ 2,000 ms/commit; 18.4 s/40 upper bound (06_ §3; desk arithmetic C1–C3) | Exact W≤2 via ms-bitset subset-sum; W≥3 LPT + PASS-BOUNDED local search; keep fee-aware argmin over all W; CPU budget < 5 ms/commit | E-142/E-143 | P0 | small (arith + tests; no new deps) |
| COR-03 | AEGIS gate | θ0 derived from full-suite constant C_def=36.817 s; real defensive plans cost 2–10 s → θ0 must be 0.33–1.67%, not 6.15% (06_ §2; desk arithmetic C4) | Re-derive θ0 per defensive-plan class from plan economics; gate OFF by default; ON only after recalibration with margin; never an unconditional empty plan | E-08 lineage re-run + E-154 + E-141 | P0 | small (derivation + config) |
| COR-04 | M3/R-rules | Rename/add/delete/string-reference residuals (02_ FN-18; 07_ GS-09/11) | New-file rule (parent-package chain); rename-as-delete+add closure incl. module-path strings; delete closure asserted | E-136/E-137/E-152 | P1 | small |
| COR-05 | M1/M10 fail-safe | missing_commit voids run if fail-safe keyed on parsed commits (01_ §4; FMEA-022) | Enumerate /data/commits DIRECTORY first; every enumerated file gets a line — parse-fail → safe plan; validator asserts count match | E-108/E-146 | P0 | tiny |
| COR-06 | Artifact keying (A1..A8, DS-1) | Number-keyed artifacts corrupt if final tests.json renumbers; unknown_test voids run (01_ §4; FMEA-023) | Key all maps by test ID string; join to live test numbers at M1 load; validate every emitted number against live tests.json; durations always read live | E-149 | P0 | small (serialization change) |
| COR-07 | A1 build | Coverage authority requires completeness; missing records = silent holes (05_ §4; FMEA/CF-06) | Build-time assertion: collected tests == tests.json entries; per-test record presence; record-less tests get structural fill (import/fixture grounds) | E-131/E-45 | P1 | tiny |
| COR-08 | Artifact set (A5/A6/A7) | UQ-23 audit ambiguity is the top residual compliance unknown (01_ §5; XD-05) | Pre-commit the drop-ladder: final-build audit doubt → ship three-enumerated-maps + arithmetic layers configuration (documented score cost); ladder order A7 → A6 → A5 under size pressure | packaging gate + adjudication | P1 | zero until triggered |
| COR-09 | Conservative-expansion ladder | Every rung must quote its own price (06_ §2) | Annotate each expansion rung with its measured cost class; no silent conservatism | E-129/E-13 | P2 | tiny |
| COR-10 | Development ops | Council overhead vs clock; merge-without-replay risk (09_ §1–4; XD-10) | Council ≤2 sessions in the window; orchestrator adjudicates in reserve; gate g3 (replay evidence) unwaivable in writing; LANCE activation requires two-key + audit log | process (CI) | P1 | zero |
| COR-11 | Model routing | Premium waste on mechanical tasks (09_ §3) | Tier checks in task records; premium only for AG-1/AG-4 judgment work | process audit | P2 | zero |
| COR-12 | Packaging/license | Attribution + vendoring grep must actually run (10_ §5; FMEA-046) | Packaging step: NOTICE/README attribution for unidiff; coverage.py license text check (UQ-11); repo-wide grep for third-party identifiers | packaging gate | P1 | tiny |

## 3. Simplifications confirmed (not new corrections — already correct in P08, reaffirmed)

- Single runtime process, stdlib + unidiff only, zero subprocesses (CPU 1:1 math).
- No runtime graph traversal; build-time full closures + runtime set intersection.
- Per-layer indexes unioned at M6 with audit provenance; no merged super-graph.
- Symbol graph stays an A2 view (no second system).
- Runtime test execution rejected (charged CPU + wall + flakiness).
- Mode-7 wall: zero agentic machinery in the image.

## 4. Corrections explicitly REJECTED by the council (proposals considered and declined)

| Proposal | Reason for rejection |
| --- | --- |
| Drop the import layer as redundant with coverage | fails in different directions than coverage; insurance substrate (XD-04) |
| Parallel runtime parsing (2 CPUs) | saves wall only; CPU sums 1:1; wall headroom sufficient (XD-06) |
| Runtime probes / modified xdist / runtime instrumentation | contract + CPU + validity (P08 rejection re-affirmed) |
| Deeper L2 context gates to chase precision | unsound direction; safety wall must not depend on them (02_ §4) |
| Convergent local search in scheduler | CPU budget risk for marginal seconds (XD-07) |
| Vector memory / graph engines in dev ops | cost without decision value (09_ §2) |

## 5. Ledger integration

- FMEA rows map 1:1 to corrections (11_).
- New experiments E-120..E-155 validate (12_).
- DECISIONS entries D-055..D-058 record the adjudications (ledger update).
- RISKS R-040..R-043 record the newly registered residual risks (ledger update).

STATUS: 12 corrections, 6 reaffirmed simplifications, 6 rejected proposals — all evidence-
class-tagged; none requires new external dependencies or contract changes to M1–M10.
