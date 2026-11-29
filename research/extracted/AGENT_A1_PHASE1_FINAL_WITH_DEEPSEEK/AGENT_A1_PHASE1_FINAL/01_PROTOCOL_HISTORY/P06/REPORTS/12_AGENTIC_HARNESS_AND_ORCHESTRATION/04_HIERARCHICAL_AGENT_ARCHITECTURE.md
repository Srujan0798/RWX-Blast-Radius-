# Hierarchical Agent Architecture

## Authority structure

```mermaid
flowchart TD
    U[Human team owner] --> C[Chief Architect / Integration Authority]
    C --> R[Senior Research & Architecture]
    C --> S[Senior Technical Specialists]
    C --> V[Independent Verifier / Red Team]
    R --> W1[Bounded Execution Workers]
    S --> W2[Bounded Execution Workers]
    W1 --> T[Deterministic Tests / Scorer]
    W2 --> T
    T --> V
    V --> C
    C --> G[Integration Branch]
```

## Seven specialist roles for RWX

| Agent | Role | Owned outputs | Read/write boundary | Acceptance |
|---|---|---|---|---|
| A1 | Chief architecture / integration authority | Project state, architecture, task prioritization, merge decisions, final strategy | Canonical state writer; can merge after gates | All required gates pass; decisions traceable |
| A2 | Python static-analysis specialist | Patch parser, AST/symbol extraction proposal, import/scope analysis | Dedicated worktree and owned modules | Golden AST fixtures; dynamic edge cases classified |
| A3 | Graph/dependency specialist | Baseline graph schema, indexes, reachability proposal, graph validation | Dedicated graph/data artifacts | Graph derivation reproducible; provenance available |
| A4 | Test/coverage/safety specialist | Coverage maps, test metadata, conservative selection review | Test metadata and selector interface; no hidden-answer tables | Safety tests and no prohibited patch lookup |
| A5 | Research/algorithm specialist | Research ledger, hypotheses, experiment design | Read-only main repository; may edit research files | Claims source-backed and translated to tests |
| A6 | Harness/runtime/performance specialist | Build scripts, scorer harness, container/resource measurements | Dedicated infra worktree | Official packaging and reproducible run records |
| A7 | Adversarial verifier | Test failures, counterexamples, red-team reports, compliance findings | Read-only review worktree; no self-approval | Independent challenge completed; findings resolved or accepted as risk |

The seven roles are responsibilities, not a requirement to have seven heavy local model processes running simultaneously. The user can operate seven independent online agents for research; during implementation, only execute tasks that are independent and resource-safe.

## Delegation contract

Every task request must include:
- `task_id` and parent task;
- owner agent and reviewer;
- objective and non-goals;
- source commit / branch / input artifact hashes;
- file ownership and write scope;
- permitted tools and network policy;
- exact output path and schema;
- tests/acceptance criteria;
- time/iteration/tool budget;
- stop/escalation condition.

## Worktree policy

- One write owner per path at a time.
- Any two agents modifying overlapping paths must be serialized or placed behind explicit integration plan.
- Research and review agents default to read-only.
- Every code-writing agent receives a separate Git worktree (or separate clone) from the same integration base.
- Agent completion does not auto-merge. A7 verifies, A1 integrates.

## Senior supervision without duplicate work

Senior models review task plan before execution, inspect diff/test report after execution, and ask only for a missing check or focused correction. They do not routinely rewrite a worker's code. Escalate to a high-tier agent when a worker fails twice, has unresolved ambiguity, changes an interface, or affects scoring/safety-critical logic.
