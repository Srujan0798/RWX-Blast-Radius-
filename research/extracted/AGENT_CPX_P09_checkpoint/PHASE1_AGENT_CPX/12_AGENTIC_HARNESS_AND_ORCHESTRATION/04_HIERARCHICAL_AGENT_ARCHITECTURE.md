# 04 — Hierarchical agent architecture (seven agents, four tiers)
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

The roles and file ownership A1–A7 come from P04 file 04 and are unchanged. P06 adds tiers, delegation contracts, concurrency limits and harness configuration.

## Tiers
| Tier | Agents | Protocol responsibility | Harness form |
| --- | --- | --- | --- |
| T1 Chief architect | **A1** Orchestrator/Architect (under the human lead) | strategy, decomposition, critical decisions, integration approval | main Claude Code session in the integration checkout |
| T2 Senior specialists | **A3** Static-analysis & graph, **A4** Algorithm | algorithm architecture, test-impact analysis, performance design | CC subagents `.claude/agents/a3.md`, `a4.md` |
| T3 Execution | **A5** Perf & benchmark ops, **A6** Testing/corpus, **A7** Coding & docs | bounded implementation, tests, docs, benchmark prep | CC subagents `a5.md`, `a6.md`, `a7.md` (A5 mostly runs scripts) |
| T4 Verification | **A2** Critical reviewer, **plus deterministic gates** (CI, `eval/run.py`, `taskgraph.py`) | independent validation, regression detection, acceptance, compliance | separate `codex exec` read-only process (S-146), plus scripts |

**Why T4 is mostly scripts:** "presence of a verifier is not a silver bullet" ([MAST, S-164](https://arxiv.org/abs/2503.13657)), and verification failures (FM-3.1–3.3) were 6.2–9.1 % of failure modes each in its 1,600+ traces. Regression detection and acceptance are therefore executable checks. A2 reviews what tests cannot check: compliance, design and test adequacy.

## Delegation contract (task card = one task-graph node, 11)
Every delegation carries the 15 fields (id, name, owner, objective, deps, tier, skills, tools, inputs, outputs, acceptance, deadline, status, retry, review). In addition:
- **Boundaries:** the `outputs` paths are the only writable paths; everything else is read-only (enforced by the PreToolUse guard, 12).
- **Return format:** `STATUS: done|failed|blocked` · `CHANGED:` file list · `TEST:` command + last line · `NOTES:` ≤ 5 lines · `EVIDENCE:` IDs.

This follows Anthropic's finding that "Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries" (S-156). Missing context is the first failure class in Cognition's "Share context" principle (S-158), so the card links the decisions it depends on.

## Concurrency and nesting limits (D-32)
| Limit | Value | Basis |
| --- | --- | --- |
| Concurrent worker agents | **3** (`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS=3`) | E-P6-3: makespan is 16.0 h at every cap from 3 to 7 vs 17.0 h at 2 and 23.75 h at 1. With N4 moved to A5 (D-40) it is 14.75 h, the critical path, at caps 3–7. More agents add nothing on this DAG. CC default is 20 (S-130). |
| Nesting depth | **1** (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH=1`): subagents cannot spawn subagents | CC default is 3 layers (S-130). Prevents uncontrolled recursion. Hermes also defaults to depth 1 (S-149). |
| Concurrent full sqlglot test runs (Mac) | **2** while the Docker VM is up | E-P6-4: one full run = 2.07 GB peak RSS, ≈ 129 s CPU, single core (sandbox x86; Mac arm64 numbers UNTESTED) |
| Agent teams | **off** | experimental, ≈ 7× tokens, overwrite risk (S-137, S-139) |

## Subagent definition template (fields OFFICIALLY DOCUMENTED, S-130; behaviour UNTESTED until T0)
```markdown
---
name: a4-algorithm
description: Algorithm engineer for selector/decide.py and selector/pack.py. Use for DAG nodes N6, N7, N9, N11 only.
tools: Read, Grep, Glob, Edit, Write, Bash
model: sonnet
permissionMode: acceptEdits
maxTurns: 60
isolation: worktree
skills: [test-driven-development, verification-before-completion, rwx-task-protocol]
---
You own only the paths in the task card's `outputs`. Work from the card and the files in `inputs`.
Return the 5-line contract. Never edit DECISIONS.md, CLAUDE.md, ops/ or another agent's paths.
```
Notes:
- **Project-scope** subagents may set hooks, MCP servers and permissionMode. **Plugin** subagents ignore those fields (S-130), so ours live in `.claude/agents/`, not a plugin.
- The `skills:` field preloads the full skill content (S-130). Only the skills the role needs are listed.
- `skills:` is **not** an allowlist. The docs say subagents "can still invoke unlisted project, user, and plugin skills" (S-130). The real restriction is therefore what exists on disk: only the 8 project skills (06), and an empty `~/.claude/skills` on the Mac (T0 check).
- `isolation: worktree` branches "by default from your default branch" (S-130). A dependent task therefore starts only after its dependencies are **merged to `main`**. "Done" in the graph means merged, not merely committed on a branch.
- At `maxTurns` the output is returned marked partial (S-130). The control plane treats partial as `failed`.

## Ownership, dependencies and parallelism
- **File ownership:** each path belongs to one agent (P04 file 04 table). `taskgraph.py` check F6 rejects a graph in which two different owners write overlapping paths (E-P6-3 seeded fault: detected). Same-owner sequential edits are allowed, e.g. N6 → N9 on `selector/decide.py`.
- **Parallel streams** in Phase 2 (from E-P6-3 simulation):
  - A3 maps (N3, N14; N4 moves to A5 per D-40)
  - A6 corpus (N5) and later eval (N8)
  - A4 packer (N7), then rules (N6)
  - A7 I/O (N15), and A5 determinism, coverage run and CPU profiling (N13, N4, N10)
  - Peak useful parallelism is 3.

## Conflict resolution
1. **Contract or code conflicts** are prevented by ownership. If one occurs anyway, the merge is blocked and A1 decides with the test results.
2. **Technical disagreement:** each side states a falsifiable test. A1 runs it. The result decides, not the number of agents in favour.
3. **Interpretation of official rules:** reviewed by the other model family, then the human lead decides. Undecidable items are recorded as UNRESOLVED (18).

## Output verification and supervision without redoing work
- **Seniors read:** the acceptance command's exit code, the diff stat, and the 5-line return.
- **They open the full diff only when:** the test fails twice, a path outside `outputs` changed, the diff exceeds 300 lines, or it touches the decision layer.
- This keeps supervision cheap. Every merge still passes the deterministic gates.

## Retry and recovery
| Event | Action |
| --- | --- |
| acceptance fails | `failed` → `ready` with the failing output attached; retry budget 0–3 per card (F8) |
| `maxTurns` reached / context exhausted | treated as failed; next attempt starts fresh with a smaller card (split task) |
| rate-limit / provider outage | **requeue without counting a failure** (Hermes exit-75 semantics, S-149); after 2 → switch harness (Grok Build) or model |
| terminal error (auth, quota) | circuit breaker: stop dispatching that model, A1 notified (Hermes exit-78 semantics) |
| budget exhausted | `escalated` → A1 re-plans; never silently loops |

## Integration boundaries
- Only A1 merges into `main`, after tests pass and the reviewer has signed off.
- Agents commit only on their own task branch (`agent/<task-id>`) in their own worktree.
- `main` is protected. The product image is built only from `main`.
