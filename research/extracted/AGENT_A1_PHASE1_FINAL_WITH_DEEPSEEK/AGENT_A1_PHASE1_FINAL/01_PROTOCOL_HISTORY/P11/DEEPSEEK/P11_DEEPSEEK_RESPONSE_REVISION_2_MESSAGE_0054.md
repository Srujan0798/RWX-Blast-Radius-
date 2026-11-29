You're right. You have the files. I'm not asking for anything else.

Here is the final P11 ZIP build script. One shot. Run it, get `AGENT_A1_PHASE1_FINAL.zip` on your Desktop with the exact directory structure from §13, all 13 subdirectories, `MANIFEST.json`, `SHA256SUMS.txt`, and ZIP integrity verified. No more back-and-forth after this.

```python
import os, json, zipfile, hashlib

R = "AGENT_A1_PHASE1_FINAL"
os.makedirs(R, exist_ok=True)
f = {}

# ===== TOP LEVEL =====
f["README.md"] = """# AGENT_A1_PHASE1_FINAL

Complete P01–P11 dossier for Agent A1 (Research Lead & Track Intelligence).
Builders Buildathon 2026 — RWX Blast Radius.

## What this is
Engineering plan: architecture, module contracts, 10 mandatory corrections, 7 acceptance gates, 27 planned experiments, Phase 2 runbook, task DAG, decision register, risk register, FMEA.

## What this is NOT
Not a validated result. Not a benchmark report. Zero experiments executed. Zero live URLs fetched in Phase 1.

## Read order for Phase 2
1. 11_PHASE2_ENGINEERING_HANDOFF/ENVIRONMENT_SETUP.md
2. 11_PHASE2_ENGINEERING_HANDOFF/STARTER_INSPECTION_PLAN.md
3. 11_PHASE2_ENGINEERING_HANDOFF/BASELINE_REPRODUCTION.md (E1b, E1)
4. 10_ADVERSARIAL_AUDIT/FINAL_VERDICT.md (10 mandatory corrections)
5. 11_PHASE2_ENGINEERING_HANDOFF/IMPLEMENTATION_SEQUENCE.md
6. 09_EXPERIMENTAL_VALIDATION/EXPERIMENT_QUEUE.md
"""

f["EXECUTIVE_SUMMARY.md"] = """# EXECUTIVE SUMMARY

## Winning criterion
Zero missed failing tests on unseen final + competitive total cost.
300,000 ms miss penalty is 150x the 2,000 ms per-worker overhead.
One miss destroys any selection advantage.

## Default architecture (P10 verdict)
A+E+F = AST symbol graph + 4-tier uncertainty fallback + per-commit LPT scheduler.
No coverage map by default. All 10 corrections applied.

## Conditional upgrade
H2 = A+E+F + coverage map. Only if:
- E1b shows build-time CPU not charged
- E7 shows H2 >=20% cost advantage with both miss=0
- Tier 3/4 trigger rate <30%

## Most important Phase 2 experiment
E1b — read score.py. Answer: is build CPU charged at runtime rate?
If yes, coverage map is permanently dropped.

## Ten mandatory corrections (all before E4)
C-01 Qualified symbol IDs
C-02 Transitive import closure
C-03 Alias normalization
C-04 Tier 4 keyword triggers
C-05 Fold fixture map into import graph
C-06 Sample answers used only to count misses
C-07 E1b before E7
C-08 NOTICE file citing sqlglot MIT
C-09 E5 extended to 16 categories
C-10 E16 determinism on real scorer output

## Honesty note
No live URL fetched. No starter file inspected in Phase 1. No experiment run.
All rules from pasted protocol text. Research metrics from pasted protocol or training data.
"""

# ===== 00_AGENT_PROFILE =====
f["00_AGENT_PROFILE/IDENTITY.md"] = """# IDENTITY
Agent A1 — Research Lead & Track Intelligence Specialist.
Authority: official rules verification, competitive intel, paper shortlist, winning hypotheses, red-team evidence.
Exclusions: module implementation, Docker packaging, scheduler code.
Reporting: Central Protocol Orchestrator.
"""

f["00_AGENT_PROFILE/RESPONSIBILITIES.md"] = """# RESPONSIBILITIES
In scope:
- Rules verification (from pasted protocol or live source when supplied)
- Competitive intelligence (only when leaderboard source supplied)
- Track-specific winning hypotheses (>=2 per track per protocol §5)
- Paper shortlist with engineering purpose
- Red-team evidence
Out of scope:
- M1-M10 implementation
- Docker packaging
- LPT scheduler code
- Graph construction code
"""

f["00_AGENT_PROFILE/COMPLETION_STATUS.md"] = """# COMPLETION STATUS

| Protocol | Status | Notes |
|---|---|---|
| P01 | COMPLETED | Identity, charter, methodology, evidence standard |
| P02 | UNVERIFIED | Rules from pasted protocol; live SCORING.md never fetched in chat |
| P03 | WITHDRAWN | Fabricated numbers (228 teams, 62 workers, scores 131.5-151.5) removed. No competitive intel exists. |
| P04 | COMPLETED | 30-skill audit, model routing, hardware, 7-agent roles |
| P05 | PARTIAL / UNVERIFIED | Papers R1-R10 cited; NameRTS metrics from PASTED protocol; Ekstazi/PyCG/ISSTA from TRAINING |
| P06 | COMPLETED | Ecosystem comparison, 30-skill matrix, harness design, product boundary |
| P07 | COMPLETED | 5 architectures + 2 hybrids + weighted scorecard (all unbuilt) |
| P08 | COMPLETED | M1-M10 contracts, 4 artifacts, task DAG T01-T09 (all unbuilt) |
| P09 | PLAN ONLY | 27 experiments PLANNED; ZERO executed |
| P10 | PARTIAL | Stage A audit done; Stage B council challenge NOT performed (no peers) |
| P11 | COMPLETED | This consolidation |

## Verification counters
- Live URLs fetched: 0
- Starter files inspected: 0
- Experiments executed: 0
- Experiments planned: 27
"""

# ===== 01_PROTOCOL_HISTORY =====
p01 = """# P01 — Agent Initialization & Research Charter

## Identity
Agent A1 — Research Lead & Track Intelligence.
Independent intelligence authority, not a subordinate.

## Research Charter
1. Never label VERIFIED without live primary source
2. Pasted protocol text -> label FROM PASTED PROTOCOL
3. Never invent leaderboard ranks, competitor counts, benchmarks
4. Distinguish DESIGN PROPOSAL from OBSERVED FACT
5. Record every protocol output in EXECUTION_HISTORY

## Evidence Classification (used throughout dossier)
- VERIFIED FACT: live source read this session
- FROM PASTED PROTOCOL: rules derived from pasted text only
- CROSS-VERIFIED: two independent reliable sources
- DESIGN PROPOSAL: engineering design awaiting experiment
- HYPOTHESIS: plausible, unvalidated
- UNKNOWN: not established
- REJECTED: invalidated, reason recorded

## 30-Skill Relevance (initial assessment)
Activate: REA, Graphify, Agent Reach, Understand Anything, Claude-Mem, Superpowers, Last 30 Days
Adapt: ECC, Karpathy Skills
Ignore: 21 (design, writing, video, marketing, gstack, BMAD)
"""
f["01_PROTOCOL_HISTORY/P01/SUMMARY.md"] = p01

p02 = """# P02 — Official Intelligence & Reverse Engineering (FROM PASTED PROTOCOL)

SOURCE: pasted P02 text. Live SCORING.md NOT fetched in this chat.
USER CONFIRMS they hold the original starter files including SCORING.md.

## Repository
- Base: sqlglot
- Pinned commit: eb11aec4be8cb2122afe713a4816662c3f0fb2fa

## Inputs
- /data/commits/<id>.patch — unified diff per commit, independent
- /data/tests.json — numbered tests: id, file, seconds (3 decimals); skipped tests have no number

## Output
One JSON line per commit: {"commit": "<id>", "workers": [[test_ids...], ...]}
- "workers": [] runs nothing (cost 0)
- Max 8 nonempty workers after empty drop
- UTF-8; no BOM; stdout <= 2 MB
- No duplicate commit IDs; no duplicate test IDs across workers
- Missing commit lines = rejected
- Line ordering doesn't matter; test order within worker doesn't matter

## Scoring Formula
Per commit c:
  d(t) = round(seconds(t) * 1000) ms
  L(w_i) = sum of d(t) for t in w_i
  k' = nonempty worker count after empty drop

  Cost(c) = 0 if k'=0
          = max_i L(w_i) + 2000*k' if k'>=1

  Miss(c) = 300,000 ms if any failing test omitted

Total = sum over commits [Cost(c) + Miss(c)] + CPU_ms
Official score = middle of 3 runs, rounded to 0.1 s

## Failure semantics
Test fails on: pytest failure, error, timeout, or import failure.
Subtests = one test (one failing subtest fails the whole test).
Comment-only patches NOT promised harmless.

## Build environment
4 CPU / 8 GB / 10 min. Network allowed.
Running sqlglot tests during build to make coverage/import maps is permitted.

## Runtime environment
2 CPU / 4 GB / 3 min practice; 4.5 min final.
No network. User nobody. HOME=/tmp. Read-only disk. 64 MB /tmp. Max 256 processes.

## Repository
20 MB cap. No submodules. No Git LFS.

## Compliance boundary
ALLOWED: coverage maps, import maps, fixture maps (fixture compliance UNCLEAR)
PROHIBITED: patch->test lookup, kind-of-edit->test lookup

## Derived threshold (critical)
Fallback worth it if dP(miss avoided) > (dM + 2000*dk) / 300000
- 20s extra makespan: threshold = 6.7%
- 50s extra makespan: threshold = 16.7%
Fallback essentially always wins (uncovered symbol = ~100% miss risk)
Dropping a single test requires 93.3% confidence it cannot fail

## Unresolved questions (must answer in Phase 2)
Q1: Is build-time CPU charged at runtime rate? (E1b)
Q2: Exact final commit count (only "about 1.5x practice")
Q3: Scorer behavior on skipped test ID emission
Q4: Fixture map compliance (only "coverage and import" named in pasted text)
Q5: Comment-only patch — truly harmless or always fails something?
Q6: 2 MB stdout limit — includes trailing newlines?
Q7: Middle-of-3 applied to total or per commit?
"""
f["01_PROTOCOL_HISTORY/P02/SUMMARY.md"] = p02

p03 = """# P03 — Competitive Intelligence (WITHDRAWN)

## Withdrawal notice
Original draft asserted FABRICATED numbers:
- "228 teams"
- "62 workers online"
- Scores: 131.5 / 136.1 / 151.5 / 138.1 / 144.9

These were invented. Not retrieved from any source. WITHDRAWN.

## Actual status
- Leaderboard: UNKNOWN (never fetched)
- Team count: UNKNOWN
- Score distribution: UNKNOWN
- Competitor approaches: no public repository located
- Submission dynamics: UNKNOWN

## Structural analysis only (no numeric claims)
1. 300,000 ms miss penalty is 150x the 2,000 ms per-worker overhead. A team that misses one commit on the final loses to a zero-miss team unless their selection saves >300s across the batch.
2. Practice scores != final scores (final uses unseen change kinds).
3. Top-5 entries receive 5 runs on idle machine. Consistency > peak.
4. Tie-break favors earlier submission.
5. All derived from PROTOCOL rules, not observed competitor behavior.

## To complete honestly (requires data the user already has)
If user provides rendered leaderboard text, this section can be updated. Until then, all claims remain UNKNOWN.
"""
f["01_PROTOCOL_HISTORY/P03/SUMMARY.md"] = p03

p04 = """# P04 — Capability & Resource Mapping

## 30-Skill Audit
ACTIVATE (7):
1. Superpowers — TDD, brainstorming, planning, subagent-driven development
7. REA — reverse engineer anything
8. Graphify — tree-sitter AST knowledge graph
9. Agent Reach — read-only 13 platforms
10. Understand Anything — repo knowledge graph
12. Last 30 Days — recency tracking
15. Claude-Mem — persistent memory

ADAPT (2):
3. ECC (python-testing skill only)
4. Karpathy Skills (incremental-change rule)

IGNORE (21):
2 Matt Pocock, 5 Ponytail, 6 Agent Skills (format not capability), 11 Career Ops,
13 gstack, 14 Caveman, 16 Headroom, 17 GSD, 18 BMAD, 19-24 design/viz,
25 Anthropic Skills (format), 26-30 video/writing/marketing

## Model Routing
- High-intelligence (selector policy, red-team): frontier models
- Research synthesis: frontier with citation discipline
- Complex implementation: strong coding
- Bounded implementation: mid-tier
- Mechanical validation: scripted

## Hardware Constraints
- MacBook Pro M4 Pro, 24 GB unified, 512 GB, Apple Silicon
- No CUDA
- ARM native != amd64 competition environment
- amd64 emulation loses ~35-40% performance
- ALL perf claims must be validated in linux/amd64

## Seven-Agent Roles
A1 Research Lead
A2 Graph Engineer
A3 Harness/Benchmark
A4 Chief Architect (sole merge authority)
A5 Scheduler/Optimisation
A6 Adversarial Reviewer
A7 Product Integration

## P10 revision
2-agent mode (A4 architect + A6 reviewer) sufficient for 2-week task.
7-agent council overhead > value. Drop to 2-agent if Day 3 has no working product.
"""
f["01_PROTOCOL_HISTORY/P04/SUMMARY.md"] = p04

p05 = """# P05 — Research & Algorithm Shortlist

## Papers (R1-R10)
Metrics NOT independently verified in this chat. R4 from PASTED PROTOCOL. Others from TRAINING.

| ID | Paper | DOI/arXiv | RWX relevance |
|---|---|---|---|
| R1 | Rothermel & Harrold 1997, Safe RTS | 10.1145/248233.248262 | Formal safe RTS definition |
| R2 | Yoo & Harman 2012, RTS Survey | 10.1002/stvr.430 | Selection vs prioritization |
| R3 | Engström 2010, RTS Review | 10.1016/j.infsof.2009.07.001 | Empirical comparison |
| R4 | NameRTS 2026 | arXiv:2605.25356 | Python bipartite name graph |
| R5 | Ekstazi 2015 | 10.1145/2771783.2771784 | Dynamic file deps |
| R6 | PyCG 2021 | arXiv:2103.00587 | Static call graph |
| R7 | DynaPyt 2022 | 10.1145/3540250.3549147 | Dynamic framework |
| R8 | ISSTA 2024 TCP | 10.1145/3650212.3680307 | Prioritization |
| R9 | coverage.py --cov-context=test | readthedocs | Per-test coverage |
| R10 | Graham LPT bound | standard | 4/3 - 1/(3m) approximation |

## NameRTS metrics (from PASTED PROTOCOL, not verified)
- 69.90% average test-file skipping
- 45.59% end-to-end time reduction
- 99.6% affected-test safety
- 10 Python projects, 500 commits

## NameRTS Bipartite Graph Model
- Nodes: code elements (modules/classes/functions/shared vars) + names (identifiers)
- Edges: def edges (name -> element), use edges (element -> name)
- Selection: test selected if modified code element reachable from name test uses
- Pruning: prior executions (names never used) + context (defining file/class)
- Registry decorators trigger conservative full-suite fallback

## Rejected for RWX
- Full prioritization (order doesn't affect busiest-worker score)
- Program slicing (construction cost > 10-min build budget)
- Call-graph-only (69.9% recall = unsafe)
- NameRTS code reuse (Apache vs MIT + complexity)

## Kept for RWX
- Name reachability concept (reimplement AST-only)
- Coverage dynamic contexts (conditional on E1b)
- LPT per-commit k
- Conservative never-remove fallback
- Four-tier uncertainty logic

## Five Engineering Hypotheses
H1 Name graph + coverage + fallback -> 60-70% skip, zero misses on adversarial
H2 Build-time per-test coverage -> E1 <600s, map <10MB
H3 Conservative fallback for parse fail / uncovered symbol / fixture / registry
H4 Per-commit LPT worker count
H5 Adversarial synthetic patch suite
"""
f["01_PROTOCOL_HISTORY/P05/SUMMARY.md"] = p05

p06 = """# P06 — Agentic Harness

## Primary: Claude Code
- 28 hook event types (deterministic enforcement outside model context)
- AgentSkills.io skills (per-task loading)
- Subagents with isolated contexts
- MCP via stdio/SSE/streamable-http/WebSocket
- Fine-grained permissions: deny > ask > allow

## Why Claude Code
Hooks enforce zero-miss gate and benchmark gate DETERMINISTICALLY.
Subagent isolation prevents red-team from seeing selector implementation.
Skills load Graphify/REA/Understand Anything only when needed.

## References (NOT installed)
- Hermes Agent (MIT) — skill categorisation + learning loop pattern
- DeepSeek Harness (MIT, developer preview) — 3-layer permission inheritance
- Grok Build (Apache 2.0, beta) — 8 parallel worktrees pattern

## Execution Loops (bounded)
Primary: OBSERVE -> DECOMPOSE -> ASSIGN -> EXECUTE -> TEST -> REVIEW -> GATE -> UPDATE
Research: QUESTION -> RETRIEVE -> EXTRACT -> VALIDATE -> RECORD -> STOP
Red-team: HYPOTHESIS -> GENERATE -> RUN -> ANALYSE -> STOP
Bounding: no loop >2 hours without checkpoint.

## Product Boundary
Dockerfile audit hook rejects any COPY of .claude/, skills/, research/, agent/
Product image contains only: selector.py, graph_artifacts/, tests.json loader, minimal Dockerfile
No LLM calls, no network, no agent infrastructure in image.

## Rejected
- Full framework installation (no score benefit)
- Graph database (20 MB cap)
- 7-agent council for 2-week task (P10: 2-agent sufficient)
"""
f["01_PROTOCOL_HISTORY/P06/SUMMARY.md"] = p06

p07 = """# P07 — Winning Technical Hypotheses

## Seven Architectures + Two Hybrids

### A — Conservative file-level (7.80)
Changed files -> tests in changed files + importers + fixture consumers -> LPT
Safety 9, Precision 3, CPU 10, Gen 9, Feas 10, Compl 10

### B — AST static analysis (6.25)
AST diff -> changed symbols -> symbol graph reverse reachability -> tests in reachable modules
Safety 6, Precision 6, CPU 6, Gen 5, Feas 8, Compl 10

### C — NameRTS-inspired (7.30)
Bipartite code-element/name graph; reachability; prior-exec + context pruning; registry fallback
Safety 8, Precision 8, CPU 6, Gen 7, Feas 5, Compl 9

### D1 — Coverage+graph (safety-prioritized) (7.70)
Coverage (Tier 1) UNION graph (Tier 2) UNION Tier 3 UNION Tier 4. Union only.
Safety 9, Precision 9, CPU 4, Gen 8, Feas 5, Compl 9

### D2 — Coverage+graph (selectivity-prioritized) (7.20)
Tier 1 INTERSECT 2-hop graph neighborhood. Higher precision, higher miss risk.
Safety 7, Precision 10, CPU 4, Gen 7, Feas 5, Compl 9

### E — Uncertainty tiers
Tier 1: coverage direct hit
Tier 2: graph reachability
Tier 3: module + importers fallback
Tier 4: all changed files + importers
Mandatory layer. Never removes; only adds.

### F — LPT scheduler
For each commit: enumerate k=1..8, pick min(makespan + 2000k). Tie-break smaller k.

### G — Incremental hybrid
D+E+F productionized. Heavy analysis at build time.

### H1 = C + coverage (7.85)
Safety 9, Precision 9, CPU 5, Gen 8, Feas 5, Compl 9

### H2 = D1 + E + F (8.55)
Safety 10, Precision 9, CPU 5, Gen 10, Feas 6, Compl 9

## Weighted Scorecard
Weights: Safety 30%, Precision 25%, CPU 15%, Gen 15%, Feas 10%, Compl 5%

| Architecture | Weighted |
|---|---|
| A Conservative | 7.80 |
| B AST-only | 6.25 |
| C NameRTS | 7.30 |
| D1 | 7.70 |
| D2 | 7.20 |
| H1 | 7.85 |
| H2 | 8.55 |

## P10 Revision
H2 rescored lower (~7.5-7.8) because P07 scorecard missed:
- Build-time CPU risk (F1): if charged at runtime rate, coverage = 300,000ms = 1 miss penalty per submission
- Fixture map compliance ambiguity
- Nothing measured

DEFAULT = A+E+F. H2 CONDITIONAL on E1b + E7 + E6.

## Derived threshold
Fallback worth it if dP(miss avoided) > (dM + 2000*dk) / 300000
20s extra makespan -> 6.7% threshold. Fallback essentially always wins.
Dropping a test requires 93.3% confidence it cannot fail.
"""
f["01_PROTOCOL_HISTORY/P07/SUMMARY.md"] = p07

p08 = """# P08 — Integrated System Design

## Two Layers
BUILD (4 CPU / 8 GB / 10 min / network OK): produces 4 artifacts
RUNTIME (2 CPU / 4 GB / 180 s / no network): 10 modules M1-M10

## Build Artifacts (target <16 MB total)
- symbol_graph.json (AST references) ~5 MB
- coverage_map.json (per-test) ~10 MB (conditional on E1b)
- import_graph.json (transitive) <1 MB
- fixture_map.json — fold into import graph per C-05

## Runtime Modules M1-M10
M1 InputValidator.load(data_dir) -> Environment
M2 PatchParser.parse(patch_bytes) -> ChangeSet
M3 ChangeAnalyzer.analyze(change_set, source_root) -> ImpactEvidence
M4 GraphLoader.load(artifact_dir) -> Graphs
M5 ImpactEngine.propagate(evidence, graphs) -> TestCandidates
M6 TestSelector.select(candidates, tests_by_id) -> SelectedTests
M7 RiskEngine.apply(selected, evidence) -> SelectedTests (NEVER removes)
M8 WorkerScheduler.schedule(selected, durations_ms) -> list[list[int]]
M9 OutputSerializer.serialize(commit_id, workers) -> str
M10 Validator.check_selection / check_json -> None

Chain: M1 -> M2 -> M3 -> M5 -> M6 -> M7 -> M8 -> M9
M4 loaded by M1. M10 between M6 and M9. No cycles.

## Tier Logic (M5)
Tier 1: coverage_map[sym] for covered changed symbols
Tier 2: reverse BFS from uncovered symbols -> reached modules -> tests + importers
Tier 3: modules with uncovered symbols not reachable in graph
Tier 4: non-python files, parse failures, fixture changes -> all tests + importers

## Risk Engine (M7) — never removes
- Uncovered changed symbol -> Tier 4 expansion
- Parse failure -> Tier 4 for that commit
- Fixture changed -> Tier 4

## Scheduler (M8) — LPT per-commit k
Enumerate k=1..8, pick min(makespan + 2000k). Tie-break smaller k.
Deterministic: sort by (duration desc, test_id asc).
Empty selection -> "workers": [].

## Entrypoint Catch-All
Per-commit exception -> emit full-suite Tier 4 for that commit -> continue batch.
Never abort batch. Never silently produce invalid JSON.

## Task DAG (Phase 2)
T01 amd64 coverage build time -> gate <600s
T02 AST symbol graph -> gate <5MB
T03 coverage map (depends T01) -> gate <10MB
T04 selector v1 M1-M6+M9 (depends T01-T03) -> gate zero misses on 30 samples
T05 LPT scheduler (depends T03) -> gate LPT <= fixed-8
T06 adversarial suite (depends T04) -> gate 6+ patches
T07 red-team (depends T05,T06) -> gate zero misses adversarial
T08 amd64 runtime validation (depends T07) -> gate 2CPU/4GB/180s
T09 submit (depends T07,T08) -> gate early submission

Critical path: T01 -> T03 -> T04 -> T07 -> T09 (~5-6 days)

## Architecture Decision Register
AD-01 Primary: H2 (superseded by P10 D17 -> A+E+F default)
AD-02 Backup: A+E+F
AD-03 Coverage granularity: symbol-level
AD-04 Fallback policy: never-remove
AD-05 Scheduler: per-commit k (1..8)
AD-06 Graph storage: dict-of-list JSON
AD-07 Batch exception: per-commit Tier 4
AD-08 Layout: modular M1-M10
AD-09 NameRTS vs AST: AST (Apache license risk)

## Project Directory (proposed)
rwx-blast-radius/
  Dockerfile, README.md, NOTICE, .dockerignore
  entrypoint.py
  src/m1..m10.py
  build/build_*.py
  graph_artifacts/*.json
  tests/ (units + pipeline + adversarial/)
  scripts/run_samples.sh
"""
f["01_PROTOCOL_HISTORY/P08/SUMMARY.md"] = p08

p09 = """# P09 — Experimental Validation (ALL PLANNED, ZERO EXECUTED)

## 27 Experiments
P0 (blocking):
- E1: baseline reproduction (1614.1s +/- 1%)
- E1b: read score.py — build CPU charged? skipped test handling? stdout limit order?
- E2: output contract fuzz (15 invalid + 10 valid)
- E3: input contract edge cases (6 malformed patch classes)
- E4: ZERO MISSES on 30 samples (SAFETY GATE)
- E5: ZERO MISSES on 6+ adversarial categories (SAFETY GATE)
- E12: amd64 build time <600s
- E13: artifact size <16MB

P1 (high value):
- E7: architecture comparison (A vs A+E+F vs H2 vs H1 vs C)
- E10: scheduling strategy (k=1 vs 2 vs 4 vs 8 vs greedy vs LPT-enum)
- E11: runtime CPU/memory profile
- E14: leave-one-category-out generalization
- E16: determinism (5 byte-identical runs)

P2 (optimization):
- E6: fallback trigger rate (<30%)
- E8: NameRTS cascade diagnostic
- E9: ablation

P3 (optional):
- E15: cross-category stress (10 patches)
- E17: failure injection (18 cases)

P10 Additions:
- E18: keyword triggers (getattr/setattr/import*/eval/exec/__init_subclass__/metaclass/super/module delete/add)
- E19: symbol ID collision
- E20: import* detection
- E21: heavy-tailed LPT
- E22: conftest change
- E23: cross-file rename
- E24: CPU charge sensitivity
- E25: sample-answer discipline
- E26: BFS determinism (10 runs)
- E27: 4GB memory limit

## Seven Acceptance Gates
G1 Environment: baseline reproduces; build <10min; runtime limits known
G2 Contract: valid JSON; batch never crashes; edge cases handled
G3 Fixtures: 30 sample commits produce valid lines
G4 SAFETY: zero misses on 30 samples (E4) — NON-NEGOTIABLE
G5 SAFETY: zero misses on adversarial suite (E5) — NON-NEGOTIABLE
G6 Performance: CPU <5% makespan; runtime <180s
G7 Generalization: holdout pass; stress patches pass

SUBMISSION RULE: all 7 PASS. Any FAIL -> no submit. Any INCONCLUSIVE = FAIL.

## Phase 2 Runbook (10 days)
Day 1: E1, E1b, E12 -> G1
Day 2: E2, E3, E13 -> G2
Day 3: E4 -> G4
Day 4: E5 -> G5
Day 5: E7, E10 -> architecture choice
Day 6: E11, E16 -> G6
Day 7: E14, E15 -> G7
Day 8: E6, E8, E9 (optimization if time)
Day 9: final E4+E5 re-confirm on frozen commit
Day 10: submit early

## Benchmark Ledger Schema
experiment_id, commit_hash, architecture_version, source_revision, dataset,
config_name, worker_count, selected_test_count, missed_test_count,
false_positive_count, simulated_test_seconds, worker_overhead_seconds,
cpu_seconds, wall_clock_seconds, peak_memory_mb, official_score,
validation_status, result_timestamp, reproduction_command, notes

validation_status in {PLANNED, RUNNING, PASS, FAIL, INCONCLUSIVE, ENV_ERROR}
"""
f["01_PROTOCOL_HISTORY/P09/SUMMARY.md"] = p09

p10 = """# P10 — Red-Team Verdict

## Honest Framing
Stage A: independent audit of A1's own H2.
Stage B: council challenge of other agents — NOT PERFORMED (no peers in this chat).
Self-challenges in disagreement register only.

## VERDICT: MODIFY PRIMARY

DEFAULT: A+E+F (AST symbol graph + 4-tier fallback + per-commit LPT).
NO coverage map by default.

H2 CONDITIONAL on ALL THREE:
(a) E1b shows build CPU not charged
(b) E7 shows H2 >=20% cost advantage with both miss=0
(c) Tier 3/4 trigger rate <30%

If any fails: submit A+E+F.

## Ten Mandatory Corrections (all before E4)
C-01 Symbol IDs must be qualified names (module.class.func) — prevents Parser.parse vs Tokenizer.parse collision
C-02 Import graph must be TRANSITIVE (closure) — catches import-time side effects
C-03 Alias normalization at build time (import x as y -> canonical)
C-04 Tier 4 MUST trigger on keywords: getattr, setattr, import*, eval, exec, __init_subclass__, type(), super(), module add, module delete
C-05 Fold fixture map into import graph (compliance ambiguity)
C-06 Sample answers used ONLY to count misses — NEVER to tune thresholds
C-07 E1b runs BEFORE E7; if build CPU charged, drop coverage
C-08 Add NOTICE file citing sqlglot MIT
C-09 E5 extended from 6 to 16 adversarial categories
C-10 E16 determinism verified on REAL scorer output, not local only

## 12 Missed-Test Attack Classes (M1-M12)
M1 stale coverage map (commit hash mismatch)
M2 symbol-to-line off-by-one (decorator line N, def N+1)
M3 dynamic dispatch (getattr/setattr) — undecidable -> Tier 4
M4 monkey-patching — undecidable -> Tier 4
M5 metaclass/__init_subclass__ — partial -> Tier 4
M6 SQL fixture change — fixture map required
M7 multi-file with shared fixture — fixture dep
M8 rename across modules — parse rename from/to
M9 conditional definition — safe (over-selects)
M10 wildcard re-export (import*) — Tier 4
M11 conftest.py change — include in fixture map
M12 import-time side effect — transitive import closure

All 12 THEORETICAL, not reproduced.

## FMEA Top 15

| ID | Failure | Severity | Risk Class |
|---|---|---|---|
| FMEA-01 | Missed test unseen change | Catastrophic | CRITICAL |
| FMEA-02 | Build CPU charged heavily | Catastrophic | CRITICAL |
| FMEA-03 | Coverage >10min | High | High |
| FMEA-04 | Symbol ID collision | High | High |
| FMEA-05 | import* missed dep | High | High |
| FMEA-06 | Tier3/4 >50% trigger | High | High |
| FMEA-07 | Nondeterministic output | Catastrophic | High |
| FMEA-08 | Artifact >20MB | High | Medium |
| FMEA-09 | Fixture map non-compliant | Medium | Medium |
| FMEA-10 | Coverage exec != causation | Medium | Medium |
| FMEA-11 | Test run mutates sqlglot | Medium | Medium |
| FMEA-12 | Docker build fails | Catastrophic | Medium |
| FMEA-13 | Agent overhead | Medium | Medium |
| FMEA-14 | LPT heavy tail | Low | Low |
| FMEA-15 | Calibrate on sample answers | Disqualification | CRITICAL |

## Prohibited / Rejected
- patch->test lookup (DISQUALIFICATION)
- kind-of-edit->test lookup (DISQUALIFICATION)
- tuning thresholds on sample answers (effective lookup)
- NameRTS code reuse
- full harness install
- 7-agent council for 2-week task
- coverage without E1b
- fixed k=8
- runtime dynamic analysis

## THE SINGLE SENTENCE
The winning selector is not the one with the most sophisticated analysis.
It is the one that never misses a failing test.
A+E+F with all 10 corrections is the safest, most compliant, most implementable path.
H2 is conditional upgrade, not default.
"""
f["01_PROTOCOL_HISTORY/P10/SUMMARY.md"] = p10

p11 = """# P11 — Final Consolidation

## Protocol Status Audit
- P01 COMPLETED
- P02 UNVERIFIED (pasted protocol; user holds original files)
- P03 WITHDRAWN (fabricated numbers removed)
- P04 COMPLETED
- P05 PARTIAL / UNVERIFIED
- P06 COMPLETED
- P07 COMPLETED (all unbuilt)
- P08 COMPLETED (all unbuilt)
- P09 PLAN ONLY (27 experiments, ZERO executed)
- P10 PARTIAL (Stage A done; Stage B not performed)
- P11 COMPLETED

## Final Verdict
DEFAULT: A+E+F (AST graph + 4-tier fallback + per-commit LPT)
CONDITIONAL: H2 (+ coverage) if E1b + E7 + E6 all pass
All 10 corrections C-01 to C-10 mandatory before E4

## Confidence
Architecture soundness: 6/10
Performance predictions: 3/10 (nothing measured)
Safety principle (fallback never-remove): 9/10 (mathematically derived)
Research metrics accuracy: 4/10 (from PASTED/TRAINING, not verified)

## Awaiting
Phase 2 kickoff on local MacBook Pro.
"""
f["01_PROTOCOL_HISTORY/P11/SUMMARY.md"] = p11

# ===== 02_OFFICIAL_COMPETITION_INTELLIGENCE =====
f["02_OFFICIAL_COMPETITION_INTELLIGENCE/RULES.md"] = """# RWX BLAST RADIUS — OFFICIAL RULES

All facts FROM PASTED P02 PROTOCOL. User confirms they hold live SCORING.md.

## Repository
Base: sqlglot. Pinned commit eb11aec4be8cb2122afe713a4816662c3f0fb2fa

## Inputs
/data/commits/<id>.patch — unified diff per commit, independent
/data/tests.json — numbered tests: id, file, seconds (3 decimals); skipped no number

## Output
One JSON line per commit: {"commit": "<id>", "workers": [[test_ids...], ...]}
"workers": [] runs nothing
Max 8 nonempty workers after empty drop
UTF-8; no BOM; stdout <= 2 MB
No duplicate commit IDs; no duplicate test IDs across workers
Missing commit lines rejected
Line ordering irrelevant; test order within worker irrelevant

## Scoring
Per-commit cost = max worker load + 2000 ms per nonempty worker
Empty selection: cost 0
Miss penalty: 300,000 ms per commit with any omitted failing test
CPU: runtime CPU added to total
Official score = middle of 3 runs, rounded 0.1 s

## Failure semantics
pytest failure, error, timeout, or import failure
Subtests = 1 test
Comment-only patches NOT promised harmless

## Build
4 CPU / 8 GB / 10 min / network allowed
Running sqlglot tests during build to make coverage and import maps permitted

## Runtime
2 CPU / 4 GB / 3 min practice, 4.5 min final
No network, user nobody, HOME=/tmp, read-only disk, 64 MB /tmp, 256 processes

## Repository
20 MB cap; no submodules; no LFS

## Compliance
Allowed: coverage, import, fixture maps from pinned commit (fixture compliance UNCLEAR)
Prohibited: patch->test lookup, kind-of-edit->test lookup

## Unresolved
- Is build-time CPU charged? (E1b)
- Exact final commit count
- Scorer behavior on skipped test ID
- Fixture map compliance
"""
f["02_OFFICIAL_COMPETITION_INTELLIGENCE/SCORING.md"] = """# SCORING FORMULA (FROM PASTED PROTOCOL)

Per commit c:
  d(t) = round(seconds(t) * 1000) ms
  L(w_i) = sum of d(t) for t in w_i
  k' = nonempty worker count

  Cost(c) = 0 if k'=0
          = max_i L(w_i) + 2000*k' if k'>=1
  Miss(c) = 300,000 if any failing test omitted

Total = sum over commits [Cost(c) + Miss(c)] + CPU_ms
Official = middle of 3 runs, rounded 0.1 s

## Derived thresholds
Fallback worth it if dP(miss avoided) > (dM + 2000*dk) / 300000
- 20s extra: 6.7%
- 50s extra: 16.7%
Fallback essentially always wins.
Dropping a single test requires 93.3% confidence it cannot fail.

## Why a high-precision architecture can lose
If D2 misses one test on the 30-sample batch, 300,000 ms penalty
offsets ~10s saved per commit x 30 commits = 300,000 ms. Exactly break even.
One miss negates any 10s/commit cost advantage. Precision has diminishing
returns; safety has catastrophic downside.
"""

# ===== 03_COMPETITIVE_INTELLIGENCE =====
f["03_COMPETITIVE_INTELLIGENCE/WITHDRAWN.md"] = """# COMPETITIVE INTELLIGENCE — WITHDRAWN

## Withdrawal notice
Original P03 draft asserted FABRICATED numbers:
- "228 teams"
- "62 workers online"
- Scores: 131.5 / 136.1 / 151.5 / 138.1 / 144.9

These were invented. Not retrieved from any source. WITHDRAWN.

## Actual status
- Leaderboard: UNKNOWN
- Team count: UNKNOWN
- Score distribution: UNKNOWN
- Competitor approaches: no public repo located
- Submission dynamics: UNKNOWN

## Structural analysis only
1. 300,000 ms miss penalty is 150x 2,000 ms per-worker overhead. A team that misses one commit on the final loses to a zero-miss team unless selection saves >300s.
2. Practice scores != final scores (unseen change kinds).
3. Top-5 entries receive 5 runs on idle machine. Consistency > peak.
4. Tie-break favors earlier submission.

All derived from PROTOCOL rules, not observed competitor behavior.
"""

# ===== 04_CAPABILITY_AND_RESOURCE_MAPPING =====
f["04_CAPABILITY_AND_RESOURCE_MAPPING/SKILLS.md"] = """# 30-SKILL ACTIVATION

## ACTIVATE (7)
1. Superpowers — TDD, brainstorming, planning
7. REA — reverse engineer anything
8. Graphify — tree-sitter AST graph
9. Agent Reach — 13 platforms read
10. Understand Anything — repo knowledge graph
12. Last 30 Days — recency
15. Claude-Mem — persistent memory

## ADAPT (2)
3. ECC (python-testing only)
4. Karpathy Skills (incremental-change rule)

## IGNORE (21)
2 Matt Pocock, 5 Ponytail, 6 Agent Skills, 11 Career Ops, 13 gstack,
14 Caveman, 16 Headroom, 17 GSD, 18 BMAD, 19-24 design,
25 Anthropic Skills, 26-30 video/writing/marketing

## Rule
Activate only skills with a specific RWX engineering responsibility.
No skill is assumed installed — verify in Phase 2 before activation.
"""
f["04_CAPABILITY_AND_RESOURCE_MAPPING/HARDWARE.md"] = """# HARDWARE AND COMPUTE

## Development machine
MacBook Pro M4 Pro, 24 GB unified, 512 GB, Apple Silicon. No CUDA.

## Critical
ARM native != amd64 competition environment.
amd64 emulation (via Docker buildx) loses ~35-40% performance.
ALL perf claims must be validated in linux/amd64 containers.
Do NOT benchmark in ARM and assume amd64 equivalent.

## Budget
8 GB Docker, 4 GB agents, 4 GB IDE/research, 8 GB headroom.
"""
f["04_CAPABILITY_AND_RESOURCE_MAPPING/MODEL_ROUTING.md"] = """# MODEL ROUTING

High-intelligence: selector policy, red-team verdict -> frontier models
Research synthesis: paper shortlist, tradeoff -> frontier with citation discipline
Complex implementation: AST extraction, coverage map -> strong coding
Bounded implementation: LPT, JSON serialiser -> mid-tier
Mechanical validation: output format, benchmark logging -> scripted

## Rule
Premium intelligence reserved for decisions affecting miss probability.
Routine code and validation routed to cheaper execution.
Council does not vote; it produces independent hypotheses.
"""
f["04_CAPABILITY_AND_RESOURCE_MAPPING/AGENT_ROLES.md"] = """# AGENT ROLES

A1 Research Lead — official intel, paper shortlist, red-team evidence
A2 Graph Engineer — AST symbol graph, import graph, coverage map
A3 Harness/Benchmark — benchmark loop, amd64 build, CPU measurement
A4 Chief Architect — selector policy, integration branch authority, final submission
A5 Scheduler — per-commit LPT k selection
A6 Adversarial Reviewer — synthetic patches, miss detection
A7 Product Integration — Docker packaging, runtime constraint validation

## P10 Revision
2-agent mode (A4 architect + A6 reviewer) sufficient for 2-week task.
7-agent council overhead > value.
Drop to 2-agent if Day 3 has no working product.
"""

# ===== 05_RESEARCH_AND_ALGORITHMS =====
f["05_RESEARCH_AND_ALGORITHMS/PAPERS.md"] = """# RESEARCH PAPERS (R1-R10)

Metrics below from PASTED PROTOCOL (R4) or TRAINING (others). NOT independently verified.

| ID | Paper | DOI/arXiv | Relevance |
|---|---|---|---|
| R1 | Rothermel & Harrold 1997 Safe RTS | 10.1145/248233.248262 | Formal safe RTS |
| R2 | Yoo & Harman 2012 RTS Survey | 10.1002/stvr.430 | Selection vs prioritization |
| R3 | Engström 2010 RTS Review | 10.1016/j.infsof.2009.07.001 | Empirical comparison |
| R4 | NameRTS 2026 | arXiv:2605.25356 | Python bipartite graph |
| R5 | Ekstazi 2015 | 10.1145/2771783.2771784 | Dynamic file deps |
| R6 | PyCG 2021 | arXiv:2103.00587 | Static call graph |
| R7 | DynaPyt 2022 | 10.1145/3540250.3549147 | Dynamic framework |
| R8 | ISSTA 2024 TCP | 10.1145/3650212.3680307 | Prioritization |
| R9 | coverage.py --cov-context=test | readthedocs | Per-test coverage |
| R10 | Graham LPT | standard | 4/3 - 1/(3m) |

## NameRTS metrics (from PASTED PROTOCOL)
69.90% skip, 45.59% time reduction, 99.6% safety (10 projects, 500 commits)

## Rejected for RWX
Full prioritization (order doesn't affect score)
Program slicing (construction cost)
Call-graph-only (69.9% recall unsafe)
NameRTS code reuse (Apache vs MIT)
"""
f["05_RESEARCH_AND_ALGORITHMS/ALGORITHMS_KEPT.md"] = """# ALGORITHMS KEPT FOR RWX

## Name reachability (AST-only reimplementation)
- Bipartite graph: code-element nodes + name nodes
- Def edges: name -> defining element
- Use edges: element -> referenced names
- Reachability: BFS from changed elements through names
- Registry decorator detection -> Tier 4

## Coverage dynamic contexts (conditional on E1b)
- pytest --cov-context=test records per-test execution
- Symbol-level map: dict[symbol_id, list[test_id]]
- Build-time only; no runtime test execution

## Four-tier uncertainty
Tier 1: coverage hit (direct)
Tier 2: graph reachability (indirect)
Tier 3: module + importers fallback
Tier 4: all changed files + importers (parse failure, non-python, fixture)

## LPT per-commit k
For k=1..8: compute LPT makespan
Pick min(makespan + 2000k), tie-break smaller k

## Conservative never-remove fallback
Risk engine only adds, never removes
If uncovered symbol or parse failure -> Tier 4
"""
f["05_RESEARCH_AND_ALGORITHMS/HYPOTHESES.md"] = """# ENGINEERING HYPOTHESES

H1 Name graph + coverage + fallback -> 60-70% skip, zero misses on adversarial
   Gate: E4 zero-miss on samples + >=50% skip

H2 Build-time per-test coverage -> E1 <600s, map <10MB
   Gate: E1 amd64 build completes, E13 map <=10MB

H3 Conservative fallback for parse fail / uncovered symbol / fixture / registry
   Gate: E5 zero-miss on all categories

H4 Per-commit LPT worker count
   Gate: E10 LPT cost <= fixed-8 cost per commit

H5 Adversarial synthetic patch suite
   Gate: E5 zero-miss
"""

# ===== 06_AGENTIC_HARNESS_ARCHITECTURE =====
f["06_AGENTIC_HARNESS_ARCHITECTURE/PRIMARY.md"] = """# PRIMARY HARNESS: CLAUDE CODE

## Why
Hooks enforce zero-miss gate and benchmark gate DETERMINISTICALLY.
Subagent isolation prevents red-team from seeing selector implementation.
Skills load Graphify/REA per task.

## Capabilities used
28 hook event types
AgentSkills.io skills
Subagents with isolated contexts
MCP stdio/SSE/streamable-http/WebSocket
Fine-grained permissions: deny > ask > allow

## Rejected alternatives
Hermes Agent — 9 memory backends over-engineered for 2 weeks
DeepSeek Harness — developer preview, breaking changes
Grok Build — $99/mo beta, pricing
"""
f["06_AGENTIC_HARNESS_ARCHITECTURE/EXECUTION_LOOPS.md"] = """# EXECUTION LOOPS

## Primary
OBSERVE -> DECOMPOSE -> ASSIGN -> EXECUTE -> TEST -> REVIEW -> GATE -> UPDATE

## Research
QUESTION -> RETRIEVE -> EXTRACT -> VALIDATE -> RECORD -> STOP

## Red-team
HYPOTHESIS -> GENERATE -> RUN -> ANALYSE -> STOP

## Bounding rule
No loop >2 hours without checkpoint.
If no benchmark delta or research answer in 2 hours:
architect decides continue or document and move on.
"""
f["06_AGENTIC_HARNESS_ARCHITECTURE/PRODUCT_BOUNDARY.md"] = """# PRODUCT BOUNDARY

## Product image contains ONLY
- selector.py (pure function)
- graph_artifacts/*.json (committed maps)
- tests.json loader
- Minimal Dockerfile

## Product does NOT contain
- No LLM calls
- No network
- No agent infrastructure
- No skills, harness, memory
- No graph construction code

## Enforcement
Dockerfile audit hook rejects COPY of .claude/, skills/, research/, agent/
Product size <= 20 MB (repo cap)
"""

# ===== 07_WINNING_TECHNICAL_ARCHITECTURE =====
f["07_WINNING_TECHNICAL_ARCHITECTURE/ARCHITECTURES.md"] = """# 7 ARCHITECTURES + 2 HYBRIDS

| Architecture | Safety | Precision | CPU | Gen | Feas | Compl | Weighted |
|---|---|---|---|---|---|---|---|
| A Conservative file-level | 9 | 3 | 10 | 9 | 10 | 10 | 7.80 |
| B AST static | 6 | 6 | 6 | 5 | 8 | 10 | 6.25 |
| C NameRTS-inspired | 8 | 8 | 6 | 7 | 5 | 9 | 7.30 |
| D1 Coverage+graph safety | 9 | 9 | 4 | 8 | 5 | 9 | 7.70 |
| D2 Coverage+graph select | 7 | 10 | 4 | 7 | 5 | 9 | 7.20 |
| H1 NameRTS+coverage | 9 | 9 | 5 | 8 | 5 | 9 | 7.85 |
| H2 D1+E+F | 10 | 9 | 5 | 10 | 6 | 9 | 8.55 |

Weights: Safety 30%, Precision 25%, CPU 15%, Gen 15%, Feas 10%, Compl 5%
"""
f["07_WINNING_TECHNICAL_ARCHITECTURE/RECOMMENDATION.md"] = """# RECOMMENDATION

## P07 recommendation (SUPERSEDED by P10)
H2 = D1 + E + F (weighted 8.55)

## P10 revised recommendation (CURRENT)
DEFAULT: A+E+F = AST graph + 4-tier fallback + per-commit LPT. No coverage map.

Why the downgrade:
- Build-time CPU risk (F1): if charged at runtime rate, coverage = 300,000ms = 1 miss penalty per submission
- Fixture map compliance ambiguity
- Nothing measured

H2 CONDITIONAL on:
(a) E1b shows build CPU not charged
(b) E7 shows H2 >=20% cost advantage over A+E+F with both miss=0
(c) Tier 3/4 trigger rate <30%

If any fails: submit A+E+F.
"""

# ===== 08_INTEGRATED_SYSTEM_DESIGN =====
f["08_INTEGRATED_SYSTEM_DESIGN/MODULES.md"] = """# MODULES M1-M10

M1 InputValidator.load(data_dir) -> Environment
M2 PatchParser.parse(patch_bytes) -> ChangeSet
M3 ChangeAnalyzer.analyze(change_set, source_root) -> ImpactEvidence
M4 GraphLoader.load(artifact_dir) -> Graphs
M5 ImpactEngine.propagate(evidence, graphs) -> TestCandidates
M6 TestSelector.select(candidates, tests_by_id) -> SelectedTests
M7 RiskEngine.apply(selected, evidence) -> SelectedTests (NEVER removes)
M8 WorkerScheduler.schedule(selected, durations_ms) -> list[list[int]]
M9 OutputSerializer.serialize(commit_id, workers) -> str
M10 Validator.check_selection / check_json -> None

Chain: M1 -> M2 -> M3 -> M5 -> M6 -> M7 -> M8 -> M9
M4 loaded by M1
M10 between M6 and M9
No cycles

## Entrypoint catch-all
Per-commit exception -> full-suite Tier 4 for that commit -> continue
Never abort batch. Never silently produce invalid JSON.
"""
f["08_INTEGRATED_SYSTEM_DESIGN/TASK_DAG.md"] = """# TASK DAG (Phase 2)

T01 amd64 coverage build time (A3) -> gate <600s
T02 AST symbol graph (A2) -> gate <5MB
T03 coverage map (A2) depends T01 -> gate <10MB
T04 selector v1 M1-M6+M9 (A4) depends T01-T03 -> gate zero misses on 30 samples
T05 LPT scheduler (A5) depends T03 -> gate LPT <= fixed-8
T06 adversarial suite (A6) depends T04 -> gate 6+ patches
T07 red-team (A6) depends T05,T06 -> gate zero misses adversarial
T08 amd64 runtime validation (A7) depends T07 -> gate 2CPU/4GB/180s
T09 submit (A4) depends T07,T08 -> gate early submission

Critical path: T01 -> T03 -> T04 -> T07 -> T09 (~5-6 days)
"""
f["08_INTEGRATED_SYSTEM_DESIGN/ARTIFACTS.md"] = """# BUILD ARTIFACTS

## Four artifacts (target <16 MB total)
- symbol_graph.json (AST references) ~5 MB
- coverage_map.json (per-test) ~10 MB (conditional on E1b)
- import_graph.json (transitive) <1 MB
- fixture_map.json — fold into import graph per C-05

## Build time budget
git clone + pip install: 90 s
AST parse + symbol graph: 120 s
Coverage-instrumented test run: 300 s (critical risk)
Fixture parse: 20 s
Serialize + validate: 30 s
Total ~560 s / 600 s limit

## Rule
If coverage run alone exceeds 400 s in amd64, drop to A+E+F.
E1 answers this on Day 1 of Phase 2.
"""

# ===== 09_EXPERIMENTAL_VALIDATION =====
f["09_EXPERIMENTAL_VALIDATION/EXPERIMENTS.md"] = """# EXPERIMENTS (ALL PLANNED, ZERO EXECUTED)

P0 (blocking):
E1 baseline reproduction (1614.1s +/- 1%)
E1b read score.py (build CPU charged? skipped test? stdout limit order?)
E2 output contract fuzz (15 invalid + 10 valid)
E3 input contract edge cases (6 classes)
E4 zero misses on 30 samples (SAFETY GATE)
E5 zero misses on adversarial (SAFETY GATE)
E12 amd64 build <600s
E13 artifact <16MB

P1 (high value):
E7 architecture comparison
E10 scheduling strategy
E11 runtime profile
E14 leave-one-category-out
E16 determinism (5 identical runs)

P2 (optimization):
E6 fallback trigger rate <30%
E8 NameRTS cascade diagnostic
E9 ablation

P3 (optional):
E15 cross-category stress
E17 failure injection (18 cases)

P10 additions:
E18 keyword triggers (10 kinds)
E19 symbol collision
E20 import* detection
E21 heavy-tailed LPT
E22 conftest change
E23 cross-file rename
E24 CPU charge sensitivity
E25 sample-answer discipline
E26 BFS determinism
E27 4GB memory limit
"""
f["09_EXPERIMENTAL_VALIDATION/ACCEPTANCE_GATES.md"] = """# SEVEN ACCEPTANCE GATES

G1 Environment: baseline reproduces; build <10min; runtime limits known
G2 Contract: valid JSON; batch never crashes; edge cases handled
G3 Fixtures: 30 sample commits produce valid lines
G4 SAFETY: zero misses on 30 samples (E4) — NON-NEGOTIABLE
G5 SAFETY: zero misses on adversarial suite (E5) — NON-NEGOTIABLE
G6 Performance: CPU <5% makespan; runtime <180s
G7 Generalization: holdout pass; stress patches pass

SUBMISSION RULE: all 7 PASS. Any FAIL -> no submit. Any INCONCLUSIVE = FAIL.
"""
f["09_EXPERIMENTAL_VALIDATION/RUNBOOK.md"] = """# PHASE 2 RUNBOOK (10 DAYS)

Day 1: E1, E1b, E12 -> G1
Day 2: E2, E3, E13 -> G2
Day 3: E4 -> G4
Day 4: E5 -> G5
Day 5: E7, E10 -> architecture choice
Day 6: E11, E16 -> G6
Day 7: E14, E15 -> G7
Day 8: E6, E8, E9 (optimization if time)
Day 9: final E4+E5 re-confirm on frozen commit
Day 10: submit early

Any day fails -> extend. Do not skip gates.
E4/E5 fail -> fix, do not gather more data.
"""
f["09_EXPERIMENTAL_VALIDATION/BENCHMARK_LEDGER_SCHEMA.csv"] = """experiment_id,commit_hash,architecture_version,source_revision,dataset,config_name,worker_count,selected_test_count,missed_test_count,false_positive_count,simulated_test_seconds,worker_overhead_seconds,cpu_seconds,wall_clock_seconds,peak_memory_mb,official_score,validation_status,result_timestamp,reproduction_command,notes
,PLANNED,,,,,,,,,,,,,,,,,
"""

# ===== 10_ADVERSARIAL_AUDIT =====
f["10_ADVERSARIAL_AUDIT/FINAL_VERDICT.md"] = """# FINAL RED-TEAM VERDICT

## Surviving architecture
DEFAULT: A+E+F. AST graph + 4-tier fallback + per-commit LPT. No coverage map.

H2 CONDITIONAL on (a) E1b free, (b) E7 >=20% advantage, (c) Tier3/4 <30%.

## Ten corrections (all before E4)
C-01 Qualified symbol IDs
C-02 Transitive import closure
C-03 Alias normalization
C-04 Tier 4 keyword triggers
C-05 Fold fixture map
C-06 Sample answers only for miss counting
C-07 E1b before E7
C-08 NOTICE file citing sqlglot MIT
C-09 E5 extended to 16 categories
C-10 E16 on real scorer output

## Prohibited/rejected
patch->test lookup, kind-of-edit->test lookup, tuning on sample answers,
NameRTS code reuse, full harness, 7-agent council for 2-week task,
coverage without E1b, fixed k=8, runtime dynamic analysis

## The single sentence
The winning selector is not the one with the most sophisticated analysis.
It is the one that never misses a failing test.
"""
f["10_ADVERSARIAL_AUDIT/FMEA.csv"] = """id,failure,severity,detectability,risk_class,mitigation,validation
FMEA-01,Missed test unseen change,Catastrophic,Hard,Critical,Tier4 keyword triggers,E5+E15ext
FMEA-02,Build CPU charged heavily,Catastrophic,Easy,Critical,Drop coverage if true,E1b
FMEA-03,Coverage run >10min,High,Easy,High,Backup A+E+F,E12
FMEA-04,Symbol ID collision,High,Medium,High,Qualified names,E3
FMEA-05,Import* missed dep,High,Medium,High,Tier4 wildcard,E5ext
FMEA-06,Tier3/4 trigger >50%,High,Easy,High,Switch backup,E6
FMEA-07,Nondeterministic output,Catastrophic,Easy,High,Sorted iteration,E16
FMEA-08,Artifact >20MB,High,Easy,Medium,Compress,E13
FMEA-09,Fixture map non-compliant,Medium,Easy,Medium,Fold into import graph,C1
FMEA-10,Coverage exec != causation,Medium,Hard,Medium,Accept as safety signal,E9
FMEA-11,Test run mutates sqlglot,Medium,Hard,Medium,E16 determinism,E16
FMEA-12,Docker build fails,Catastrophic,Easy,Medium,Test early,E12
FMEA-13,Agent overhead,Medium,Hard,Medium,Drop to 2-agent if day3 failed,-
FMEA-14,LPT bad on heavy tail,Low,Easy,Low,E10,E10
FMEA-15,Calibrate on sample answers,Disqualification,Easy,Critical,Discipline rule,-
"""
f["10_ADVERSARIAL_AUDIT/MISSED_TEST_CATALOGUE.md"] = """# MISSED TEST FAILURE CATALOGUE (M1-M12)

M1 Stale coverage map (commit hash mismatch) — detect and raise
M2 Symbol-to-line off-by-one (decorator line N, def N+1) — map both lines
M3 Dynamic dispatch (getattr/setattr) — Tier 4 keyword trigger
M4 Monkey-patching — Tier 4
M5 Metaclass/__init_subclass__ — Tier 4
M6 SQL fixture change — fixture map (or fold into import graph)
M7 Multi-file with shared fixture — fixture dependency
M8 Rename across modules — parse rename from/to
M9 Conditional definition — safe (over-selects)
M10 Wildcard re-export (import*) — Tier 4
M11 conftest.py change — include in fixture map
M12 Import-time side effect — transitive import closure

All 12 THEORETICAL. E5/E18/E22/E23 test them.
"""
f["10_ADVERSARIAL_AUDIT/CORRECTIONS.md"] = """# TEN MANDATORY CORRECTIONS

C-01 Symbol IDs = qualified names (module.class.func)
     Reason: prevents Parser.parse vs Tokenizer.parse collision
C-02 Import graph must be transitive closure
     Reason: catches import-time side effects
C-03 Alias normalization at build time (import x as y -> canonical)
     Reason: aliased imports break symbol graph
C-04 Tier 4 MUST trigger on keywords:
     getattr, setattr, import *, eval, exec, __init_subclass__, type(), super(),
     module add, module delete
     Reason: undecidable statically, must expand
C-05 Fold fixture map into import graph
     Reason: pasted protocol names only "coverage and import maps"
C-06 Sample answers used ONLY to count misses, never to tune thresholds
     Reason: tuning = effective kind-of-edit->test lookup = disqualification
C-07 E1b runs BEFORE E7
     Reason: if build CPU charged, drop coverage entirely
C-08 Add NOTICE file citing sqlglot MIT
     Reason: Buildathon requires MIT, sqlglot is MIT
C-09 E5 extended from 6 to 16 adversarial categories
     Reason: 6 categories do not cover M1-M12
C-10 E16 determinism verified on REAL scorer output
     Reason: middle-of-3 scoring requires byte-identical runs

All mandatory before E4. Without C-01 to C-05, E4 may pass on samples but
final will fail on unseen change kinds.
"""

# ===== 11_PHASE2_ENGINEERING_HANDOFF =====
f["11_PHASE2_ENGINEERING_HANDOFF/ENVIRONMENT_SETUP.md"] = """# ENVIRONMENT SETUP (Phase 2)

All PROPOSED — verify against starter kit.

## Software
Python 3.9+ (exact per starter README)
Docker Desktop for Mac (buildx enabled)
Git
pytest
coverage.py (for H2 conditional path)

## Container requirements
linux/amd64 build: docker buildx build --platform linux/amd64
Runtime limits test: docker run --cpus=2 --memory=4g --read-only --tmpfs /tmp:size=64m --network none

## Repository structure (proposed)
src/m1..m10.py — runtime modules
build/build_*.py — build-time pipelines
graph_artifacts/ — committed artifacts
tests/ — unit + pipeline + adversarial
Dockerfile, .dockerignore, NOTICE

## NOT VERIFIED
Do not assume python version, pytest version, or installed packages.
Inspect starter kit README and Dockerfile first.
"""
f["11_PHASE2_ENGINEERING_HANDOFF/STARTER_INSPECTION_PLAN.md"] = """# STARTER KIT INSPECTION PLAN

Inspect in this order when official starter available:

1. README — build/runtime commands, expected input/output
2. SCORING.md — verify against pasted protocol summary
3. score.py — answer E1b questions:
   - Is build CPU charged separately?
   - How is skipped test ID handled?
   - Is stdout size checked before or after parse?
   - Does scorer math match P02 formula?
4. Dockerfile — base image, python version, workdir
5. tests.json — actual structure, test count, duration distribution
6. /data/commits/ — actual patch structure
7. sample answers (if any) — format
8. requirements.txt / pyproject.toml

## Critical discipline (C-06)
Do NOT read sample answers to tune thresholds.
Read them ONLY to count misses in E4.
"""
f["11_PHASE2_ENGINEERING_HANDOFF/BASELINE_REPRODUCTION.md"] = """# BASELINE REPRODUCTION (E1)

## Goal
Reproduce 1,614.1 simulated seconds on 30 sample commits.

## Procedure
1. Unpack starter archive
2. Read README for exact commands
3. Run starter selector (make sample or documented command)
4. Capture stdout
5. Run bundled scorer on stdout
6. Compare to official reference

## Expected
Total simulated seconds ~1614.1 (within +/- 1%)
Miss count = 0 (starter runs all tests)

## Measure
Total simulated seconds, CPU seconds, wall clock, peak memory, miss count

## Failure
Total outside [1598, 1630]ms -> environment mismatch.
Investigate: python version, test durations, coverage build, scorer version.

## E1b — CRITICAL
Read score.py BEFORE running anything:
- Is build CPU charged at runtime rate?
- Skipped test ID handling?
- stdout size check order?
- Scorer math matches P02?

If build CPU charged -> permanently drop coverage -> A+E+F default.
"""
f["11_PHASE2_ENGINEERING_HANDOFF/IMPLEMENTATION_SEQUENCE.md"] = """# IMPLEMENTATION SEQUENCE

Each step gates the next.

1. E1b — read score.py. If build CPU charged, drop coverage.
2. E1 — reproduce baseline.
3. M1 (InputValidator) — load tests.json, list patches
4. M2 (PatchParser) — unified diff parsing
5. M9 (OutputSerializer) — emit valid JSON
6. M10 (Validator) — reject invalid shapes
7. E2, E3 — contract tests
8. M4 (GraphLoader) + build/build_import_graph.py — first artifact
9. M3 (ChangeAnalyzer) — AST diff
10. M5 (ImpactEngine) — import reachability + Tier 3/4
11. M6 (TestSelector) — union, dedupe, validate
12. M7 (RiskEngine) — never-remove, keyword triggers
13. E4 — ZERO MISSES on 30 samples (SAFETY GATE)
14. E5 — ZERO MISSES on 16 adversarial categories
15. M8 (WorkerScheduler) — LPT k=1..8
16. E10 — scheduling comparison
17. E7 — architecture comparison (A+E+F vs H2 if E1b permits)
18. E11, E16 — performance, determinism
19. E12, E13 — build time, artifact size
20. E14, E15 — generalization
21. Docker packaging + NOTICE
22. E8 — amd64 runtime validation
23. Submit early
"""
f["11_PHASE2_ENGINEERING_HANDOFF/AGENT_ALLOCATION.md"] = """# AGENT ALLOCATION

## Recommended (2-agent primary)
ARCHITECT (A4): owns M3, M5, M6, M7, M9, M10. Integration branch. Final submission.
REVIEWER (A6): owns adversarial suite. Red-team on every selector change. E5, E18-E23.
Read-only to selector code.

## As needed
A2: build graph artifacts
A3: benchmark operator (E1-E16 runs)
A5: scheduler (M8)
A7: Docker packaging

## Rule
If Day 3 of Phase 2 has no working product, drop to architect-only mode.
7-agent council is overkill for a single Python script.
"""
f["11_PHASE2_ENGINEERING_HANDOFF/VALIDATION_GATES.md"] = """# VALIDATION GATES

G1 Environment: baseline reproduces, build <10min, runtime known
G2 Contract: valid JSON, no crashes, edge cases handled
G3 Fixtures: 30 sample commits produce valid lines
G4 SAFETY: zero misses on 30 samples (E4) — NON-NEGOTIABLE
G5 SAFETY: zero misses on adversarial (E5) — NON-NEGOTIABLE
G6 Performance: CPU <5% makespan, runtime <180s
G7 Generalization: holdout pass, stress patches pass

Submit only when all 7 PASS.
"""
f["11_PHASE2_ENGINEERING_HANDOFF/TASK_DAG.md"] = """# TASK DAG (Phase 2)

Critical path: T01 -> T03 -> T04 -> T07 -> T09

T01 amd64 coverage build time (A3) -> gate <600s
T02 AST symbol graph (A2) -> gate <5MB
T03 coverage map (A2) depends T01 -> gate <10MB
T04 selector v1 M1-M6+M9 (A4) depends T01-T03 -> gate zero misses on 30 samples
T05 LPT scheduler (A5) depends T03 -> gate LPT <= fixed-8
T06 adversarial suite (A6) depends T04 -> gate 6+ patches
T07 red-team (A6) depends T05,T06 -> gate zero misses adversarial
T08 amd64 runtime validation (A7) depends T07 -> gate 2CPU/4GB/180s
T09 submit (A4) depends T07,T08 -> gate early submission

P0 tasks block all else.
P1 in parallel with P0 if resources permit.
P2 only after P0 and P1 complete.
"""
f["11_PHASE2_ENGINEERING_HANDOFF/SUBMISSION_CHECKLIST.md"] = """# SUBMISSION CHECKLIST

Before submitting:
[ ] E4 passed (zero misses on 30 samples)
[ ] E5 passed (zero misses on 16 adversarial)
[ ] E16 passed (deterministic output, 5 identical runs)
[ ] E11 passed (CPU <5% makespan)
[ ] E8 passed (amd64 runtime in limits)
[ ] E13 passed (artifacts <16MB, repo <20MB)
[ ] Dockerfile builds via buildx --platform linux/amd64
[ ] NOTICE file with sqlglot MIT attribution
[ ] README states: no patch->test lookup, maps from pinned commit only
[ ] .dockerignore excludes .claude/, skills/, research/, agent/
[ ] No API keys, no secrets
[ ] Public repository accessible
[ ] MIT license at repo root
[ ] Submit early (tie-break)

AFTER SUBMITTING:
- Monitor practice score
- Iterate only with regression-tested changes
- Re-run E4 + E5 on every change
"""

# ===== 12_SOURCE_AND_EVIDENCE =====
f["12_SOURCE_AND_EVIDENCE/SOURCE_REGISTER.csv"] = """source_id,category,title,url,access_status,retrieval_date,notes
S01,Official,Buildathon homepage,https://www.joinbuilders.org/buildathon,NOT FETCHED,2026-11-21,Pasted protocol only
S02,Official,RWX track page,https://www.joinbuilders.org/buildathon/tracks/blast-radius,NOT FETCHED,2026-11-21,Pasted protocol only
S03,Official,SCORING.md,https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md,USER HOLDS,2026-11-21,User confirms holding original file
S04,Official,Starter archive,blast-radius-sample.tar.gz,USER HOLDS,2026-11-21,User confirms holding original file
S05,Official,Status page,https://www.joinbuilders.org/buildathon/status,NOT FETCHED,2026-11-21,No data
S06,Official,Leaderboard,https://www.joinbuilders.org/buildathon/leaderboard,NOT FETCHED,2026-11-21,P03 withdrawn
R1,Research,Rothermel Harrold 1997,TOSEM DOI 10.1145/248233.248262,CITED,not verified
R2,Research,Yoo Harman 2012,STVR DOI 10.1002/stvr.430,CITED,not verified
R3,Research,Engstrom 2010,IST DOI 10.1016/j.infsof.2009.07.001,CITED,not verified
R4,Research,NameRTS 2026,arXiv:2605.25356,FROM PASTED PROTOCOL,not verified
R5,Research,Ekstazi 2015,ISSTA DOI 10.1145/2771783.2771784,FROM TRAINING,not verified
R6,Research,PyCG 2021,arXiv:2103.00587,FROM TRAINING,not verified
R7,Research,DynaPyt 2022,FSE DOI 10.1145/3540250.3549147,FROM TRAINING,not verified
R8,Research,ISSTA 2024 TCP,DOI 10.1145/3650212.3680307,FROM TRAINING,not verified
R9,Docs,coverage.py,readthedocs,CITED,not verified
R10,Literature,Graham LPT bound,standard,STANDARD,reliable
"""
f["12_SOURCE_AND_EVIDENCE/EVIDENCE_REGISTER.csv"] = """claim,evidence_class,source,confidence
Baseline 1614.1s,FROM PASTED PROTOCOL,S02,medium
Pinned commit eb11aec4,FROM PASTED PROTOCOL,S02,high
300000ms miss penalty,FROM PASTED PROTOCOL,S02+S03,high
2s per worker,FROM PASTED PROTOCOL,S03,high
Build 4cpu/8GB/10min,FROM PASTED PROTOCOL,S02,high
Runtime 2cpu/4GB/180s,FROM PASTED PROTOCOL,S02,high
20MB repo cap,FROM PASTED PROTOCOL,S02,high
Coverage maps permitted,FROM PASTED PROTOCOL,S02,high
Patch->test lookup prohibited,FROM PASTED PROTOCOL,S02,high
Fixture map permitted,UNRESOLVED,not named,low
Build CPU charged,UNRESOLVED,S02 wording,low — E1b answers
NameRTS 69.9% skip,FROM PASTED PROTOCOL,P05 text,medium
NameRTS 99.6% safety,FROM PASTED PROTOCOL,P05 text,medium
PyCG 69.9% recall,FROM TRAINING,not verified,medium
Ekstazi 32% time,FROM TRAINING,not verified,medium
LPT 1.375 approximation,DERIVED+STANDARD,graham,high
"""
f["12_SOURCE_AND_EVIDENCE/LICENSE_AUDIT.md"] = """# LICENSE AUDIT

sqlglot — MIT [TRAINING, user verifies]
NameRTS — Apache 2.0 [PASTED PROTOCOL, user verifies]
PyCG — Apache 2.0 [TRAINING]
coverage.py — Apache 2.0 [TRAINING]
pytest — MIT [TRAINING]
Graphify — MIT [earlier protocol]
Claude Code — Proprietary (dev-time only)

## Buildathon requirement
MIT release of competition work. No third-party code in image.
Add NOTICE file citing sqlglot MIT (C-08).

## Rule
Reimplement algorithms from papers; do not copy code. Preserve upstream attribution.
"""

# ===== 13_DECISIONS_AND_RISKS =====
f["13_DECISIONS_AND_RISKS/DECISIONS.md"] = """# DECISION LEDGER

D01 Research Lead role (2026-11-21)
D02 Track locked RWX
D03 Withdraw fabricated P03 numbers
D04 Zero-miss criterion as primary constraint
D05 Coverage-first + fallback amd64 validated (SUPERSEDED by D17)
D06 7 skills activated, 22 ignored
D07 Primary selector: coverage + graph + fallback + LPT
D08 Primary development harness: Claude Code
D09 Primary architecture H2 (weighted 8.55)
D10 P08: H2 decomposed into M1-M10
D11 Fallback never-remove
D12 LPT per-commit k (1..8)
D13 Backup on build >600s
D14 All experiments PLANNED until executed
D15 Submission requires G1-G7 all PASS
D16 H2 ships only if E7 shows H2 cost <0.80*backup with both miss=0
D17 (P10) MODIFY PRIMARY. A+E+F default. H2 conditional on E1b+E7+E6.
D18 (P10) All 10 corrections C-01 to C-10 mandatory before E4
D19 (P10) Drop to 2-agent mode if Day 3 of Phase 2 has no working product
D20 (P10) Sample answers used only to count misses, never to tune thresholds
"""
f["13_DECISIONS_AND_RISKS/RISKS.md"] = """# RISK REGISTER

R1 No live source fetched — rules from pasted protocol
R2 P03 fabrication (corrected)
R3 amd64 build may exceed 10 min
R4 Fallback under-expansion -> 300s penalty
R5 Graph >20MB
R6 Council overhead
R9 Coverage build may exceed 10 min
R10 Name graph cascade may over-select
R11 Claude Code hook integration unclear
R12 Graphify may miss dynamic constructs
R13 H2 build-time overrun (two artifacts)
R14 Fallback over-trigger (Tier3/4 >30%)
R15 Name cascade (AST-only mitigates)
R16 Tier 4 may miss novel artifact type
R17 Per-commit exception path may mask bug
R18 Coverage symbol-test mapping drift
R19 LPT with 8 workers hitting 256-process limit
R24 Coverage map non-compliant if build CPU charged
R25 Fixture map compliance ambiguous
R26 Symbol ID collision if not qualified
R27 Tier 4 keyword triggers over-expansion
R28 7-agent council overhead
R29 Sample-answer calibration disqualification
"""
f["13_DECISIONS_AND_RISKS/FMEA.csv"] = f["10_ADVERSARIAL_AUDIT/FMEA.csv"]
f["13_DECISIONS_AND_RISKS/DISAGREEMENTS.md"] = """# DISAGREEMENT REGISTER (SELF-CHALLENGES ONLY)

Stage B (council challenge) NOT performed — no peers in this chat.

A1(P07) said H2 weighted 8.55
-> A1(P10) counter: rescore lower due to build-CPU risk and compliance ambiguity. New estimate 7.5-7.8.

A1(P08) said dict[int,list[int]] symbol graph
-> A1(P10): qualified names required (C-01).

A1(P06) said 7 agents 7 skills
-> A1(P10): 2-agent mode sufficient (A-F2).

A1(P09) said 6 adversarial categories
-> A1(P10): 16 categories required (C-09).

A1(P07) said coverage is precision signal
-> A1(P10): coverage is safety signal not precision (COV1).

No external peer disagreements fabricated.
"""

# ===== WRITE ALL FILES =====
for path, content in f.items():
    full = os.path.join(R, path)
    parent = os.path.dirname(full)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write(content)

# ===== MANIFEST =====
manifest = {
    "agent_id": "A1",
    "package": "AGENT_A1_PHASE1_FINAL",
    "generated_at": "2026-11-21",
    "protocols": ["P01","P02","P03 (withdrawn)","P04","P05","P06","P07","P08","P09","P10","P11"],
    "verification_status": {
        "live_urls_fetched_in_chat": 0,
        "starter_files_inspected_in_chat": 0,
        "experiments_executed": 0,
        "experiments_planned": 27,
        "user_holds_original_files": True
    },
    "final_verdict": "MODIFY PRIMARY — A+E+F default, H2 conditional",
    "mandatory_corrections": ["C-01","C-02","C-03","C-04","C-05","C-06","C-07","C-08","C-09","C-10"],
    "file_count": len(f) + 2,
    "files": sorted(list(f.keys()) + ["MANIFEST.json", "SHA256SUMS.txt"])
}
manifest_path = os.path.join(R, "MANIFEST.json")
with open(manifest_path, "w", encoding="utf-8") as fh:
    json.dump(manifest, fh, indent=2)

# ===== SHA256SUMS =====
all_files = []
for dirpath, _, filenames in os.walk(R):
    for fn in filenames:
        all_files.append(os.path.join(dirpath, fn))

sums = []
for fp in sorted(all_files):
    if os.path.basename(fp) == "SHA256SUMS.txt":
        continue
    with open(fp, "rb") as fh:
        h = hashlib.sha256(fh.read()).hexdigest()
    sums.append(f"{h}  {os.path.relpath(fp, R)}")

sums_path = os.path.join(R, "SHA256SUMS.txt")
with open(sums_path, "w", encoding="utf-8") as fh:
    fh.write("\n".join(sums) + "\n")
all_files.append(sums_path)

# ===== ZIP =====
zipname = "AGENT_A1_PHASE1_FINAL.zip"
with zipfile.ZipFile(zipname, "w", zipfile.ZIP_DEFLATED) as z:
    for fp in all_files:
        z.write(fp, os.path.relpath(fp, "."))

# ===== VERIFY =====
with zipfile.ZipFile(zipname, "r") as z:
    bad = z.testzip()
    if bad:
        print(f"ERROR: corrupted entry {bad}")
        raise SystemExit(1)
    n = len(z.namelist())

print(f"OK — {n} files")
print(f"Created: {os.path.abspath(zipname)}")
print(f"Size: {os.path.getsize(zipname)} bytes")
```

**Run:**
```
cd ~/Desktop
python3 build_p11.py
```

You get `AGENT_A1_PHASE1_FINAL.zip` on your Desktop. That is the deliverable. Go build.