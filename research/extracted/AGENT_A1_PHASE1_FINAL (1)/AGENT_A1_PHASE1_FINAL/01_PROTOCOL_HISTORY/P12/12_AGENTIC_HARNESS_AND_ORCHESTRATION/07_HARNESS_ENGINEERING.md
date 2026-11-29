# RWX Blast Radius — Harness Engineering

**Protocol:** P06 — Core Mode 5
**Date:** 2026-11-21

---

## 1. Harness Design Principles

The development harness must satisfy three requirements:
1. **Controlled:** Every action is observable, reversible, and attributable to an agent
2. **Efficient:** Minimal overhead between decision and execution; parallel where safe
3. **Reproducible:** Same inputs produce same outputs; builds are deterministic

---

## 2. Claude Code as Primary Harness

### 2.1 Execution Modes

| Mode | Command | Use Case | RWX Application |
|---|---|---|---|
| Interactive | `claude` | Architecture, debugging, integration | A1 coordination, complex decisions |
| Headless one-shot | `claude -p "prompt" --allowedTools "..."` | Scripted tasks, CI/CD | Automated builds, validation |
| Headless continued | `claude -p "prompt" --continue` | Multi-step workflows | Extended implementation sessions |
| Subagent | Agent tool spawn | Parallel research/implementation | A2–A7 parallel workstreams |
| Agent SDK (Python) | `from claude_code import Agent` | Programmatic control | Optional automation scripts |

### 2.2 Parallel Execution Capabilities

Claude Code supports five parallel execution approaches:

| Approach | Stability | RWX Fit | Use Case |
|---|---|---|---|
| Subagents | Stable | HIGH | Parallel research, independent implementation tasks |
| Agent view | Research preview | MEDIUM | Background session monitoring |
| Agent teams | Experimental | LOW | Complex multi-session coordination; overkill for RWX |
| Dynamic workflows | Stable | MEDIUM | JavaScript orchestration of many subagents |
| Projects (cloud threads) | Stable | LOW | Cloud-based parallel execution; not needed |

**Decision:** Subagents are the primary parallel execution mechanism. Agent teams are experimental and add coordination overhead unnecessary for a 7-agent hierarchy. Dynamic workflows may be used for large-scale parallel experiments if needed.

### 2.3 Subagent Configuration

Each subagent runs in its own context window with:
- Custom system prompt (domain-specific instructions)
- Specific tool access (restricted to task-relevant tools)
- Independent permissions
- Fresh context (no main conversation pollution)

**Subagent design for RWX:**
```
Subagent: A2-Research
  System prompt: Research lead focused on RWX algorithm evidence
  Tools: Read, Grep, Search, WebSearch, WebFetch, Write
  Model: Claude 4 Opus (for synthesis)

Subagent: A4-GraphEngineer
  System prompt: Graph engineer for Python static analysis
  Tools: Read, Glob, Grep, Python, Write, Edit
  Model: Claude 4 Sonnet

Subagent: A6-AlgorithmEngineer
  System prompt: Algorithm engineer for test selection and scheduling
  Tools: Read, Python, Write, Edit, Bash
  Model: Claude 4 Sonnet
```

---

## 3. Harness Lifecycle

### 3.1 Session Initialization
1. Load CLAUDE.md rules
2. Load active skill descriptions
3. Load auto memory (first 200 lines of MEMORY.md)
4. Fire session start hook (status report)
5. A1 reviews task queue and active workstreams

### 3.2 Task Execution Loop
1. A1 identifies next task from queue
2. A1 selects appropriate agent and model tier
3. A1 provides task specification with inputs, outputs, acceptance criteria
4. Agent executes task using available tools
5. Agent produces output artifacts
6. Agent validates output against acceptance criteria
7. Agent reports completion to A1
8. A1 assigns review (automated or A7)
9. If accepted: A1 marks complete, triggers dependent tasks
10. If rejected: A1 returns to agent with feedback

### 3.3 Session Termination
1. Agent documents completion status
2. Auto memory updates (if enabled)
3. A1 commits changes to git with descriptive message
4. Task queue updated
5. Next session can resume from known state

---

## 4. Failure Handling in Harness

| Failure Type | Detection | Response | Recovery |
|---|---|---|---|
| Tool execution error | Tool returns error | Retry with modified parameters | Escalate to A1 if persistent |
| Subagent failure | Subagent returns error or incomplete result | Retry subagent with clearer instructions | Reassign to different model tier |
| Context overflow | Model reports context limit | Compact conversation with `/compact` | Split task into smaller subtasks |
| Network error | Web search/fetch fails | Retry with backoff | Use cached results or alternative source |
| Build failure | Docker build exits non-zero | Inspect logs, fix issue, retry | Escalate to A3 + A1 |
| Validation failure | Output fails acceptance criteria | Fix and re-validate | Root cause analysis if persistent |
| Agent deadlock | Two agents waiting on each other | A1 detects via status monitoring | Reassign or break dependency |

---

## 5. Resource Management

### 5.1 Local Machine (MacBook M4 Pro)
- 24 GB unified memory
- 512 GB storage
- Apple Silicon (ARM64)

**Constraints:**
- Docker builds require cross-platform compilation (ARM64 → AMD64)
- Local test execution should not exhaust memory
- Multiple parallel Docker builds may strain resources

### 5.2 Resource Allocation Strategy
- One Docker build at a time (prevents resource contention)
- Local Python execution for prototyping (fast iteration)
- Docker execution for final validation (matches competition environment)
- Subagents for parallel research (no local resource impact — cloud execution)

### 5.3 Token and Context Budget
- Use Caveman skill for token conservation (65% fewer tokens)
- Use subagents for exploration tasks (keeps main context clean)
- Compact main session before major architectural discussions
- Reference research files rather than pasting contents

---

## 6. Reproducibility Requirements

### 6.1 Build Reproducibility
- All builds must succeed from clean state
- `docker build --no-cache` must complete within 10 minutes
- Build outputs (maps, selector) must be deterministic
- Pin all dependencies (though submission uses stdlib only)

### 6.2 Execution Reproducibility
- Selector must produce identical output for identical inputs
- No randomness, no time-dependent behavior, no external state
- Validate determinism by running selector twice on same input

### 6.3 Session Reproducibility
- Task assignments and decisions are recorded in git-backed files
- Agent outputs are saved to designated files
- No critical state exists only in conversation memory
- Any session can resume from git state + task queue

---

## 7. Harness Performance Optimization

### 7.1 Tool Execution Optimization
- Read-only tools execute concurrently (parallel file reads, searches)
- Write tools execute sequentially (prevents conflicts)
- Batch tool calls where possible (e.g., read multiple files in one request)

### 7.2 Context Optimization
- Keep CLAUDE.md concise (only essential rules)
- Use skills with `disable-model-invocation: true` where appropriate
- Compact conversation before major decisions
- Use subagents for file exploration (returns summary, not full contents)

### 7.3 Model Selection Optimization
- Use Haiku for mechanical tasks (fastest, lowest cost)
- Use Sonnet for implementation and analysis (good balance)
- Use Opus for architecture and critical decisions (highest quality)
- Use scripts for fully deterministic tasks (fastest, free)

---

## 8. Harness Reference Architectures

### From Hermes Agent (Reference Only)
- **Prompt tiers:** stable → context → volatile (inspired our CLAUDE.md + skills + auto memory separation)
- **Context compression:** Summarize middle turns when threshold exceeded (inspired our compaction strategy)
- **Tool registry:** Self-registering tools with schema collection (inspired our tool registry design)

### From DeepSeek Harness (Reference Only)
- **Tool execution pipeline:** pre-execute → execute → post-execute (inspired our hook design)
- **Effect-based registration:** Disposing plugin unregisters tool (inspired our clean activation/deactivation)
- **Immutable execution identity:** exec.token protection (inspired our agent accountability model)

### From Grok Build (Reference Only)
- **Worktree integration:** Deep git worktree support (inspired our branch isolation strategy)
- **ACP protocol:** JSON-RPC over stdio for external integration (inspired our programmatic access design)
- **Headless output formats:** plain, json, streaming-json (inspired our output standardization)
