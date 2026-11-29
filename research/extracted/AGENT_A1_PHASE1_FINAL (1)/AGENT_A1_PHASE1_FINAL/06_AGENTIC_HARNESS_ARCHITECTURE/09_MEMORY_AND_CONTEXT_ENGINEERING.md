# RWX Blast Radius — Memory and Context Engineering

**Protocol:** P06 — Foundation 8
**Date:** 2026-11-21

---

## 1. Memory Architecture: Four Tiers

The memory system uses four tiers with distinct purposes, authorities, and update mechanisms. This ensures no critical information is lost and every agent works from a known state.

---

## 2. Tier 1: Authoritative Git-Backed Markdown

**Purpose:** Human-readable, version-controlled, auditable source of truth for all project decisions, risks, and history.
**Authority:** A1 (Chief Orchestrator) and designated agents
**Update Mechanism:** Explicit write by agents + git commit

### Files and Responsibilities

| File | Owner | Content | Update Trigger |
|---|---|---|---|
| DECISIONS.md | A1 | All architectural and algorithmic decisions | New decision or decision revision |
| RISKS.md | A1 + A7 | Risk register with mitigations and status | New risk, status change, mitigation update |
| EXECUTION_HISTORY.md | A1 | Protocol completion logs and status | Protocol completion or major milestone |
| MANIFEST.json | A1 | File inventory with checksums | New files added or files modified |
| SOURCE_REGISTER.csv | A2 | Source citations and verification status | New sources identified |
| README.md | A1 | Project overview and index | Major structural changes |

### Properties
- Git version controlled: every change is tracked with author, timestamp, and message
- Human and machine readable: Markdown for prose, JSON/CSV for structured data
- Survives session restarts: files are on disk, not in conversation memory
- Authoritative: in case of conflict, Tier 1 overrides all other tiers
- Append-mostly: historical entries are rarely modified; new entries are appended

### Update Rules
1. Only A1 modifies DECISIONS.md (or agent with A1 approval)
2. A1 and A7 modify RISKS.md
3. Any agent can append to EXECUTION_HISTORY.md for their own work
4. MANIFEST.json is updated by automation or A1
5. All Tier 1 changes are committed to git with descriptive messages
6. No agent modifies another agent's entries without A1 approval

---

## 3. Tier 2: Claude Auto Memory

**Purpose:** Automatic accumulation of learnings, preferences, and project context across sessions.
**Authority:** Claude (managed automatically)
**Update Mechanism:** Claude decides what to save based on session content

### File: MEMORY.md
**Location:** Project root (managed by Claude)
**Scope:** Per repository, shared across worktrees
**Loading:** First 200 lines or 25KB loaded at session start

### Memory Types

| Type | Content | Example |
|---|---|---|
| user | Role, expertise, working preferences | "Chief Orchestrator for RWX Blast Radius competition" |
| feedback | Corrections and confirmed approaches | "Confirmed: coverage map is primary selection layer" |
| project | Ongoing work, deadlines, decisions not in code | "Phase 2 starts after P06; target score < 135s" |
| reference | External information sources | "Leaderboard at https://..." |

### Properties
- Automatic: Claude decides what is worth remembering
- Concise: Claude keeps MEMORY.md concise by moving detailed notes to separate topic files
- Supplementary: does not replace Tier 1; provides conversational context
- Cross-session: persists across Claude Code sessions for the repository

### Limitations
- Not authoritative: Tier 1 files override auto memory
- Limited size: only first 200 lines / 25KB loaded
- Managed by Claude: agents cannot directly control what is saved
- May miss important context: not all sessions trigger memory updates

### Best Practices
- Do not rely on auto memory for critical decisions (use Tier 1)
- Use auto memory for conversational continuity and preference learning
- Periodically review MEMORY.md for accuracy and relevance
- Move detailed notes to Tier 1 or Tier 4 as appropriate

---

## 4. Tier 3: Structured JSON State

**Purpose:** Machine-readable state for programmatic access, automation, and dashboards.
**Authority:** Automation scripts and A1
**Update Mechanism:** Programmatic writes by scripts or agents

### Files

| File | Content | Updated By |
|---|---|---|
| MANIFEST.json | File inventory with checksums | Automation / A1 |
| task_queue.json (optional) | Machine-readable task statuses | Automation / A1 |
| experiment_results.json (optional) | Experiment metrics and outcomes | A5 / automation |
| build_state.json (optional) | Build status and artifacts | A3 / automation |

### Properties
- Machine parseable: JSON format for easy programmatic access
- Updated programmatically: scripts can read and write without human intervention
- Used for dashboards and automation: metrics tracking, status monitoring
- Derived from Tier 1: should be reproducible from Tier 1 files

---

## 5. Tier 4: Research Dossier

**Purpose:** Persistent research intelligence and reference material.
**Authority:** A2 (Research Lead)
**Update Mechanism:** Explicit write by A2 when new research is conducted

### Directory: 11_RWX_RESEARCH_AND_ALGORITHM_INTELLIGENCE/
**Content:** 18 files from P05 covering research bibliography, algorithm analysis, evidence matrices, hypotheses, and experiment queues

### Properties
- Reference material: read by all agents for algorithm and design decisions
- Append-only: new research is added; old research is preserved
- Not modified during implementation: research files are stable references
- Citable: every claim has traceable references

---

## 6. Context Engineering

### 6.1 Context Budget Allocation

| Tier | Context Cost | When Loaded | Management |
|---|---|---|---|
| CLAUDE.md | Every request | Session start | Keep concise; only essential rules |
| Skill descriptions | Every request | Session start | 8 active skills only |
| Auto memory (Tier 2) | Every request | Session start | First 200 lines / 25KB |
| Tier 1 files | On demand | Read explicitly | Reference, don't paste contents |
| Tier 4 (research) | On demand | Read explicitly | Reference specific files |

### 6.2 Context Conservation Strategies

**Strategy 1: Subagents for Exploration**
When a task requires reading many files, spawn a subagent to explore and return a summary. The subagent's context is isolated; only the summary returns to the main session.

**Strategy 2: Compact Before Major Decisions**
Use `/compact` to free context before architectural discussions or complex reasoning tasks. This preserves key information while removing intermediate tool outputs.

**Strategy 3: Reference, Don't Paste**
Link to research files and Tier 1 files rather than pasting their contents into the conversation. For example: "Per 04_NAMERTS_DEEP_ANALYSIS.md, the bipartite graph uses definition and usage edges."

**Strategy 4: Skill Descriptions Only**
Load skill descriptions at session start; full content loads only when the skill is used. Set `disable-model-invocation: true` for skills that should not add to context.

**Strategy 5: Hooks for Zero-Cost Automation**
Use PreToolUse hooks for validation and safety checks that don't need to consume model context.

### 6.3 Context Pressure Indicators

| Indicator | Action |
|---|---|
| Model reports context limit approaching | Compact conversation immediately |
| Tool outputs are large | Use subagent for exploration; return summary only |
| Multiple files need analysis | Batch read or use subagent |
| Research synthesis needed | Reference dossier files; don't paste contents |
| Long conversation history | Compact with focus instructions |

---

## 7. Cross-Session Continuity

### 7.1 Session Startup Protocol
1. Read task queue to understand active workstreams
2. Read DECISIONS.md for current architecture
3. Read RISKS.md for active concerns
4. Check git log for recent changes
5. Review MEMORY.md for conversational context
6. Confirm current protocol phase and next priorities

### 7.2 Session Shutdown Protocol
1. Commit all changes to git with descriptive messages
2. Update task queue with current status
3. Ensure all outputs are saved to designated files
4. Document any blockers or issues for next session
5. Allow auto memory to update if enabled

### 7.3 Session Recovery
If a session is interrupted:
1. Check git status for uncommitted changes
2. Read task queue for active tasks
3. Read EXECUTION_HISTORY.md for recent work
4. Resume from last known good state
5. Verify no work was lost

---

## 8. Memory Consistency Rules

1. **Tier 1 is authoritative.** If auto memory contradicts DECISIONS.md, DECISIONS.md wins.
2. **Git is the source of truth.** If files differ from conversation memory, files are correct.
3. **Append, don't overwrite.** Historical entries in Tier 1 are preserved; new entries are appended.
4. **Document changes.** When a decision is revised, document the revision in DECISIONS.md with rationale.
5. **No silent updates.** Agents must report when they modify shared state.
6. **Review periodically.** A1 reviews Tier 1 files for consistency and accuracy every 4 hours.
