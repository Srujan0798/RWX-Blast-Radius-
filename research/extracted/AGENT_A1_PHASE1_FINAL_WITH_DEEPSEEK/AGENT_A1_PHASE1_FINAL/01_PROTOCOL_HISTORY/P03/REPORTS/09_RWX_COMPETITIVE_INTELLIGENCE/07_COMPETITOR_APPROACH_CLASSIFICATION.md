# P03 — Competitor Approach Classification

The table distinguishes actual public evidence from algorithm classes that are merely relevant to investigate.

| Approach class | Public competitor evidence in this P03 audit | Classification | Phase 2 relevance |
|---|---|---|---|
| Simple file-based selection | No current-team implementation inspected | UNKNOWN | Baseline comparator only |
| Test-file / import mapping | Official rules explicitly allow baseline-derived import maps | VERIFIED as permitted; no competitor attribution | High |
| Coverage-driven selection | Official rules explicitly allow baseline-derived coverage maps | VERIFIED as permitted; no competitor attribution | High |
| AST-based analysis | No current competitor implementation inspected | UNKNOWN / technical hypothesis | High potential to investigate |
| Symbol-level impact analysis | No current competitor implementation inspected | UNKNOWN / technical hypothesis | Potential; depends on sqlglot structure and time |
| Dependency graphs | Public chat does not establish use in this challenge | UNKNOWN as competitor fact; technical hypothesis | High potential to investigate |
| Program slicing | No verified competitor evidence | UNKNOWN / technical hypothesis | Potentially complex; test value before adopting |
| Dynamic test execution | Official rules explicitly permit running sqlglot tests at build time to generate maps; runtime test execution is charged CPU | VERIFIED as permitted in scoped circumstances | Build-time maps; runtime cost trade-off |
| Historical test-impact data | No public competitor evidence; patch-to-failure lookup is expressly prohibited | NOT PERMITTED when precomputed by patch/edit answer | Avoid |
| Hybrid static/dynamic analysis | No current-team implementation inspected | UNKNOWN / technical hypothesis | Strong Phase 2 candidate to validate |
| Runtime-aware worker scheduling | The scoring formula directly rewards lower max worker load but charges 2 seconds per nonempty worker and all CPU seconds | Scoring-derived opportunity; no competitor attribution | High |
| Multi-model / subagent workflow | Public chat self-reports | PUBLICLY DOCUMENTED SELF-REPORT | Development-time only; not product moat |

## Verified allowed/prohibited boundary

The official rule expressly permits maps built from the pinned sqlglot commit, naming coverage, imports and fixtures as examples. It expressly prohibits a precomputed table mapping a patch or a kind of edit to the tests it breaks. Top entries may be read. This is the controlling boundary; ambiguous techniques should be submitted to organizer clarification rather than stretched by inference.

## What the score cannot reveal

A single total does not disclose a competitor's selected test count, missed-commit count, worker assignments, worker makespan, container CPU time, static-map design or execution architecture. Do not reverse-engineer these as facts from a leaderboard number.
