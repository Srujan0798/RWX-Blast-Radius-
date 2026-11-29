# P10 — Executive Red-Team Summary

**Agent:** A1 / historical label AGENT_01 — Independent Competition Selector & Strategic Analyst  
**Target:** RWX — Blast Radius  
**Date:** 2026-11-21  
**Status:** PARTIALLY COMPLETED. The independent analytical red-team package is authored; no product attacks or experiments were executed; reports from the other six agents were unavailable in this branch.

## Verdict: SIMPLIFY PRIMARY

Keep P08 G-Lite as a staged research roadmap, but make the first Phase 2 candidate strictly **A + E + F**:

- **A — permitted baseline maps:** coverage, imports and fixtures generated from the pinned baseline under the explicit official allowance;
- **E — conservative selection and uncertainty:** union positive evidence, preserve provenance and widen when patch/dependency resolution is uncertain;
- **F — virtual-worker scheduler:** optimize integer-millisecond recorded-duration cost for each `k=1..8`; do not launch worker processes merely to represent virtual workers.

Keep AST, symbol and NameRTS-style metadata outside the submitted image until the organizer clarifies permission and an ablation demonstrates an improvement in official total without an unexplained miss. Keep NameRTS-style pruning shadow-only. A+E+F is the initial production target and backup, not a benchmark-proven winner.

## Strongest adversarial findings

1. A single omitted failing test adds 300 seconds for the whole commit. This discontinuous penalty dominates small average savings.
2. Coverage is positive evidence of observed execution, not proof that an unobserved test is irrelevant.
3. Python dynamic semantics (`getattr`, reflection, monkey-patching, decorators, descriptors, import-time effects, dynamic imports, callbacks and mutable globals) can hide dependencies from static analysis.
4. One untyped merged graph can propagate incorrect edges or prune necessary paths. Begin with separate provenance-bearing indexes.
5. Simulated makespan is not the full score: all runtime user+system CPU is added.
6. The 30 public samples cannot establish generalization to unseen final changes. Zero observed misses is a necessary gate, not a proof.
7. The P10 peer-council requirement is incomplete because A2–A7 reports are not in this branch. This dossier challenges A1's prior P07/P08 assumptions instead of fabricating peer conclusions.

## Compliance position

The current official challenge page explicitly permits baseline-derived coverage, import and fixture maps and allows sqlglot tests during build. It does not explicitly enumerate every AST/name/bytecode/accessed-name artifact. Omit uncertain artifacts pending written clarification. Never encode sample answer labels or patch-to-failing-test lookup tables in product code, maps, build context or runtime.

## Evidence labels

- `SPECIFICATION FACT`: directly stated in official challenge/scoring.
- `HIGH-CONFIDENCE RISK`: technically supported, not reproduced in this product.
- `THEORETICAL FAILURE`: plausible scenario requiring Phase 2 test.
- `UNKNOWN`: evidence unavailable.
- `PLANNED`: experiment designed but not executed.
- `VERIFIED FAILURE`: none claimed in P10.

## Limits

No starter archive, scorer, Docker image or sqlglot tree was executed during P10. No AST/name feature was tested. No amd64 CPU, memory or runtime measurements exist. No A2–A7 conclusions were available. P09 experiments remain planned.
