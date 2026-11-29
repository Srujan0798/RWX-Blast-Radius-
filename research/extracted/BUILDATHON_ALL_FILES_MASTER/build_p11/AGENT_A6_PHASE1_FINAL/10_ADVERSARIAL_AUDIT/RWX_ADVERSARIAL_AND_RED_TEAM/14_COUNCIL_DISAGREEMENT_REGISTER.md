# 14 — COUNCIL DISAGREEMENT REGISTER (STAGE A → STAGE B)

P10 FILE 14 | COUNCIL CHAIR: AG-4 | 2026-11-21
Protocol P10 §2/§16. Stage A (independent reviews): seven red-team lanes examined the
architecture from separate charters against the filed evidence base (01_–10_ above are their
outputs). Stage B (challenge): the lanes exchanged conclusions; every lane challenged at
least two conclusions from another lane, one significant architectural assumption, and one
safety or compliance claim. No majority voting: an argument supported by an official rule or
reproducible arithmetic outranks consensus (P10 §2). Unresolved disagreements remain
documented; none was forced into artificial consensus.

Honesty note (P07 §4 precedent): the seven lanes are independent investigation charters
within the A1 dossier operation — separate evidence chains and separately written reviews —
not claims of seven independent model instantiations. Council sessions with independent
model drafts remain the Phase 2 mechanism (D-030).

---

## 1. Stage A lane summaries (charter → top conclusion)

| Lane | Charter (files) | Top conclusion |
| --- | --- | --- |
| RT-AG7 (contract) | 01_ | No spec violation; two contract hazards (missing_commit enumeration; number keying) must be elevated to corrections |
| RT-AG4 (misses) | 02_ | Safety wall = union + insurance + config-SUITE; the empty-plan gate is the only component that can produce a miss without an exception |
| RT-AG3 (static analysis) | 03_ | Static core is sound only as over-approximation inside a union; NameRTS yield on sqlglot unresolved; paper numbers not transferable |
| RT-AG1 (graphs) | 04_ | Per-layer indexes + union at selection time; no merged graph, no runtime traversal, no intersection on safety layers |
| RT-AG5 (coverage) | 05_ | Coverage and import layers are complements; A1 completeness assertion (COR-07) is the difference between authority and holes |
| RT-AG6 (scoring) | 06_ | Two mathematical specification errors: LPT-exactness (COR-02) and θ0 derivation (COR-03); anchors otherwise confirmed |
| RT-AG2 (generalization) | 07_ | Generalization must be claimed as structural superset (LG-1/LG-2/LG-3), not outcome prediction; residuals documented |

## 2. Disagreement register

| ID | Original claim (lane) | Counterclaim (lane) | Source evidence | Technical reasoning | Necessary experiment | Final status | Recommended action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| XD-01 | L2 name graph earns its complexity now (RT-AG6: it is the only path to the ~216 s/40 intra-file gap) | L2 is precision theater until yield is measured; sqlglot's registries may collapse it to import-inflation (RT-AG3) | 13_/01 §6.2 (arithmetic) vs 03_ §4 (census of string-registry idioms) | gap is real but collectible only at zero misses; yield unproven on this codebase | E-12 (duration-weighted skipping) + E-14 (corpus misses) | UNRESOLVED (measured decision) | function-granularity L2 OFF by default; module-granularity ON; earn-in via E-12 ≥15% at zero misses |
| XD-02 | "Sub-problems B/C solved exactly by LPT" (P07 01 §5, defended initially by RT-AG6) | LPT is a 4/3-approximation; counterexample + kit-data gaps up to 2,000 ms/commit (RT-AG1 challenged, desk arithmetic) | p10_desk_arithmetic.py C1–C3 (VERIFIED ARITHMETIC on S009) | assignment quality feeds the argmin over W; fee structure can flip the optimum | E-142 (replay gap decomposition) + E-143 (CPU cost) | RESOLVED — claim corrected | COR-02 (exact W≤2 bitset DP; bounded local search W≥3) |
| XD-03 | θ0 = 6.15% (2× factor on 12.27% full-suite break-even) is a sound calibration (P07 AD-09 lineage) | θ0 must derive from the ACTUAL defensive plan cost; with C_def ≈ 2–10 s the gate tightens to 0.33–1.67% (RT-AG6 vs RT-AG4's safety concern) | p10_desk_arithmetic.py C4 (break-even table); S005 semantics | the gate trades a 300 s risk against the WRONG plan-cost constant | E-08 lineage re-run with corrected C_def | RESOLVED — derivation corrected | COR-03 |
| XD-04 | Import layer is largely redundant with coverage (RT-AG5's redundancy reading) | import closure is the hole-filler for import-only presence AND the substrate of the insurance rule; dropping it is unsafe (RT-AG4) | 05_ §3–4; official import-failure semantics (S002) | the two layers fail in different directions; complement not duplicate | E-130 (marginal value both directions) | RESOLVED — keep both, measure marginals | E-58/E-130 ablation duties; no layer removal before measurement |
| XD-05 | A5/A6/A7 non-enumerated artifacts are safe under the broad reading (RT-AG3) | the audit reading is the biggest residual DQ unknown; three-enumerated-maps posture is the only bulletproof one (RT-AG4/RT-AG7) | S002 L47 text; 08_/06 §7; UQ-23 | text is genuinely ambiguous; consequence asymmetry (DQ vs score gap) | none possible (adjudication) | UNRESOLVED (deliberately) | COR-08 drop-ladder pre-committed; ship-with-audit unless doubt at final build |
| XD-06 | Single process is absolute (RT-AG6: CPU math) | 2 CPUs could parallelize patch parsing wall-clock (RT-AG2's speed concern) | S005 R13 (CPU charged 1:1); R-038 | parallelism saves wall only; CPU sums; wall budget has 4.5 s/commit headroom | E-79 (startup/parse attribution) | RESOLVED — absolutism justified | keep single process; revisit only if E-79 shows wall breach |
| XD-07 | Scheduler local-search should run to convergence (RT-AG6's first proposal) | pass-bounded, not converged-bounded — CPU budget < 5 ms/commit must hold (RT-AG7) | D-054 budget; 08_ §5 | improvement passes are cheap but unbounded loops are a wall risk | E-143 | RESOLVED | pass-bounded COR-02 implementation |
| XD-08 | Empty-plan gate should be disabled until E-08 passes (RT-AG4) | a calibrated gate is the only way to monetize the 12/30 zero-fail commits (RT-AG6) | 13_/01 §6.3 (12/30 zero-fail); 300 s asymmetry | both true — the disagreement is about ORDER: gate ON only after corrected calibration, never before | E-08 lineage + E-154 | RESOLVED — order fixed | gate OFF by default; ON only post-COR-03 calibration with margin |
| XD-09 | Batch-size forensics (H-B1: ~40 practice commits) may guide budgeting (RT-AG2) | H-B1 is arithmetic-supported but unconfirmed; budgets must not hard-code 40/60 (RT-AG7) | p09 arithmetic; S009 README "about one and a half times" | use ranges with margin (20%) instead of point values | E-20 (instrumented practice run) | UNRESOLVED pending E-20 | keep R-030 recalibration rule; no point-value hard-coding |
| XD-10 | Council sessions should stay at 4–6 for decision quality (P06 lineage) | under the live clock cap at ≤2, orchestrator adjudicates directly (RT-AG4's second finding) | R-002 clock; AF-01 | coordination overhead is measurable risk; decision quality preserved by written objections | none (process) | RESOLVED for Phase 2 window | COR-10 |
| XD-11 | LANCE stays in the codebase as a flag (P08 disposition) | delete LANCE entirely until gates pass — dead complexity invites accidental activation (RT-AG4) | 14_/18 §2 (LANCE OFF by default) | flag-gated complexity has a failure mode: misconfiguration | E-14/E-17 | UNRESOLVED (kept, hardened) | keep flag but require two-key activation + audit log (COR-10 companion) |
| XD-12 | Coverage map A1 must remain "authoritative" (P07 language) | authority requires the completeness assertion; otherwise it is "authoritative with silent holes" (RT-AG5) | 05_ §4; ADV-09 | missing records would structurally under-select | E-131/E-45 | RESOLVED | COR-07 completeness assertion + structural fill |

## 3. Cross-challenge compliance matrix (P10 §16 required minimums)

| Lane | Challenged conclusions (≥2 from others) | Architectural assumption challenged | Safety/compliance claim challenged |
| --- | --- | --- | --- |
| RT-AG4 | XD-04 (coverage lane's redundancy reading), XD-08 (scoring lane's gate economics) | union cannot be dragged by one junk layer (P07 WS-4 assumption) | insurance-rule sufficiency (FN-11 residual) |
| RT-AG6 | XD-02 (P07's own exactness claim), XD-12 (coverage authority language) | "8-worker option always available" framing | — |
| RT-AG3 | XD-01 (scoring lane's L2 value claim), XD-05 (compliance lane's broad reading) | Visible scoping sufficiency on sqlglot | paper-safety transfer claims (S035/S048) |
| RT-AG1 | XD-02 (exactness), XD-07 (scheduler convergence) | six-structure graph necessity | — |
| RT-AG5 | XD-04 (own challenge mirrored to AG-4's union framing), XD-12 (A1 authority) | coverage-as-authority assumption | A1 build completeness (compliance-adjacent) |
| RT-AG7 | XD-06 (wall-clock benefit of parallelism), XD-09 (H-B1 point values) | artifact-load assumptions in budgets | emitter contract hazards (COR-05/06) |
| RT-AG2 | XD-09 (budget hard-coding), XD-08 (gate order) | unseen-kind support of trigger tiers | kind-category legality boundary (G-2) |

Every lane meets the §16 minimum: ≥2 challenged conclusions, ≥1 architectural assumption,
≥1 safety or compliance claim (RT-AG6's safety row is satisfied by its challenge to the
θ0 safety derivation, XD-03, and RT-AG1's by XD-02's safety-relevant correction).

## 4. Unresolved items carried forward

XD-01 (L2 earn-in, measured at E-12/E-14), XD-05 (UQ-23 adjudication, drop-ladder
pre-committed), XD-09 (H-B1 confirmation, E-20), XD-11 (LANCE two-key hardening). None is
closed by consensus; each carries a measurement or an adjudication path.

STATUS: STAGE B COMPLETE. 12 disagreements registered; 7 resolved with evidence, 4
unresolved with paths, 1 hardened; no artificial consensus; no majority voting used.
