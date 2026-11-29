# Plugin, Tool and Development Ecosystem Inventory

## Availability status

No external skill repository, MCP server, plugin or agent harness was installed or executed on the user's Mac in P04. “Verified publicly available” means the official public repository/documentation was inspected; it does not establish local installation, account entitlement, API key, runtime compatibility or authorization.

## Recommended minimum development stack

| Layer | Candidate | Role | Recommendation |
|---|---|---|---|
| Primary agent IDE/CLI | The team's already working coding agent | Main repo navigation, file edits, tool execution | Keep as primary; do not migrate mid-build |
| Workflow skills | Superpowers and selected Matt Pocock / Addy skills | Spec, TDD, debugging, code review, task handoff | Pick non-overlapping skills, verify host support |
| Code map | Graphify or Understand Anything | Source/dependency map for human/agent exploration | Benchmark one first; alternative second |
| Agent hierarchy | Native subagents in primary harness | Research, implement, review with separate contexts | Use native features before adding a new orchestrator |
| Memory/state | Git files + issue/task records | Authoritative project and experiment state | Mandatory; memory plugin optional |
| Build and test | Python, pytest, official scorer, Docker Buildx | Correctness and runtime checks | Mandatory after starter inspection |
| Remote x86 test | Native Linux x64 runner or equivalent remote host | Validate linux/amd64 behavior | Preferred for final runtime measurements |
| Documentation | Markdown + Mermaid; optional Archify/Diagram Design | Share architecture and interfaces | Optional, not scored |

## Agent harness references

### Hermes Agent

Official repo: https://github.com/NousResearch/hermes-agent  
Docs: https://hermes-agent.nousresearch.com/docs/

Public documentation describes terminal/files, browser, agent delegation, persistent memory/session search, MCP and plugin tools. This is a broad agent runtime, not automatically a required RWX harness. Evaluate only if the primary environment lacks persistent delegation or required tool control. Security, permissions, account/API setup, and integration cost must be reviewed before adoption. Sources: official docs and tool reference in `https://github.com/NousResearch/hermes-agent`.

### DeepSeek Harness (`dsh`)

Repo: https://github.com/deepseek-ai/deepseek-harness

Its documented architecture uses Cordis, where tools/model adapter/session log/agent loop are plugins. The repository explicitly labels itself developer preview with potentially breaking compatibility changes. Suitable for architectural study or isolated experimentation; not the safest assumption for a short competition build unless pinned and smoke-tested. [Architecture](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/architecture.md).

### Grok Build / xAI CLI

Docs: https://docs.x.ai/build/overview

Documentation describes terminal-based repository interaction, headless mode, skills, plugins, MCP and dashboard/modes. Requires a SpaceXSI account or API key. Availability and paid access for this team are not verified. Treat as a potentially useful coding harness if already accessible, not a requirement.

### ECC

Repo: https://github.com/affaan-m/ECC

A broad set of skills, rules, agents, hooks, session and cross-harness adapters. It is too broad to install wholesale solely for RWX. Select only TDD/research/review/orchestration features that are supported by the chosen host; hook behavior differs by host. Source: README/changelog/cross-harness docs.

## RWX-native engineering tools

| Tool/library | Why it matters | P04 recommendation |
|---|---|---|
| Python stdlib `ast` | Parse syntax tree and collect definitions/imports | Candidate baseline tooling; validate against actual sqlglot syntax/version |
| `difflib` / strict unified-diff parser | Parse patch hunks and changed lines | Candidate, but parser must be tested on starter fixtures |
| coverage.py + pytest-cov | Per-test dynamic coverage contexts | Candidate for baseline test-to-line map; verify official permission and build-time budget |
| pytest | Baseline test collection and execution | Required by test project as applicable; inspect starter before assumptions |
| pytest-xdist | Parallel test execution during map construction/development | Optional; does not reproduce RWX's custom worker scoring semantics |
| tree-sitter | Multi-language syntax parsing | Possibly unnecessary for Python-only target; test accuracy/cost |
| NetworkX or custom adjacency tables | Static graph traversal | Prefer compact dict/list adjacency if adequate; dependency overhead matters |
| Docker Buildx | Target `linux/amd64` image on ARM dev machine | Use for packaging; benchmark on native x64 too |
| Git worktrees | Isolate parallel agent modifications | Recommended |
| GitHub Actions / native x64 runner | CI and remote architecture check | Useful, but default runner resources are not exactly scorer limits |

## MCP and plugin policy

MCP is a development-time integration protocol for tools; it is not itself an algorithm. Only connect services needed to access official docs, Git repos, issue state, or local execution. Never put MCP endpoints/API keys into the product. Keep credentials out of agent artifacts and Git. A plugin is not “connected” unless verified in the user's actual environment.

## Activation discipline

- Activate one new skill at a time.
- Pin version/commit.
- Inspect `SKILL.md`, scripts, hooks, permissions and license before trusting it.
- Test on a disposable branch.
- Record tool latency/context overhead and whether it improves a measurable task.
- Disable overlapping skills that create competing instructions.
