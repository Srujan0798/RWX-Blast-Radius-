# P05 — Research Paper Intelligence & Algorithm Discovery

**Agent:** AGENT_01 — Independent Competition Selector & Strategic Analyst  
**Protocol:** P05 / v1.0  
**Target:** RWX — Blast Radius only  
**Mode:** Online research and engineering-hypothesis preparation; no product implementation.

## Scope and evidence boundary

This dossier examines regression-test selection foundations, Python-specific methods, NameRTS, dynamic dependency techniques, static analysis, graph methods, coverage, risk-aware safety, scheduling, and prioritization. It translates research into Phase 2 experiments. It does **not** claim to have run the RWX starter, reproduced papers, benchmarked code, or validated a selector against the official scorer.

Research findings from papers are labelled as paper-reported and are not represented as RWX results. Claims about NameRTS are based on the accessible full paper and public research repository/source files inspected online. The repository was not cloned and executed locally; dataset reproduction was not performed.

## Files

See `00_EXECUTIVE_RESEARCH_SUMMARY.md` for the decision-level synthesis. `01_RESEARCH_BIBLIOGRAPHY.csv` records primary literature and documentation. `04_NAMERTS_DEEP_ANALYSIS.md` is the central Python-specific technical analysis. `15_ENGINEERING_HYPOTHESES.md` and `16_PHASE2_EXPERIMENT_QUEUE.md` convert the research into testable follow-up work.

## Evidence classifications

- **VERIFIED:** Directly supported by the cited paper, source repository or official documentation.
- **CROSS-VERIFIED:** Supported by more than one authoritative source.
- **INFERENCE:** Derived from source findings and the RWX rules.
- **HYPOTHESIS:** A candidate method awaiting Phase 2 experiments.
- **UNRESOLVED:** Information or permission boundary not established by inspected sources.
- **REJECTED:** Not appropriate for this competition or contradicted by evidence.

## Primary conclusion

A promising Phase 2 candidate is a **conservative, baseline-derived hybrid selector**: allowed baseline test-coverage/import/fixture information plus lightweight Python structural/name dependencies, with explicit widening/fallback for dynamic or unresolved changes. NameRTS is the closest research analogue, but its reported safety and evaluation target do not establish zero missed RWX failures. The 300-second per-commit miss penalty makes safety and generalization the dominant validation gate.
