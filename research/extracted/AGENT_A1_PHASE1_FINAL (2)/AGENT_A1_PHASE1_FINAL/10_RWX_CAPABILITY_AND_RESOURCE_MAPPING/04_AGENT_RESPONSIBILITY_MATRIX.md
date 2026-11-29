# Seven-Agent Responsibility and Dependency Matrix

The seven agents work on distinct responsibilities with one central integration authority. Assignments are recommended Phase 2 roles; the P04 research itself has not spun up or tested these workers.

| Agent | Authority / specialization | Core tasks | Parallelism | Required output | Review gate |
|---|---|---|---|---|---|
| A1 | Chief architect / protocol and compliance | Product boundary, source-of-truth, architecture decisions, contracts, integration and scope | Sequential authority; reviews all | ADRs, module interfaces, integration decision | Human/central approval |
| A2 | Diff + Python static-analysis specialist | Unified diff parser, AST extraction, changed files/symbols, import/module index | Parallel after Pinned-base contract | Diff/AST module and tests | A7 adversarial tests |
| A3 | Baseline coverage + test/fixture mapping specialist | Allowed base-only coverage maps, test metadata, fixture relationships, provenance | Parallel after Pinned-base environment available | Map builder, map schema, provenance docs | A1 fairness review + A7 audit |
| A4 | Impact-selection algorithm specialist | Candidate test selection, dependency propagation, uncertainty handling, conservative fallback | Depends on A2/A3 schemas; can research in parallel | Selection-policy module and unit tests | A7 false-negative-focused review |
| A5 | Worker scheduling/performance specialist | Duration normalization, partitioning, worker count, CPU/makespan cost model | Can research independently; integrates with A4 | Scheduler and exact score model tests | Official scorer comparison |
| A6 | Harness/build/reproducibility engineer | Docker build, pinned dependencies, amd64 packaging, output contract, test/benchmark automation, logs | Parallel from day one on isolated branch | Container/harness, reproducible commands, release checks | A1 + scorer validation |
| A7 | Independent QA/red-team | Test gaps, malformed inputs, missed-failure risks, generalization, process/resource compliance | Independent of code authors | Counterexample suite and sign-off report | Cannot approve own code |

## Dependency graph

`Official starter/scorer inspected → shared input/output contracts → A2/A3 map interfaces → A4 selection ↔ A5 scheduling → A6 packaging and integrated scorer → A7 adversarial validation → A1 integration/submit`.

A2, A3, A5's theory, A6 packaging research and A7 threat-model research can run concurrently. Integration of selectors/schedulers waits for interface definitions. Final sign-off is sequential.

## Ownership controls

- One owner per source file/module; no concurrent writes to the same worktree.
- Use branches/worktrees for independent agents.
- Shared interface schemas are frozen before parallel implementation.
- Every PR/patch includes tests and exact reproduction commands.
- A7 uses a fresh context and does not author the component it reviews.
- A1 owns merges, scope and decision ledger; agent seniority does not imply merge authority.
