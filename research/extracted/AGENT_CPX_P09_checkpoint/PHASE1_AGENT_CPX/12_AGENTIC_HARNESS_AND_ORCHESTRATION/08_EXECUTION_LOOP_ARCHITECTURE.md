# 08 — Execution loop architecture
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

## The 14-step master loop (A1 drives it; one iteration = one task-graph node)
| # | Step | Mechanism (deterministic where possible) | Output |
| --- | --- | --- | --- |
| 1 | Observe project state | `git log -5 main`, `taskgraph.py ops/taskgraph.json …` (status, ready set), last eval JSON | state snapshot |
| 2 | Identify outstanding objective | the highest-priority ready node: longest remaining path first (same rule as the E-P6-3 scheduler) | node id |
| 3 | Decompose | only if the node is > 3 h or touches > 1 owner's paths → split into child nodes (`writing-plans`) | ≤ 4 children |
| 4 | Build/update DAG | edit `ops/taskgraph.json` (A1 only); `taskgraph.py` must exit 0 | validated graph |
| 5 | Assign responsibility | owner field + `outputs` paths | card |
| 6 | Select model | routing rule (03) | `model:` |
| 7 | Load skills/tools | subagent definition (`skills:`, `tools:`) | — |
| 8 | Execute | subagent in worktree, `maxTurns` bound | diff + 5-line return |
| 9 | Capture outputs/traces | hooks → `events.jsonl`; `total_cost_usd` for scripted runs | trace |
| 10 | Acceptance test | the card's command; exit code decides | pass/fail |
| 11 | Review | A2 or a script, reviewer ≠ owner (F7); full diff only on triggers (04) | review record |
| 12 | Update memory/state | merge to `main`; status `done`; DECISIONS.md if a decision changed (A1) | commit |
| 13 | Refine next task | if acceptance revealed a gap → new node with a test; never silently widen the current one | graph diff |
| 14 | Escalate/recover | retry budget, then `escalated` → A1; rate-limit requeue; circuit breaker | event |

**Global stop conditions:**
- Every mandatory node is `done`.
- **Or** the freeze time (Sun 10:00 UTC) is reached; then the best passing candidate is submitted.
- **Or** the human lead halts the loop.

## Sub-loops (each has start, stop and budget; none may start another loop of its own kind)
| Loop | Starts when | Steps | Stops when (success) | Hard stop (budget) | Owner |
| --- | --- | --- | --- | --- | --- |
| Research | an H-tier question has no evidence (e.g. a rule interpretation) | find official source → read full text → extract claim with quote → classify evidence → write hypothesis + test | claim recorded with source ID, or marked UNRESOLVED | 45 min or 3 sources | A1 / A2 |
| Coding | a ready node with a test (TDD) | red test → minimal code → green → refactor | acceptance exit 0 | `maxTurns` 60; retry ≤ 2 | A3/A4/A7 |
| Testing | a new product behaviour or a corpus change | write/extend tests → run → record | tests pass on `main` | 1 h per node | A6 |
| Debugging | acceptance fails | reproduce → isolate (systematic-debugging) → fix → regression test | failing case passes + regression test added | 2 attempts, then escalate to the next tier (diagnosis only) | owner → senior |
| Performance | a candidate passes G1 | measure (median of 5, native x86) → change → re-measure | Δ CPU < 0 with Δ misses = 0 | 1 h per idea; ≤ 3 ideas | A5/A4 |
| Architecture review | a D-level decision, or a contract change after N2 | evidence pack → other-family review → A1 decision | decision recorded | 1 review round; then human | A1 + A2 |
| Integration | a node passes review | rebase on `main` → full unit + eval → merge | merged, eval not worse | 2 rebase attempts | A1 |
| Adversarial verification | before G1 and G3 | A2 tries to construct a miss (new mutant kinds, edge diffs) → each becomes a corpus case | 0 new misses, or each miss fixed + kept as a regression test | 1 h | A2 + A6 |

## Recursion control (avoids uncontrolled invocation)
- Spawn depth 1: workers cannot spawn workers (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH=1`, S-130).
- At most 3 workers run at once (D-32).
- Only A1 creates nodes. A worker that needs more work returns `STATUS: blocked` with a proposed node; it never creates one.
- No loop self-triggers. The Stop hook is not used to "force continue" (a Grok/CC option, S-151, S-131), because the continuation decision belongs to the control plane.
- Each loop's budget is in the card. Exceeding it changes the status to `escalated`, which only A1 can clear.

## Why the judge is a test, not a model
- Intrinsic self-correction without external feedback fails to improve reasoning (S-160).
- Debate's gains are mostly explained by majority voting (S-163).
- LLM judges have position, verbosity and self-enhancement biases (S-168).
- So steps 10–11 put an executable check first, and a model's review only where no check exists.
