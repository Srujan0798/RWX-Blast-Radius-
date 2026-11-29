# Model Routing Matrix

## Routing rule

Route by **task risk, ambiguity, tool need, context size and verification method**, not brand name or assumed model leaderboard. Model availability, plan entitlement, rate limits and API keys have not been verified in this dossier.

| Task | Intelligence tier | Recommended routing | Parallelism | Required verifier | Escalation condition |
|---|---|---|---|---|---|
| RWX architecture / scoring trade-off | High | One lead model drafts; two independent high-capability models critique critical decisions | 2–3 independent analyses | Official scorer math + A1 decision | Any unresolved disagreement affecting misses/score |
| Research paper extraction | High / specialist | Research-capable model with source access; another model validates citations/claims | 2 per paper cluster | Original paper/repository | Abstract-only or contradictory result |
| Python AST/static analysis design | High specialist | Strong code-reasoning model, then one independent reviewer | 1 owner + 1 reviewer | Unit/property tests, AST fixtures | Dynamic Python construct has no safe handling |
| Bounded implementation | Medium/high coding | One worker per isolated worktree/task contract | As many as genuinely independent tasks; cap by resources | Test agent + architect approval | Repeated tool/build failure or scope drift |
| Routine tests/docs/schema | Medium or low-cost | Low-cost tool-capable model or deterministic scripts | Parallel safe if files don't overlap | Schema/test command | Any non-deterministic or ambiguous output |
| Performance analysis | High specialist + deterministic profiler | Model interprets measurements; scripts collect them | One benchmark owner at a time per constrained machine | Repeated pinned runs | No reproducibility or machine contention |
| Security/compliance review | High independent | Read-only red-team model, separate context | 1–2 | Rules traceability and human sign-off | Suspected forbidden lookup or network dependency |
| Mechanical formatting/manifest | Low-cost / deterministic script | Script first; model only for exceptions | High | File/hash validator | Any mismatch |

## High-tier model use

Spend high-tier context on decisions that are costly to reverse:
- safety semantics and fallback design;
- Python dynamic dispatch edge cases;
- official scoring equation and worker allocation;
- final generalization risks;
- hard-to-diagnose failures;
- architecture and integration review.

## Medium-tier work

Delegate only tasks with closed inputs and testable outputs:
- generate AST fixture tests from a supplied spec;
- implement a small parser or serializer behind an interface;
- document a fixed module;
- convert measurements to a report;
- add an agreed test without modifying unrelated code.

## Mechanical automation

Prefer scripts over models for:
- schema validation;
- JSONL checks;
- file hashing;
- build metadata;
- test timing collection;
- CSV/Markdown generation;
- branch status and merge checks.

## Model evaluation rubric (before routing)

Do not assume model superiority. Score a candidate on a representative fixed task set:
1. Correctness against tests.
2. Tool-call reliability.
3. Constraint adherence.
4. Quality of evidence/citations.
5. Rate of regressions introduced.
6. Time to accepted artifact.
7. Token/API cost if known.

A model with lower cost but high rework may be more expensive in total.

## No blind council voting

Each model first submits independently. The synthesis agent identifies disagreements and converts them into either a source check or experiment. The central authority chooses based on reproducible evidence, not response count.
