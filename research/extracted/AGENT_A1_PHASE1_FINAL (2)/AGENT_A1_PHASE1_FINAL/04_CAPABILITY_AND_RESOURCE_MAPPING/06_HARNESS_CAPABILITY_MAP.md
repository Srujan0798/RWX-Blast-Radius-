# Harness and Loop Engineering Map

## Desired developer harness

The required harness does not need to be a new agent platform. It needs a reliable control loop around the coding agent(s).

```text
Protocol / issue
      ↓
Task graph + acceptance criteria
      ↓
Model router → specialist subagent(s)
      ↓
Isolated Git worktree
      ↓
Implementation + unit tests
      ↓
Static checks + official local scorer
      ↓
Structured run record (CPU, time, score, artifact hash)
      ↓
Fresh-context reviewer / red team
      ↓
Integration gate → decision ledger
```

## Required harness functions

1. **Task contracts:** task ID, owner, prerequisites, input/output files, acceptance tests, deadline and escalation path.
2. **Context provisioning:** share canonical source files and only task-relevant excerpts. Do not paste whole history into every worker.
3. **Tool permissions:** read-only research by default; write access scoped to a worktree; network/tool policy separated from product runtime.
4. **Isolation:** one branch/worktree per implementation agent; deterministic base commit and dependency lock.
5. **Evaluation:** run unit tests and the official scorer. A model saying “looks correct” is not a test.
6. **Observability:** command, exit status, stdout/stderr, resource usage, timing, commit, container image and result recorded.
7. **Recovery:** bounded retries; revert or quarantine broken outputs; never silently overwrite known-good artifacts.
8. **Review:** spec-compliance and code-quality reviews in different contexts; red-team focuses on false-negative risk.

## Loop design

- Fast inner loop: focused unit tests / static lint after each code change.
- Middle loop: all relevant test/parser/graph/scheduler tests before integration.
- Outer loop: official sample scorer, score decomposition and runtime measurement.
- Release loop: clean build, no-network runtime test, strict stdout/output contract, artifact size, hash, repeatability.

Stop a loop when two successive iterations fail to improve the stated metric or the experiment does not answer its hypothesis. Preserve each run.

## Harness options — decision

| Option | Potential benefit | Cost/risk | P04 disposition |
|---|---|---|---|
| Native primary IDE/CLI subagents | Lowest integration cost; available skills/hooks | Host-specific semantics | Default if already working |
| ECC | Reusable skills/rules/hooks/memory/cross-harness tools | Large surface; differing host support | Selective inspection, not full install |
| Hermes Agent | Standalone tool/memory/subagent/cron/MCP runtime | Another process/runtime/permissions and setup | Compare only if a clear gap exists |
| DeepSeek Harness | Plugin-composable model/tools/session loop | Developer preview and breaking changes | Research only unless pinned smoke test succeeds |
| Grok Build | CLI, headless scripting, skills/plugins/MCP | Account/API requirement, provider dependency | Use if already provisioned and useful |
| Custom deterministic runner | Exact command, task, test and benchmark contract | Small upfront code cost | Recommended for project-specific evaluation and ledgers |

## Important distinction

The harness manages development. The product is not a multi-agent framework. The product should start, parse, traverse compact maps, make a selection and emit valid JSON under strict resource limits. No network, remote memory, API call, UI, or agent swarm is assumed at runtime.
