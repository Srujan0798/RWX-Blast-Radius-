# 14 — Development-time architecture
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

This diagram is the **development** system: how agents, models, skills, harnesses, memory and orchestration build the software. The product is in 15, as a separate diagram. Nothing on this page ships.

## Diagram A — development time
```mermaid
flowchart TB
  subgraph HUMAN["Human lead: final authority"]
    H[approves merges to main, practice and final submission]
  end
  subgraph MAC["MacBook Pro M4 Pro · 24 GB · macOS arm64 dev host"]
    subgraph L1["L1 Command: A1 main Claude Code session, top model"]
      A1[A1 Orchestrator/Architect]
      TG[(ops/taskgraph.json)]
      VAL[taskgraph.py validator/scheduler]
    end
    subgraph L3["L3 Agent runtime: CC subagents, depth 1, ≤ 3 concurrent, worktree each"]
      A3[A3 maps · sonnet]
      A4[A4 algorithm · sonnet]
      A6[A6 corpus/eval · sonnet]
      A7[A7 I/O + docs · sonnet/cheapest passing]
      A5[A5 bench · scripts]
    end
    subgraph L4["L4 Registry: 8 project skills, 0 plugins, 0 MCP"]
      SK[.claude/skills + .agents/skills]
    end
    subgraph L5["L5 Harness/env"]
      HK[guard.py PreToolUse · log_event.py PostToolUse]
      SB[CC bash sandbox · net allowlist empty]
      DK[Docker Desktop · amd64 emulation · 10 GB VM]
      SQ[(sqlglot@eb11aec read-only)]
    end
    subgraph L6["L6 Memory = git main"]
      GIT[(CLAUDE.md · DECISIONS.md · contracts/ · events.jsonl · research/ · dossier)]
    end
  end
  subgraph REMOTE["Remote"]
    API["Model APIs: Anthropic for CC, OpenAI for Codex"]
    A2[A2 reviewer: codex exec read-only]
    GHA[GitHub Actions x64: CI unit/eval/boundary + CPU timing]
    GH[(GitHub repo: protected main)]
  end
  H --> A1
  A1 --> TG --> VAL --> A1
  A1 -->|card| A3 & A4 & A6 & A7 & A5
  SK -.loaded on trigger.-> L3
  L3 -->|diff on agent/task-id branch| GIT
  HK -->|events| GIT
  A2 -->|reviews/| GIT
  GIT --> GH --> GHA -->|results JSON| GIT
  L1 & L3 <--> API
```

## Local vs remote distribution
| Work | Where | Why |
| --- | --- | --- |
| repo, worktrees, CLI harness processes | local | cheap: 0.14 s and 17.4 MB per worktree (E-P6-4) |
| sqlglot test runs (labelling, corpus) | local + sandbox-style x86 runner | 1 core and ≈ 2.1 GB per full run (E-P6-4); arm64 vs amd64 labels checked on a 10 % sample (E-P4-8) |
| amd64 image correctness | local Docker (emulated) | scorer flags reproducible locally (P04) |
| amd64 CPU timing | **remote** GH Actions x64 | emulated timing is not representative (P04 D-23) |
| top-tier reasoning, reviews | remote APIs | no local LLMs (user constraint: no reliance on large local models) |
| research reading | A1 session (web) | outside worker sandboxes |

## Resource determinations (protocol §3)
| Topic | Determination | Evidence class |
| --- | --- | --- |
| Concurrency limits | 3 workers; depth 1; ≤ 2 full test runs at once (1 under memory pressure) | E-P6-3 measured on the plan; E-P6-4 measured on x86 sandbox; Mac UNTESTED |
| Local memory pressure | budget ≈ 24 GB − 10 GB Docker VM (when running) − OS/IDE/CC processes (UNTESTED, measure at T0 with Activity Monitor) → leaves room for ~2 × 2.1 GB test runs | estimate from E-P6-4 + P04 |
| Docker constraints | amd64 via Rosetta/emulation: correctness only; product flags `--cpus 2 --memory 4g --network none --read-only --user nobody` | P04, 08/07 |
| Cross-platform | product targets python:3.13-slim linux/amd64; dev uses arm64 macOS; maps must be platform-independent (E-P5-Q4 checks 3.13 vs 3.14 drift) | P05 |
| API limitations | quotas/rate limits UNKNOWN → circuit breaker + requeue (10); `--max-budget-usd` on scripted runs (S-138) | OFFICIALLY DOCUMENTED |
| Model context requirements | cards ≤ 1,500 tokens + listed files; summaries ≤ 2,000 tokens; CLAUDE.md < 200 lines | S-133, S-157 |
| Cost/latency trade-offs | multi-agent ≈ 15× chat tokens (S-156); teams ≈ 7× (S-139) → parallelise only where the DAG allows (≤ 3) | OFFICIALLY DOCUMENTED (vendor-reported) |
| Storage management | base clone 77 MB, `.git` 60 MB; +17.4 MB per worktree; `.git` grew only 0.15 MB for 4 worktrees (E-P6-4); remove worktrees on task completion; prune Docker images daily | measured (sandbox) |

## Setup budget
- T0 (0.5 h) and N0 (0.75 h) are the **only** infrastructure time: about 1.25 h of the ≈ 27 h left at 12:40 UTC.
- If either overruns by more than 50 %, fall back to plain `git worktree`, a single Claude Code session, and manual task tracking in taskgraph.json. The validator still runs.
