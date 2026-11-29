# EXECUTIVE SUMMARY — Static-Analysis Engineer (Agent A2)

Builders Buildathon 2026 · P11 Final Intelligence Consolidation · RWX — Blast Radius
Target: sqlglot @ `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` · Report date: 2026-11-21

## Mandate

Owns patch parsing (B), Python static analysis (C), AST/symbol extraction (D) and import relationships (E) - the pipeline that turns a unified diff into changed symbols.

## Bottom line

Approves PRIMARY with the strict rule 'every changed line maps to a symbol or triggers explicit escalation - never a silent gap'. The stdlib-ast approach is judged sufficient; heavier parsers are deferred unless E2 shows real gaps.

## What this package contains (start here)

1. **Verified competition intelligence** — `02_OFFICIAL_COMPETITION_INTELLIGENCE/` (re-verified
   live 2026-11-21): exact cost model (largest worker load + 2 s per non-empty worker), 300 s
   per missed commit, CPU time charged / build free, median-of-3 scoring, output contract.
2. **Architecture** — `07_WINNING_TECHNICAL_ARCHITECTURE/PRIMARY_ARCHITECTURE.md` (components
   A–O, nine fields each) + backup + ADRs + diagrams.
3. **Phase 2 execution** — `11_PHASE2_ENGINEERING_HANDOFF/` (8 files: environment, inspection,
   baseline reproduction, sequence, allocation, gates, task DAG, submission checklist).
4. **Evidence** — `12_SOURCE_AND_EVIDENCE/` (21 sources with retrieval dates; 30 evidence
   entries with classes) and honest gap accounting in `COMPLETION_REPORT.md`.

## This agent's verdict (P11 §15, full version in `10_ADVERSARIAL_AUDIT/AGENT_VERDICT.md`)

- **Strongest finding:** Recall-critical correctness lives at the diff-to-symbol mapping: a strict unified-diff parser feeding stdlib-ast enclosing-definition mapping, with explicit escalation on any unmapped line, gives the selection layer a trustworthy substrate without any third-party dependency.
- **Strongest rejected approach:** Purely textual diff-to-test matching (string similarity between patch text and test names/paths) was rejected as the primary signal: brittle under renames and moves, and silent under dynamic references.
- **Highest-priority uncertainty:** sqlglot's use of dynamic Python features (getattr, monkey-patching, star imports, conftest fixtures) in changed regions - unknowable until the E2 audit on real data.
- **Most important Phase 2 experiment:** E2: changed-line-to-symbol mapping audit across the 30 sample commits, scored against the sample answers' failing-test lists.
- **Recommended architecture:** PRIMARY; static analysis over-approximates by design and escalates upward.
- **Backup:** BACKUP is compatible: its file-level tier is exactly A2's T4 output.
- **Confidence:** 0.72: parser/analyzer correctness manageable with audits; residual dynamic-feature risk is the unknown. Basis: literature (NameRTS/STARTS) + design; no experiments.

## Honesty banner

No experiments or benchmarks were executed during Phase 1 (desk arithmetic on kit data only);
no performance figure in this package is a measurement. Protocol statuses: P01–P10 COMPLETED
with original artifacts preserved verbatim in this archive; residuals declared (see
`COMPLETION_REPORT.md` and `00_AGENT_PROFILE/COMPLETION_STATUS.md`).
