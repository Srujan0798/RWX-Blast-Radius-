# RWX Blast Radius — Tool and Plugin Registry

**Protocol:** P06 — Core Mode 4
**Date:** 2026-11-21

---

## 1. Registry Philosophy

Tools and plugins are registered by capability and activated by task requirement. No tool is loaded unless the current task explicitly needs it. This minimizes context cost, reduces security exposure, and prevents tool conflicts.

---

## 2. Claude Code Built-In Tools

Claude Code provides ~20 built-in tools across five categories. These are always available and require no activation.

### Category 1: File Operations
| Tool | Purpose | RWX Usage | Safety |
|---|---|---|---|
| Read | Read file contents | All agents | Read-only |
| Edit | Edit existing files | A3, A4, A6 | Write — sequential execution |
| Write | Create new files | All agents | Write — sequential execution |
| Glob | Find files by pattern | A3, A4, A7 | Read-only |
| Grep | Search file contents with regex | A2, A4, A6, A7 | Read-only |

### Category 2: Search and Exploration
| Tool | Purpose | RWX Usage | Safety |
|---|---|---|---|
| Find | Find files by name | A3, A4 | Read-only |
| Search | Full-text search across codebase | A2, A4, A6 | Read-only |
| View | View directory structure | All agents | Read-only |
| LSP | Code intelligence (definitions, references) | A4, A6 | Read-only |

### Category 3: Execution
| Tool | Purpose | RWX Usage | Safety |
|---|---|---|---|
| Bash | Execute shell commands | A3, A5, A7 | Destructive potential — requires approval |
| Python | Execute Python code | A4, A5, A6 | Can modify filesystem — requires approval |

### Category 4: External Integration
| Tool | Purpose | RWX Usage | Safety |
|---|---|---|---|
| WebSearch | Search the web | A2 (research) | Read-only |
| WebFetch | Fetch page content | A2 (research) | Read-only |
| MCP | Invoke MCP server tools | Optional | Depends on MCP server |

### Category 5: Agent Coordination
| Tool | Purpose | RWX Usage | Safety |
|---|---|---|---|
| Agent | Spawn subagent | A1 (delegation) | Isolated context |
| Memory | Read/write project memory | A1 | Controlled by rules |

### Tool Execution Rules
- Read-only tools (Read, Glob, Grep, Find, Search, View, WebSearch, WebFetch) execute concurrently
- Write tools (Edit, Write, Bash, Python) execute sequentially to avoid conflicts
- Bash and Python tools require approval unless `--always-approve` is set
- In headless mode (`claude -p`), use `--allowedTools` to restrict tool access

---

## 3. MCP Server Registry

MCP (Model Context Protocol) servers provide external tool access. They are activated on demand and load tool names at session start (full schemas fetched on demand).

| MCP Server | Purpose | RWX Relevance | Activation Condition | Context Cost |
|---|---|---|---|---|
| Filesystem | Advanced file operations | LOW — Built-in tools sufficient | If complex file operations needed | Low |
| GitHub | Repository operations | LOW — Direct git sufficient | If issue/PR automation needed | Low |
| Web | Web scraping | LOW — WebSearch/WebFetch sufficient | If structured web data needed | Low |
| SQLite | Database operations | MEDIUM — For experiment result storage | If structured query of results needed | Low |
| Puppeteer | Browser automation | NONE — No browser in RWX | N/A | N/A |

**Decision:** MCP servers are not required for RWX. Built-in tools are sufficient for all tasks. MCP may be activated if experiment result management becomes complex.

---

## 4. Custom Tool Registry

Custom tools are implemented as scripts or hooks for specific RWX tasks.

### Tool: validate_output.py
**Purpose:** Validate selector output against all 8 competition rules
**Owner:** A7
**Input:** results.json file path
**Output:** Pass/fail with specific rule violations
**Activation:** After every selector run and before every submission
**Implementation:** Python script using only standard library

### Tool: score_commit.py
**Purpose:** Calculate simulated score for a single commit given selected tests and worker assignment
**Owner:** A5
**Input:** selected test numbers, test durations, worker assignment
**Output:** Simulated cost in milliseconds
**Activation:** During benchmarking and optimization experiments
**Implementation:** Python script

### Tool: build_maps.py
**Purpose:** Build all dependency maps from sqlglot source
**Owner:** A4
**Input:** sqlglot repository path, output directory
**Output:** import_graph.json, coverage_map.json, name_rts_graph.json, call_graph.json, fixture_map.json
**Activation:** During Docker build and local development
**Implementation:** Python script using ast, coverage, pathlib

### Tool: run_experiment.py
**Purpose:** Run a Phase 2 experiment and record results
**Owner:** A5
**Input:** Experiment ID, selector configuration, sample commits
**Output:** Experiment results JSON with metrics
**Activation:** During Phase 2 experiment execution
**Implementation:** Python script

### Tool: check_compliance.py
**Purpose:** Check submission for rule compliance (no network deps, stdlib only, etc.)
**Owner:** A7
**Input:** Repository path
**Output:** Compliance report with violations
**Activation:** Before every submission
**Implementation:** Python script

---

## 5. Hook Registry

Hooks fire at specific session points with zero context cost. They run externally and return results to Claude Code.

### Hook: PreToolUse — Bash Approval Gate
**Purpose:** Require explicit approval for destructive Bash commands (rm, git reset, docker system prune, etc.)
**Trigger:** Before any Bash tool use
**Matcher:** Bash command contains destructive patterns
**Action:** Block and ask for approval
**Owner:** A1 / A7
**Implementation:** stdio hook script

### Hook: PreToolUse — Write Protection
**Purpose:** Prevent overwriting critical files (DECISIONS.md, RISKS.md, MANIFEST.json) without A1 approval
**Trigger:** Before Edit or Write to protected files
**Matcher:** File path matches protected patterns
**Action:** Block and notify A1
**Owner:** A1
**Implementation:** stdio hook script

### Hook: PostToolUse — Validation Runner
**Purpose:** Automatically run output validation after selector.py is modified
**Trigger:** After Edit or Write to selector.py or related files
**Matcher:** File path contains selector
**Action:** Run validate_output.py on latest test output
**Owner:** A7
**Implementation:** stdio hook script

### Hook: Session Start — Status Report
**Purpose:** Load current project status at session start
**Trigger:** Session start
**Matcher:** Always
**Action:** Read task queue and report active/blocked tasks
**Owner:** A1
**Implementation:** stdio hook script

---

## 6. Plugin Registry

Plugins extend Claude Code functionality. For RWX, plugins are used sparingly.

| Plugin | Purpose | RWX Relevance | Status |
|---|---|---|---|
| Caveman | Token conservation (65% fewer tokens) | MEDIUM — Useful for long sessions | ACTIVATED |
| Claude-Mem | Session memory persistence | LOW — Auto memory replaces this | NOT NEEDED |
| Headroom | Context compression (20% token savings) | MEDIUM — May help with large map processing | PENDING |

---

## 7. Tool Activation by Task

| Task | Read Tools | Write Tools | Execute Tools | External Tools | Subagents |
|---|---|---|---|---|---|
| Research (A2) | Read, Grep, Search | Write | — | WebSearch, WebFetch | Optional |
| Build maps (A4) | Read, Glob, Grep | Write, Edit | Bash, Python | — | Optional |
| Develop selector (A6) | Read, Grep, Search | Write, Edit | Bash, Python | — | Optional |
| Docker build (A3) | Read, Glob | Write, Edit | Bash | — | — |
| Benchmark (A5) | Read | Write | Bash, Python | — | — |
| Validate (A7) | Read, Glob | Write | Bash, Python | — | — |
| Integration (A1) | All | All | All | — | Agent |

---

## 8. Tool Safety Matrix

| Tool | Risk Level | Approval Required | Isolation | Recovery |
|---|---|---|---|---|
| Read | None | No | N/A | N/A |
| Edit | Medium | Yes (write tools sequential) | File-level | Git revert |
| Write | Medium | Yes (write tools sequential) | File-level | Git revert |
| Bash | High | Yes (destructive commands) | Shell-level | Depends on command |
| Python | High | Yes (can modify filesystem) | Process-level | Depends on code |
| WebSearch | Low | No | N/A | N/A |
| Agent | Low | No | Context isolation | N/A |
| MCP | Depends on server | Depends on server | Server-dependent | Depends on server |

---

## 9. Context Cost by Feature

| Feature | Context Cost | When Loaded | RWX Strategy |
|---|---|---|---|
| CLAUDE.md | Every request | Session start | Keep concise; only project-critical rules |
| Skills | Low (descriptions only until used) | Session start + on use | Load 8 active skills only |
| MCP servers | Low (names only; schemas on demand) | Session start | Do not load unless needed |
| Subagents | Isolated from main session | When spawned | Use for parallel research/implementation |
| Hooks | Zero | On trigger | Use for safety gates and automation |
| Auto memory | First 200 lines / 25KB | Session start | Keep MEMORY.md concise |
