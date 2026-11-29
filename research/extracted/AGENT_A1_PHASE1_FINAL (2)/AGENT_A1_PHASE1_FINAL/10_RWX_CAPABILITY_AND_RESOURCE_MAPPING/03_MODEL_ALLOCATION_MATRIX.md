# Model Allocation Matrix — Task-Based Routing

## Principle

No model is assumed to be universally best. Route by task difficulty, context load, tool requirements and measured review quality. Model entitlements/API availability are not independently verified in this dossier; the user's stated multi-agent access is treated as an available operational intention, not a tested subscription inventory.

| Task | Minimum tier | Preferred worker pattern | Required verification |
|---|---|---|---|
| Challenge-rule interpretation / fairness boundary | High reasoning | Two independent high-tier analyses + one adversarial reviewer | Exact quote from official rules; unresolved issues flagged |
| Architecture and algorithm trade-offs | High reasoning | Architect + independent critic | Reproducible experiment design; written ADR |
| Research-paper synthesis | High reasoning | Research specialist + source checker | DOI/arXiv/publisher source; assumptions and limits |
| Hard Python AST/diff debugging | High reasoning | Specialist coder + fresh-context debugger | Reduced reproducer and regression test |
| Static map schema and data-model review | High reasoning initially | Architect once, mid-tier implementers | Schema tests, coverage/provenance checks |
| Bounded parser/index implementation | Mid-tier with coding tools | One worker per isolated module | Unit tests, lint, type/static checks |
| Unit/edge-case test generation | Mid-tier | Test specialist + reviewer | Tests execute; no LLM judge as sole oracle |
| File/source extraction and inventory updates | Low-cost model or deterministic script | Script first; model for interpretation only | Counts, schema and checksums |
| Format conversion, CSV generation, hashing | Deterministic scripts | No LLM required | Programmatic validation |
| Benchmark orchestration | Deterministic harness | Script/container | Scorer output, CPU, memory, run metadata |
| Red-team failure analysis | High reasoning | Independent reviewer not author of code | Concrete counterexample or risk experiment |
| README/architecture diagrams | Mid/low | One author | Human review; docs match implementation |

## Routing policy

1. Use a premium model only when an error has high downstream cost, the design space is ambiguous, or a reviewer must challenge a complex claim.
2. Use mid-tier agents for bounded modules after interfaces, inputs, outputs and acceptance tests are fixed.
3. Use scripts for repeatable arithmetic, schema validation, checksums, file inventory and benchmark aggregation.
4. Keep workers on isolated Git branches/worktrees. A worker cannot merge its own unreviewed change.
5. Each agent report must include sources, files changed, tests run, exact commands and unresolved questions.
6. A model's confident statement is a hypothesis until grounded in repository evidence or execution.

## Suggested seven-agent division

See `04_AGENT_RESPONSIBILITY_MATRIX.md`. High-tier models are concentrated in A1 architecture, A2/A3 hard static-analysis design, A6 harness review and A7 red-team. Routine code/test work is delegated after interface freeze.

## Model-selection experiment for Phase 2

For the same bounded task (e.g., implement a standalone unified-diff changed-file parser against a supplied test contract), compare candidate models on:
- Acceptance tests passed.
- Number of unsupported assumptions.
- Correct handling of malformed inputs.
- Review findings after a fresh reviewer.
- Wall time and tool/API cost.

Do not compare only prose quality. Do not assign universal rankings from a single benchmark.
