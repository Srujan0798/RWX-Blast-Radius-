# 07 — HARNESS ENGINEERING

P06 FILE 07 | AGENT A1 | 2026-11-21 | Protocol Section 2 Mode 5 ("major research area") executed per its
five investigation axes A-E, for our chosen stack, with the harness architecture specified. The
ecosystem comparison itself is file 01; this file specifies the harness WE operate. Sources: S040-S046.

## 1. Axis A — Execution environment (what our agents run inside)

| Property | Primary harness (Claude Code) | Verified mechanic |
| --- | --- | --- |
| Shell execution | Bash tool + hooks + sandbox | sandboxed bash: Seatbelt (macOS) / bubblewrap (Linux); writes confined to cwd+temp+added dirs; network only via local proxy with domain allowlist; credential env/files masked |
| Tool calling | full tool layer incl. Bash/Edit/Write/Read/Web* + MCP tools | permission rules `Tool(specifier)`; deny-wins in every mode |
| Filesystem access | worktree-per-lane; single-writer ownership | claude --worktree <name> -> .claude/worktrees/<name>/ on branch worktree-<name>; .worktreeinclude for ignored-but-needed files |
| Isolated workspaces | worktrees + subagent isolation | subagent isolation: worktree frontmatter (temp worktree, auto-cleanup); fresh context per subagent |
| Permissions | 5-level settings precedence (managed > CLI > project local > project > user) | project gates committed in .claude/settings.json so every invocation inherits them |
| Resource restrictions | MacBook budget (P04 file 09): Docker VM 8 GB cap; one heavy container at a time; <= 4-5 concurrent CLI agents (UNMEASURED, T0 measurement task); Resource Saver ON | replay lanes serialized through `just` recipes to avoid VM contention |

## 2. Axis B — Agent lifecycle

| Stage | Mechanic (verified) | Our binding |
| --- | --- | --- |
| Initialization | session starts with CLAUDE.md hierarchy + auto-memory index (200 lines/25KB) + skill metadata | project CLAUDE.md carries standing rules pointer ONLY (no giant CLAUDE.md; P04 rule) |
| Planning | plan mode + AG-2 task graph | plan file survives compaction (re-injected) - planning conclusions land in TASK_GRAPH.md |
| Task assignment | delegation contract (file 04 Section 2) via subagent dispatch or lane session | contract fields mandatory; no free-form delegation |
| Tool execution | PreToolUse hooks gate deterministic rules | PreToolUse deny hooks = the only verified pre-execution block; used for protected paths + state-machine guards |
| Completion | Stop/SubagentStop hooks + acceptance check | task closes ONLY when its acceptance predicate passes (file 04 Section 6) |
| Failure handling | exit codes; stream-json result; ledger row on failure | every failed gate appends an event + ledger row; no silent retries (file 10 Section 5) |
| Recovery | JSONL event log replay; worktree cleanup inspecting uncommitted work | resume from last completed event, never restart the sprint state |

## 3. Axis C — Agent capabilities (harness features we rely on)

- Skills: 6-plugin activation set (file 05); load-on-use via description match; per-agent scoping via
  agent frontmatter (tools minus Skill tool = skill-less auditor); disable-model-invocation for
  side-effectful commands.
- Hooks: the control-plane enforcement layer (file 10 Section 4): pre-submission gate on Stop,
  protected-path denies on PreToolUse, ledger-append reminders on TaskCompleted. Hook security rule:
  hooks run with FULL user permissions and -p sessions run repo-committed hooks without a trust dialog
  (verified) - our hooks are reviewed artifacts, not ad-hoc.
- Subagents: AG lanes as .claude/agents/*.md; model tier, permissionMode, memory, worktree isolation in
  frontmatter; background/concurrent caps documented (20 concurrent / depth 3).
- Memory: CLAUDE.md hierarchy + auto memory + dossier (file 09).
- Context management: /compact with focus; /clear between unrelated tasks; autoCompactWindow; durable
  conclusions to files BEFORE compaction (compaction re-injects files, summarizes conversation).
- Tool routing + model switching: file 03 (aliases, per-agent/skill model fields, gateway env).

## 4. Axis D — Observability (what we record per invocation)

| Signal | Source | Store |
| --- | --- | --- |
| Tool-call records + agent stream | headless -p --output-format stream-json (system/init, assistant/user with parent_tool_use_id, result incl. total_cost_usd) | eval-loop captures under scripts/runs/<run_id>/ |
| Session transcripts | ~/.claude/projects/<project>/<session>.jsonl (plaintext, 30-day retention default) | local; cleanupPeriodDays tuned; scrub before handoff (sprint-IP surface) |
| Token/cost | OTel claude_code.token.usage / cost.usage / session.count + /usage | OTLP -> local collector file (P2); in-product /usage meanwhile |
| Task history | JSONL event log (file 10) + EXECUTION_HISTORY | dossier |
| Errors | OTel events api_error (after retries exhausted), safety_event; hook stderr | event log |
| Benchmark | BENCHMARK_LEDGER rows (config id, git sha, simulated s, CPU s, misses, validity, per-kind breakdown) | dossier (P04 file 06 unchanged) |

## 5. Axis E — Continuous improvement loop (measured, not blind)

1. After every replay batch: AG-7 appends ledger rows; differences vs previous config computed by
   script (never memory).
2. Mutant results -> playbook update: the selection-rule playbook skill (skill-creator authored) gets
   a version bump ONLY when the ledger/mutant evidence shows a repeated failure class (Hermes
   self-improving-skill-loop idea, adopted at file 01's verified level: the loop is real repo
   functionality there; OURS is human-gated).
3. Playbook bumps recorded in DECISIONS; regression check = mutant suite still miss=0.
4. Failure classification (file 13 Section 5) feeds the playbook: MAST categories (system design /
   inter-agent misalignment / task verification) + our local classes (validity / recall / CPU / parse /
   parity).
5. Reliable-workflow reuse: a workflow that passes its gate twice unchanged is promoted into a
   justfile recipe (deterministic), not left as tribal knowledge.

## 6. Harness architecture specification (the deliverable)

```
           +-------------------------------------------------------------+
           | ORCHESTRATOR (central authority: contracts, merges, council) |
           +-----+-------------------------------+-----------------------+
                 | delegation contracts          | adjudication
     +-----------v----------+   +----------------v-----------------+
     | INNER RING           |   | OUTER RING                       |
     | Claude Code sessions |   | just taskfile (deterministic DAG)|
     |  - AG lanes (agents/)|   |  bootstrap/replay/mutants/gate   |
     |  - hooks (controls)  |   |  package/submit (guarded)        |
     |  - skills (6)        |   +----------------+-----------------+
     |  - subagents         |                    |
     |  - sandbox/worktrees |        CI (GitHub Actions, amd64 oracle,
     +-----------+----------+         required checks, concurrency 1)
                 |                                  |
        JSONL event log + ledgers + manifest (dossier = source of truth)
```

Operation pattern: `just` recipes own all STATE-CHANGING pipeline steps; Claude Code owns REASONING and
code authoring inside lanes; hooks own in-session rule enforcement; CI owns machine truth. No agent
runs `docker run` directly (lanes call `just replay`), keeping VM contention serialized.

## 7. Resource allocator (MacBook M4 Pro, 24 GB)

| Consumer | Allocation | Note |
| --- | --- | --- |
| Docker VM | 8 GB cap (explicit; default 50% wasteful) | scorer container needs 4 GB + build headroom |
| Claude Code lanes | <= 4-5 concurrent (~1 GB each rule-of-thumb; UNVERIFIED - measure at T0) | council bursts short-lived |
| Browser/IDE | ~3-4 GB | - |
| macOS | remainder | Resource Saver ON |
| Disk | Docker ~64 GB cap; weekly prune | 512 GB ample |

Allocation rules: (1) one heavy container at a time - replay lanes queue through just; (2) council
sessions run OUTSIDE heavy-container windows; (3) if lane memory contention appears (page-outs),
concurrency drops to 3 (AG-3 || AG-7 first, AG-5 second); (4) CI absorbs parallelism overflow (free
native x64; verified S031).

## 8. Local trust policy (unchanged from P04, re-stated)

Local numbers RANK candidate configurations; only CI-amd64 + official practice feedback decide
absolute expectations (R-004). The 30-minute smoke checklist gates local trust before the first replay
is believed (P04 file 09 Section 5, T0).
