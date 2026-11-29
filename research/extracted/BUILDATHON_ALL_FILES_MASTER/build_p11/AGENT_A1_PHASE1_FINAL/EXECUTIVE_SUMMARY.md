# EXECUTIVE SUMMARY — AGENT A1 (P11 FINAL)

Track Strategy & Feasibility Analysis | Builders Buildathon 2026 — RWX — Blast Radius | 2026-11-21

---

## 1. WHAT WE KNOW

The official challenge: for each of a batch of unified diffs against sqlglot at pinned
commit eb11aec4be8cb2122afe713a4816662c3f0fb2fa, print one JSON line
`{"commit": "...", "workers": [[test_numbers...]...]}` selecting which of 1,620 numbered
tests to run (any order, <= 8 non-empty workers, every commit covered exactly once).
Scoring (VERIFIED from the officially shipped kit, kit_SCORING.md): per commit, cost =
busiest worker's simulated load (whole milliseconds) + 2 s x non-empty workers; a missed
failing test adds 300 s; the run total adds the container's charged CPU time; the image
runs 3x and the middle total counts (rounded to 0.1 s); lower is better; equal scores
rank the earlier submission first. Runtime: no network, 2 cores, 4 GB, 3 min per batch
(4.5 min final, ~1.5x commits), read-only disk, /tmp 64 MB, user nobody (65534),
<= 256 processes, stdout <= 2 MB. Build: 10 min, 4 cores, 8 GB, network restricted to
public registries; may clone sqlglot and run its tests to build coverage/import maps;
repo <= 20 MB, maps committed as plain files. Prohibited: any patch/kind -> tests lookup
table ("Top entries are read"). Full detail: 02_OFFICIAL_COMPETITION_INTELLIGENCE/
P11_CONSOLIDATED_SOURCEBOOK.md.

Sample ground truth (VERIFIED, kit files): 30 commits (16 code / 8 fixture / 3 multi /
3 comment kinds), 73 failing-test references across 18 commits, suite 103.047 s.
Practice board baseline: 1,614.1 (CPU-inclusive, median-of-3).

## 2. WHAT WE HAVE VERIFIED

Every number below is VERIFIED ARITHMETIC on officially shipped kit data with the
computing script preserved (scripts/ p09_kit_arithmetic.py, p10_desk_arithmetic.py,
verify_scoring_math_A1.py): starter full-suite plan 40.349 s/commit (LPT-3, W=3);
40 x 40.349 = 1,614.0 vs board 1,614.1 (hypothesis H-B1: n=40-commit batches —
arithmetic-supported, structurally UNCONFIRMED); W=8 provably worse than W=4 on the
full suite (44.817 vs 36.817 s); one miss (+300 s) = 8.15 full-suite commits; LPT is
NOT the exact assignment solver (kit-data gaps up to 2,000 ms/commit; COR-02); the
empty-plan gate constant 6.15% was derived from the wrong cost class (COR-03; correct
band 0.33-1.67%); zero-miss sample band ~= 1,210.47 s. Compliance: 19-rule contract
reconstruction found no spec violation in the surviving architecture; two contract
hazards that VOID RUNS were found in our own draft design and corrected (COR-05/06).
Zero experiments have been executed; the 120-experiment plan (09_EXPERIMENTAL_VALIDATION/)
is the required Phase 2 proof of work.

## 3. WHAT WE PROPOSE TO BUILD — AND WHY

PRIMARY ARCHITECTURE — INTEGRAL (Bulwark union core), post-P10 corrected: L1
coverage-hash union + L1b function refinement (inside selected files, advisory) + L2
name-graph reachability (module granularity default; function granularity OFF until it
earns in) + L2b import backstop and import-failure insurance (changed module's importer
files selected whole — VERIFIED official semantics: a file that cannot be imported fails
all its tests) + L1f fixture closure + L3 trigger tiers + R-rules -> calibrated empty-plan
gate (OFF by default) -> PIVOT exact scheduling (COR-02: exact for W<=2, pass-bounded
local search W>=3, fee-aware per-commit W sweep 1..8) -> fail-safe emitter that emits a
legal plan for EVERY file enumerated in /data/commits.
WHY: safety is structural (union + two verified-semantics rules), precision is optional
and ablation-revertible, and every score term is attacked without violating the
specification boundary. Full component spec: 07_WINNING_TECHNICAL_ARCHITECTURE/,
08_INTEGRATED_SYSTEM_DESIGN/, 10_ADVERSARIAL_AUDIT/16_FINAL_RED_TEAM_VERDICT.md.

BACKUP ARCHITECTURE — SENTINEL + PIVOT: the three enumerated permitted maps (coverage
reverse, import reverse closure, fixture map) + content-hash compare -> union selection +
conservative expansion (config change -> SUITE; unparseable -> SUITE) + exact scheduler.
~1-2 dev-days, audit-trivial, miss-resistant by construction; it SHIPS FIRST regardless
(D-016 earliness ladder) and becomes the final submission if any gate fails (last-green
policy D-052).

## 4. WHAT COULD FAIL

The top failure modes, in priority order (13_DECISIONS_AND_RISKS/): (1) a single missed
failing test (+300 s each — dominates every other term; 24 mechanisms FN-01..24
catalogued with fallbacks); (2) an invalid run voiding all 3 (contract hazards
missing_commit / unknown_test — COR-05/06 hardening); (3) unseen change kinds in the
final set (16 scenarios; superset laws LG-1/2/3 are the only claims we make); (4)
charged-CPU overrun (10 s target / 20 s cap) or wall-clock breach (THRIFT downgrade
ladder); (5) UQ-23 — the audit reading of non-enumerated artifacts (pre-committed
drop-ladder COR-08); (6) overfitting to the 30 sample commits (holdout + overfit audits
E-86..E-93). The honest negative: a simpler competitor CAN beat an elaborate one — one
miss or one invalid run erases every sophistication dividend.

## 5. THIS AGENT'S FINAL VERDICT (P11 §15)

- Strongest technical finding: The scoring economics are fully decodable and decisive: a single missed failing test costs 300 simulated seconds — 8.15x the cost of an entire full-suite commit under a good schedule — and CPU time is charged 1:1 into the official total. Safety dominates precision by ~an order of magnitude, and the arithmetic is VERIFIED against officially shipped kit data (scripts preserved).
- Strongest rejected approach: Runtime test execution / instrumentation inside the selection container (and modified xdist): it converts charged CPU 1:1, burns the 3-minute batch wall clock, and introduces flakiness against the median-of-3 validity rule — rejected on score, not legality.
- Highest-priority remaining uncertainty: H-B1 batch structure: 40 x 40.349 s = 1,614.0 vs board 1,614.1 supports n=40 batches, but the final-set commit count and batch boundaries remain unconfirmed until E-20 (R-030 governs all batch-scaled estimates).
- Most important Phase 2 experiment: E-00/E-20 baseline reproduction: run the official kit end-to-end on linux/amd64, reproduce 40.349 s/commit exactly, and confirm or refute H-B1 against a live practice submission. Everything batch-scaled recalibrates from this single result.
- Recommended architecture: INTEGRAL (Bulwark union core), corrected by COR-01..COR-12.
- Backup approach: SENTINEL + PIVOT — ships FIRST regardless (D-016 earliness ladder).
- Critical risks: R-002 live-event clock; R-040 contract-void hazards (missing_commit / unknown_test); R-043 UQ-23 audit reading of non-enumerated artifacts.
- Confidence assessment: High on scoring economics and compliance surfaces (VERIFIED ARITHMETIC + snapshot-backed). Low on any unexecuted performance claim — Phase 1 ran zero experiments, and the dossier says so everywhere.

Per P11 §16: this recommendation does not automatically become the selected design; the
Chief Protocol Orchestrator compares all seven archives, resolves contradictions, and
produces the master decision register. Where lanes converged on the same architecture,
they did so from their own evidence records; the registered disagreements are preserved
without being averaged away (13_DECISIONS_AND_RISKS/DISAGREEMENTS.md).
