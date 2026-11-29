# P06 — Agentic Harness & Orchestration: Executive Summary
Agent CPX · P06 v1.0 · 2026-11-21 (work 12:17–~12:55 UTC) · RWX — BLAST RADIUS · cutoff Sun 22 Nov 16:00 UTC

## Bottom line
- **Use a controlled, minimal development system:**
  - one central authority (human lead + A1 in Claude Code);
  - ≤ 3 concurrent worker subagents, each in its own git worktree, nesting depth 1;
  - a cross-family reviewer (Codex, read-only, separate process);
  - two hooks, 8 project skills, and no plugins or MCP servers;
  - a 168-line JSON task-graph validator in place of any graph engine.
- **Tests decide.** Model review is advisory, and majority voting is not used.
- **Infrastructure costs ≈ 1.25 h** of the ≈ 27 h left.
- **Nothing from this layer ships.** The product remains stdlib Python + precomputed maps (D-19, D-34).

## Most important findings
| # | Finding | Evidence class | Source |
| --- | --- | --- | --- |
| 1 | More agents stop helping at 3. On the Phase 2 DAG, makespan is 23.75 h (1 agent), 17.0 h (2), **16.0 h at every cap from 3 to 7**. Moving N4 from A3 to A5 cuts it to **14.75 h = the critical path** (D-40). | INDEPENDENTLY VERIFIED (our reproducible simulation; inputs are planning estimates) | E-P6-3 |
| 2 | A JSON task file + stdlib validator is enough: 20 nodes validated in ≈ 36–39 ms, byte-identical output on re-run, **6/6 seeded faults and 1/1 illegal state transition detected**. No graph engine needed (D-31). | INDEPENDENTLY VERIFIED (sandbox) | E-P6-3 |
| 3 | One full sqlglot test run peaks at **2.07 GB RSS**, using ≈ 129 s of CPU on 1 core; 2 concurrent runs on 2 vCPU took 175–181 s each. Worktrees cost 0.13–0.15 s and 17.4 MB each. → ≤ 2 concurrent test runs on the 24 GB Mac with the Docker VM up. | measured on x86 sandbox; Mac UNTESTED | E-P6-4 |
| 4 | `test_generator_memory` (Trino subtest) **failed in 3/3 serial runs and passed in 4/4 concurrent runs** of the sqlglot suite at eb11aec: a nondeterministic test in the scored suite. | measured; cause UNRESOLVED | E-P6-4, U-P6-04, R-38 |
| 5 | Debate is not a decision mechanism. Majority voting explains most debate gains (S-163); debate underperforms self-consistency at equal responses (S-160); self-correction fails without external feedback (S-160); model errors correlate strongly, even across providers (S-162); LLM judges favour themselves (S-165). → tests decide; review is cross-family (D-33). | research (paper-reported, not RWX results) | S-160, S-162, S-163, S-165 |
| 6 | Claude Code documents what we need: subagents with `isolation: worktree`, `maxTurns`, concurrency limit (default 20) and depth limit (default 3); blocking PreToolUse hooks; `disableBypassPermissionsMode`; a shell-only sandbox that **fails open** unless `failIfUnavailable` is set. Its public repo has **no harness source**, so all of this is OFFICIALLY DOCUMENTED until T0. | OFFICIALLY DOCUMENTED | S-130, S-131, S-134, S-135 |
| 7 | `claude -p` **without** `--bare` runs a project's hooks and `.mcp.json` "even in a folder you've never trusted". → never run it inside third-party trees (R-41). | OFFICIALLY DOCUMENTED | S-138 |
| 8 | Agent teams are experimental, ≈ 7× tokens, and "Two teammates editing the same file leads to overwrites" → REJECTED. Multi-agent research used ≈ 15× chat tokens (vendor-reported). | OFFICIALLY DOCUMENTED | S-137, S-139, S-156 |
| 9 | Of the 30 skills, only Graphify (gated) is ACTIVATE. 4 Superpowers SKILL.md files are **copied** (pinned blobs) instead of installing a plugin that injects a SessionStart hook. Karpathy, Ponytail and gstack are re-authored as patterns. 22 are ignored or rejected. 6 verdicts were refined from P04, each with a reason. | PUBLICLY IMPLEMENTED (E-P6-2 probe at pinned commits) | 05 CSV, E-P6-2 |
| 10 | Hermes Agent and DeepSeek Harness are not used as harnesses: Hermes' self-modifying skills cause drift, and DSH's own SAFETY.md says it "must not be treated as secure or production-ready". Their best ideas are adopted as patterns: claim lock, exit-75 requeue vs exit-78 circuit breaker, "a diff never completes a task", and the event-sourced log. | PUBLICLY IMPLEMENTED (code read) | S-149, S-150 |

## Decisions added (D-31 … D-41)
1. D-31: no graph engine.
2. D-32: concurrency 3, depth 1 and resource tokens.
3. D-33: tests decide, with cross-family advisory review.
4. D-34: product boundary test.
5. D-35: skill registry.
6. D-36: two hooks only.
7. D-37: harness roles.
8. D-38: git is the memory of record, and auto memory is off.
9. D-39: permission and sandbox settings.
10. D-40: N4 moves to A5.
11. D-41: reliability-ledger rules.

## What P06 did not do
- It did not install or run any harness or model on the team Mac.
- It did not build the RWX product or touch the starter kit.
- It did not invent benchmark numbers.
- Every Claude Code, Codex and Grok behaviour stays UNTESTED until the T0 checks in 17.

## Files
| # | File | Content |
| --- | --- | --- |
| 01 | ecosystem comparison | 5 harnesses × 15 dimensions |
| 02 | nine-part architecture | 9 parts + 9 layers × 9 fields |
| 03 | routing | rules and RWX examples |
| 04 | hierarchy | 7 agents, 4 tiers, contracts and limits |
| 05 | skill matrix (CSV) | 30 skills |
| 06 | registry | skills, plugins, hooks, MCP and CLIs |
| 07 | harness | — |
| 08 | loops | — |
| 09 | memory and context | — |
| 10 | control plane | — |
| 11 | task graph | 20 nodes × 15 fields |
| 12 | security | — |
| 13 | evaluation | — |
| 14 | dev-time diagram | — |
| 15 | product-time diagram and boundary | — |
| 16 | P0–P3 priorities | — |
| 17 | Phase 2 blueprint | — |
| 18 | unresolved questions | — |

Supporting folders:
- `tools/` and `evidence/` hold the E-P6-0 … E-P6-4 artifacts.
