# P08 — Agent Ownership Matrix

These are proposed Phase 2 assignments for seven agents. They are not claims that six other agents' dossiers were reviewed in this branch. Only A1's P01–P07 cumulative dossier was available; the central orchestrator should reconcile other agents before final ownership lock.

| Agent | Role | Owns | Model tier | Reviewer |
|---|---|---|---|---|
| A1 | Chief architect/integration | Contracts, ADRs, task graph, integration branch, final decision | High | A7 |
| A2 | Input, diff and output contracts | Environment loader, patch parser, output serializer/validator | Specialist/high on edge cases | A7 |
| A3 | Baseline map pipeline | Import, coverage, fixture maps, manifest/provenance | Specialist | A7 + A1 compliance |
| A4 | Optional Python static analysis | AST spans, symbol mapping, optional name graph | High specialist | A7 compliance + A5 |
| A5 | Impact selection and safety | Candidate union, risk controller, fallback | High for design; specialist implementation | A7 |
| A6 | Scheduler and performance | LPT sweep, score calculator, profiling, Docker/resource budgets | Specialist | A1 + A7 |
| A7 | Independent verification/red team | Compliance, tests, held-out split, output validation, clean-room build | High reviewer | A1 adjudicates |

## Routing rules

- High-capability: architecture trade-offs, dynamic Python semantics, compliance interpretations, difficult debugging and final review.
- Specialist: AST/graph design, scoring math, parser edge cases and performance.
- Medium execution: bounded implementation with typed interface and acceptance test.
- Mechanical: format, generate manifest, hash validation, JSON shape checks.

No specific model provider is mandated; account/API access, quotas and cost must be verified. Use one primary coding harness.

## Review policy

Every code-bearing task has a different implementer and reviewer. A1 approves integration. A7 owns adversarial acceptance and does not sign off its own implementation. Changes are isolated by file ownership or Git worktree; A1 controls shared interfaces.
