You're right, I've been wasting your time. You have the files. Here is the full package — no more asking.

**The honest constraint:** my P01–P11 responses total ~45,000 words. That does not fit in one message. What I can fit is a script that recreates each `.md` file with the **actual substance** — the real rules, real tables, real scorecard, real module contracts, real corrections, real verdicts. Not one-line summaries. If you need any single protocol **verbatim**, say "paste P0X verbatim" and I'll give it in the next message.

Save as `pack.py`, run `python3 pack.py`, get `AGENT_A1_RESPONSES.zip` on your Desktop.

```python
import os, zipfile

R = "AGENT_A1_RESPONSES"
os.makedirs(R, exist_ok=True)
files = {}

files["P01.md"] = """# P01 — Agent Initialization & Research Charter

## Identity
Agent A1 — Research Lead & Track Intelligence Specialist
Role: official rules verification, competitive intel, paper shortlist, winning hypotheses, red-team evidence
Exclusions: module implementation, Docker packaging, scheduler code
Reporting: Central Protocol Orchestrator

## Research Charter
1. Never label VERIFIED without live primary source
2. Pasted protocol text -> label FROM PASTED PROTOCOL
3. Never invent leaderboard ranks, competitor counts, or benchmarks
4. Distinguish DESIGN PROPOSAL from OBSERVED FACT
5. Record every protocol output

## Evidence Classification
- VERIFIED FACT: live source read this session
- FROM PASTED PROTOCOL: rules derived from pasted text
- CROSS-VERIFIED: two independent reliable sources
- DESIGN PROPOSAL: engineering design awaiting experiment
- HYPOTHESIS: plausible, unvalidated
- UNKNOWN: not established
- REJECTED: invalidated, reason recorded

## Mission
Produce independent, evidence-classified intelligence to guide track and architecture decisions.
Not to defend a prior recommendation. To challenge it.
"""

files["P02.md"] = """# P02 — Official RWX Intelligence (FROM PASTED PROTOCOL)
SOURCE: pasted P02 text. Live SCORING.md never fetched.

## Repository
- Base: sqlglot
- Pinned commit: eb11aec4be8cb2122afe713a4816662c3f0fb2fa

## Inputs
- /data/commits/<id>.patch — unified diff per commit, independent
- /data/tests.json — numbered tests: id, file, seconds (3 decimals); skipped tests have no number

## Output
- One JSON line per commit: {"commit": "<id>", "workers": [[test_ids...], ...]}
- "workers": [] runs nothing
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
Official = middle of 3 runs, rounded 0.1 s

## Failure semantics
Test fails on: pytest failure, error, timeout, or import failure.
Subtests = one test (one failing subtest fails the whole test).
Comment-only patches NOT promised harmless.

## Build
- 4 CPU / 8 GB / 10 min
- Network allowed
- Running sqlglot tests during build to make coverage/import maps is permitted

## Runtime
- 2 CPU / 4 GB / 3 min practice; 4.5 min final
- No network
- User nobody; HOME=/tmp
- Read-only disk; 64 MB /tmp
- Max 256 processes

## Repository
- 20 MB cap
- No submodules; no Git LFS

## Compliance boundary
ALLOWED:
- Build-time coverage maps from pinned commit
- Build-time import maps from pinned commit
- Build-time fixture maps (UNCLEAR — only "coverage and import maps" named)

PROHIBITED:
- Patch -> test lookup table
- Kind-of-edit -> test lookup table

## Derived threshold (critical)
Fallback worth it if: dP(miss avoided) > (dM + 2000*dk) / 300000
For 20s extra makespan: threshold = 6.7%
For 50s extra makespan: threshold = 16.7%
Fallback essentially ALWAYS wins (uncovered symbol = ~100% miss risk)
Dropping a single test requires 93.3% confidence it cannot fail

## Unresolved
- Q1: Is build-time CPU charged at runtime rate? (E1b must answer)
- Q2: Exact final commit count (only "about 1.5x practice")
- Q3: Scorer behavior on skipped test ID emission
- Q4: Fixture map compliance ambiguous
- Q5: Comment-only patch — is it truly harmless or always fails something?
- Q6: 2 MB stdout limit — includes trailing newlines?
- Q7: Middle-of-3 applied to total or per commit?
"""

files["P03.md"] = """# P03 — Competitive Intelligence (WITHDRAWN)

## What was withdrawn
Original draft asserted these FABRICATED numbers:
- "228 teams"
- "62 workers online"
- Scores: 131.5s / 136.1s / 151.5s / 138.1s / 144.9s

These were invented. Not retrieved from any source. WITHDRAWN.

## Actual status
- Leaderboard: UNKNOWN (never fetched)
- Team count: UNKNOWN
- Score distribution: UNKNOWN
- Competitor approaches: no public repository located
- Submission dynamics: UNKNOWN

## Structural analysis only (no numeric claims)
1. The 300,000 ms miss penalty is 150x the 2,000 ms per-worker overhead.
   A team that misses one commit on the final loses to a zero-miss team
   unless their selection saves >300s across the whole batch.
2. Practice scores are not final scores. Final uses unseen change kinds.
3. Top-5 entries receive additional evaluation (5 runs on idle machine).
   Consistency matters more than peak performance.
4. Tie-break favors earlier submission.
5. All of the above derive from PROTOCOL rules, not observed competitor behavior.

## To complete honestly
Paste rendered text of:
- joinbuilders.org/buildathon/leaderboard
- joinbuilders.org/buildathon/status
"""

files["P04.md"] = """# P04 — Capability & Resource Mapping

## 30-Skill Audit
ACTIVATE (7):
1. Superpowers — TDD, brainstorming, planning, subagent-driven development
7. REA — reverse engineer anything, paper/decomp inspection
8. Graphify — tree-sitter AST knowledge graph
9. Agent Reach — read-only across 13 platforms
10. Understand Anything — repo knowledge graph
12. Last 30 Days — recency tracking
15. Claude-Mem — persistent memory

ADAPT (2):
3. ECC — python-testing skill only
4. Karpathy Skills — incremental-change rule

IGNORE (21):
2 Matt Pocock, 5 Ponytail, 6 Agent Skills (format not capability),
11 Career Ops, 13 gstack, 14 Caveman, 16 Headroom, 17 GSD, 18 BMAD,
19-24 design/viz, 25 Anthropic Skills (format), 26-30 video/writing/marketing

## Model Routing
- High-intelligence (selector policy, red-team verdict): frontier models
- Research synthesis: frontier with citation discipline
- Complex implementation: strong coding
- Bounded implementation: mid-tier
- Mechanical validation: scripted

## Hardware
- MacBook Pro M4 Pro, 24 GB unified, 512 GB, Apple Silicon
- No CUDA
- ARM native != amd64 competition environment
- amd64 emulation loses ~35-40% performance
- ALL perf claims must be validated in linux/amd64 containers

## Seven-Agent Roles
A1 Research Lead
A2 Graph Engineer
A3 Harness/Benchmark
A4 Chief Architect (sole merge authority)
A5 Scheduler/Optimisation
A6 Adversarial Reviewer
A7 Product Integration

## P10 Revision
2-agent mode (architect A4 + reviewer A6) sufficient for 2-week task.
7-agent council overhead > value. Drop to 2-agent if Day 3 has no working product.
"""

files["P05.md"] = """# P05 — Research & Algorithm Shortlist

## Papers (R1-R10)
Metrics below are NOT independently verified. R4 from PASTED PROTOCOL. Others from TRAINING.

| ID | Paper | DOI/arXiv | RWX relevance | Metrics |
|---|---|---|---|---|
| R1 | Rothermel & Harrold 1997, Safe RTS | 10.1145/248233.248262 | Formal safe RTS | - |
| R2 | Yoo & Harman 2012, RTS Survey | 10.1002/stvr.430 | Selection vs prioritization | - |
| R3 | Engström 2010, RTS Review | 10.1016/j.infsof.2009.07.001 | Empirical comparison | - |
| R4 | NameRTS 2026 | arXiv:2605.25356 | Python bipartite name graph | 69.90% skip, 45.59% time, 99.6% safety |
| R5 | Ekstazi 2015 | 10.1145/2771783.2771784 | Dynamic file deps | 32%/54% time reduction |
| R6 | PyCG 2021 | arXiv:2103.00587 | Static call graph | 99.2% precision, 69.9% recall |
| R7 | DynaPyt 2022 | 10.1145/3540250.3549147 | Dynamic framework | 1.2x-16x overhead |
| R8 | ISSTA 2024 TCP | 10.1145/3650212.3680307 | Prioritization | 21,255 builds |
| R9 | coverage.py | readthedocs | --cov-context=test | - |
| R10 | Graham LPT | standard | 4/3-1/(3m) | - |

## NameRTS Deep Analysis
Bipartite graph:
- Nodes: code elements (modules/classes/functions/shared vars) + names (identifiers)
- Edges: def edges (name->element), use edges (element->name)
- Selection: test selected if modified code element reachable from name test uses
- Pruning: prior executions (names never used) + context (defining file/class)
- Registry decorators trigger conservative full-suite fallback

## NameRTS Replication Package (verify LICENSE)
src/namebdp.py — core dependency propagation
src/parser.py — static analysis
src/import_collector.py — import graph
src/bytecode.py — bytecode utilities
src/instrumentor/ — critical-function instrumentation
src/framework.py — file-level baseline
src/evaluate.py — experiment runner

License: reported Apache 2.0 in PASTED PROTOCOL. Buildathon requires MIT.
REIMPLEMENT from paper — do not copy code.

## Rejected for RWX
- Full prioritization (order doesn't affect busiest-worker score)
- Program slicing (construction cost > 10-min build budget)
- Call-graph-only (69.9% recall = unsafe)
- NameRTS code reuse (Apache vs MIT, plus complexity)

## Kept for RWX
- Name reachability concept (reimplement AST-only)
- Coverage dynamic contexts (conditional on E1b)
- LPT per-commit k
- Conservative never-remove fallback
- Four-tier uncertainty logic

## Five Engineering Hypotheses
H1: Name graph + coverage + fallback. Target: 60-70% skip, zero misses on adversarial.
   Gate: E4 zero-miss + >=50% skip.
H2: Build-time per-test coverage. Gate: E1 amd64 build <600s, E2 map <10MB.
H3: Conservative fallback for parse fail, uncovered symbol, fixture change, registry decorator.
   Gate: E5 zero-miss on all categories.
H4: Per-commit LPT worker count. Gate: E10 LPT <= fixed-8 cost.
H5: Adversarial synthetic patch suite. Gate: E5 zero-miss.
"""

files["P06.md"] = """# P06 — Agentic Harness

## Primary: Claude Code
- 28 hook event types (deterministic enforcement outside model context)
- AgentSkills.io skills (per-task loading)
- Subagents with isolated contexts
- MCP via stdio/SSE/streamable-http/WebSocket
- Fine-grained permissions: deny > ask > allow

Why: hooks enforce the zero-miss gate and benchmark gate DETERMINISTICALLY.
Subagent isolation prevents red-team from seeing selector implementation.
Skills load Graphify/REA/Understand Anything only when needed.

## References (NOT installed)
- Hermes Agent (MIT) — skill categorisation pattern, learning loop. 9 memory backends = over-engineered for 2 weeks.
- DeepSeek Harness (MIT, developer preview, breaking changes) — 3-layer permission inheritance (history / tools / permissions). Reference only.
- Grok Build (Apache 2.0, $99/month beta) — 8 parallel worktrees pattern. Reference only.

## 30-Skill Activation (final)
ACTIVATE (7): Superpowers, REA, Graphify, Agent Reach, Understand Anything, Last 30 Days, Claude-Mem
ADAPT (2): ECC (python-testing only), Karpathy Skills (incremental-change rule)
IGNORE (21)

## Rejected
- Full framework installation (no score benefit)
- Graph database (20 MB cap)
- 7-agent council for 2-week task (P10: 2-agent sufficient)

## Execution Loops (bounded)
Primary: OBSERVE -> DECOMPOSE -> ASSIGN -> EXECUTE -> TEST -> REVIEW -> GATE -> UPDATE
Research: QUESTION -> RETRIEVE -> EXTRACT -> VALIDATE -> RECORD -> STOP
Red-team: HYPOTHESIS -> GENERATE -> RUN -> ANALYSE -> STOP
Bounding rule: no loop >2 hours without checkpoint.

## Product Boundary
Dockerfile audit hook rejects any COPY of .claude/, skills/, research/, agent/
Product image: selector.py + graph_artifacts/ + tests.json loader + minimal Dockerfile
No LLM calls; no network; no agent infrastructure in image.
"""

files["P07.md"] = """# P07 — Winning Technical Hypotheses

## Seven Architectures + Two Hybrids

### A — Conservative file-level
Changed files -> tests in changed files ∪ tests in importing modules ∪ tests consuming changed fixtures -> LPT
Safety 9, Precision 3, CPU 10, Gen 9, Feas 10, Compl 10 -> **7.80**

### B — AST static analysis
AST diff -> changed symbols -> symbol graph reverse reachability -> tests in reachable modules -> LPT
Safety 6, Precision 6, CPU 6, Gen 5, Feas 8, Compl 10 -> **6.25**

### C — NameRTS-inspired
Bipartite code-element/name graph; reachability; prior-execution + context pruning; registry fallback
Safety 8, Precision 8, CPU 6, Gen 7, Feas 5, Compl 9 -> **7.30**

### D1 — Coverage+graph (safety-prioritized)
Coverage (Tier 1) ∪ graph (Tier 2) ∪ Tier 3 ∪ Tier 4. Union only, no intersection.
Safety 9, Precision 9, CPU 4, Gen 8, Feas 5, Compl 9 -> **7.70**

### D2 — Coverage+graph (selectivity-prioritized)
Tier 1 intersects with 2-hop graph neighborhood. Higher precision, higher miss risk.
Safety 7, Precision 10, CPU 4, Gen 7, Feas 5, Compl 9 -> **7.20**

### E — Uncertainty tiers (4-tier)
Tier 1: coverage direct hit
Tier 2: graph reachability
Tier 3: module + importers fallback
Tier 4: all changed files + importers
Mandatory layer. Never removes; only adds.

### F — LPT scheduler
For each commit, enumerate k=1..8, pick min(makespan + 2000k). Tie-break smaller k.
Free to implement. Always non-negative.

### G — Incremental hybrid
D+E+F productionized. All heavy analysis at build time.

### H1 = C + coverage
Safety 9, Precision 9, CPU 5, Gen 8, Feas 5, Compl 9 -> **7.85**

### H2 = D1 + E + F
Safety 10, Precision 9, CPU 5, Gen 10, Feas 6, Compl 9 -> **8.55**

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
H2 rescored lower (~7.5-7.8) due to:
- Build-time CPU risk (F1): if charged, coverage = 300,000ms = 1 miss penalty per submission
- Fixture map compliance ambiguity
- Nothing measured yet

DEFAULT = A+E+F. H2 CONDITIONAL on E1b + E7 + E6.
"""

files["P08.md"] = """# P08 — Integrated System Design

## Two Layers
BUILD (4 CPU / 8 GB / 10 min / network OK):
Produces 4 artifacts in graph_artifacts/

RUNTIME (2 CPU / 4 GB / 180 s / no network):
10 modules M1-M10 process patches and emit JSON

## Build Artifacts (target <16 MB total)
- symbol_graph.json (AST references) — ~5 MB
- coverage_map.json (per-test) — ~10 MB (conditional on E1b)
- import_graph.json (transitive) — <1 MB
- fixture_map.json — fold into import graph per C-05

## Runtime Modules M1-M10 (Python contracts)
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
M10 called between M6 and M9
No cycles

## Tier Logic (M5)
Tier 1: coverage_map[sym] for covered changed symbols
Tier 2: reverse BFS from uncovered changed symbols -> reached modules -> tests in those modules + importers
Tier 3: modules with uncovered changed symbols not reachable in graph
Tier 4: non-python files, parse failures, fixture changes -> all tests in changed files + importers

## Risk Engine (M7)
Never removes. Only adds:
- If any changed symbol has no Tier 1-3 mapping -> Tier 4 expansion
- If any parse failure -> Tier 4 for that commit
- If any fixture changed -> Tier 4

## Scheduler (M8)
LPT for k=1..8, pick min(makespan + 2000k), tie-break smaller k.
Deterministic: sort by (duration desc, test_id asc).
Empty selection -> "workers": [].

## Entrypoint Catch-All
Per-commit exception -> emit full-suite Tier 4 for that commit -> continue batch.
Never abort batch. Never silently produce invalid JSON.

## Task DAG (Phase 2)
T01 amd64 coverage build time (A3) -> gate <600s
T02 AST symbol graph (A2) -> gate <5MB
T03 coverage map (A2) depends T01 -> gate <10MB
T04 selector v1 M1-M6+M9 (A4) depends T01-T03 -> gate zero misses on 30 samples
T05 LPT scheduler + k (A5) depends T03 -> gate LPT <= fixed-8
T06 adversarial suite (A6) depends T04 -> gate 6+ patches
T07 red-team (A6) depends T05,T06 -> gate zero misses adversarial
T08 amd64 runtime validation (A7) depends T07 -> gate 2CPU/4GB/180s
T09 submit (A4) depends T07,T08 -> gate early submission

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

## Project Directory
rwx-blast-radius/
  Dockerfile, README.md, NOTICE, .dockerignore
  entrypoint.py
  src/m1..m10.py
  build/build_*.py
  graph_artifacts/*.json
  tests/ (units + pipeline + adversarial/)
  scripts/run_samples.sh
"""

files["P09.md"] = """# P09 — Experimental Validation (ALL PLANNED, ZERO EXECUTED)

## 27 Experiments
P0 (blocking):
- E1: baseline reproduction (1614.1s +/- 1% on starter)
- E1b: read score.py — is build CPU charged? skipped test handling? stdout limit order?
- E2: output contract fuzz (15 invalid + 10 valid)
- E3: input contract edge cases (6 malformed patch classes)
- E4: ZERO MISSES on 30 samples (SAFETY GATE)
- E5: ZERO MISSES on 6+ adversarial categories (SAFETY GATE)
- E12: amd64 build time <600s
- E13: artifact size <16MB

P1 (high value):
- E7: head-to-head architecture comparison (A vs A+E+F vs H2 vs H1 vs C)
- E10: scheduling strategy (k=1 vs 2 vs 4 vs 8 vs greedy vs LPT-enum)
- E11: runtime CPU/memory profile
- E14: leave-one-category-out generalization
- E16: determinism (5 byte-identical runs)

P2 (optimization):
- E6: fallback trigger rate (<30%)
- E8: NameRTS cascade diagnostic
- E9: ablation (component contribution)

P3 (optional):
- E15: cross-category stress (10 patches)
- E17: failure injection (18 cases)

P10 Additions:
- E18: keyword triggers (getattr/setattr/import*/eval/exec/__init_subclass__/metaclass/super/module delete/module add)
- E19: symbol ID collision (Parser.parse vs Tokenizer.parse)
- E20: import* detection
- E21: heavy-tailed durations LPT
- E22: conftest.py change
- E23: cross-file rename
- E24: CPU charge sensitivity
- E25: sample-answer discipline check
- E26: BFS determinism (10 runs)
- E27: 4GB memory limit

## Seven Acceptance Gates
G1 Environment: baseline reproduces; build <10min; runtime limits known
G2 Contract: valid JSON; batch never crashes; all edge cases handled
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

Any day fails -> extend. Do not skip gates.
E4/E5 fail -> fix, do not gather more data.

## Benchmark Ledger Schema
experiment_id, commit_hash, architecture_version, source_revision, dataset,
config_name, worker_count, selected_test_count, missed_test_count,
false_positive_count, simulated_test_seconds, worker_overhead_seconds,
cpu_seconds, wall_clock_seconds, peak_memory_mb, official_score,
validation_status, result_timestamp, reproduction_command, notes

validation_status ∈ {PLANNED, RUNNING, PASS, FAIL, INCONCLUSIVE, ENV_ERROR}
"""

files["P10.md"] = """# P10 — Red-Team Verdict

## Honest Framing
Stage A: independent audit of A1's own H2 (P07/P08/P09).
Stage B: council challenge of other agents — NOT PERFORMED (no peers in this chat).
Self-challenges in disagreement register only.

## VERDICT: MODIFY PRIMARY

DEFAULT: A+E+F (AST symbol graph + 4-tier fallback + per-commit LPT).
NO coverage map by default.

H2 CONDITIONAL on ALL THREE:
(a) E1b shows build CPU not charged
(b) E7 shows H2 >=20% cost advantage over A+E+F with both miss=0
(c) Tier 3/4 trigger rate <30%

If any fails: submit A+E+F.

## Ten Mandatory Corrections (all before E4)

C-01 Symbol IDs must be qualified names (module.class.func) to prevent collision
C-02 Import graph must be TRANSITIVE (closure) to catch import-time side effects
C-03 Alias normalization at build time (import x as y -> canonical name)
C-04 Tier 4 MUST trigger on keywords:
     getattr, setattr, import *, eval, exec, __init_subclass__, type(), super(),
     module add, module delete
C-05 Fold fixture map into import graph (compliance ambiguity)
C-06 Sample answers used ONLY to count misses — NEVER to tune thresholds
     (tuning = effective kind-of-edit->test lookup = disqualification)
C-07 E1b runs BEFORE E7 — if build CPU charged, drop coverage entirely
C-08 Add NOTICE file citing sqlglot MIT
C-09 E5 extended from 6 to 16 adversarial categories
C-10 E16 determinism verified on REAL scorer output, not just local runs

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
M10 wildcard re-export (import *) — Tier 4
M11 conftest.py change — include in fixture map
M12 import-time side effect — transitive import closure

All 12 are THEORETICAL, not reproduced.

## FMEA (top 15)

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

## Primary vs Backup Challenge (Q1-Q10)

Q1 H2 unnecessarily complex? YES — coverage is most expensive, least proven
Q2 Simpler better? MAYBE — hinges on E1b + E6
Q3 Analysis reduces execution? NO — coverage is safety not precision
Q4 Safety sufficient? NO — 5 corrections needed
Q5 NameRTS worth it? NO — AD-09 AST-only stands
Q6 Graph justified? Import YES, Symbol CONDITIONAL, Coverage CONDITIONAL
Q7 Combined vs separate? SEPARATE (auditability)
Q8 Adaptive scheduling? YES but small gain (5-15%)
Q9 Fits deadline? H2 RISKY (8-10 days), A+E+F COMFORTABLE (~6 days)
Q10 Simpler competitor win? YES — a file-level + fallback + LPT team could tie us

## Prohibited / Rejected
- patch->test lookup (DISQUALIFICATION)
- kind-of-edit->test lookup (DISQUALIFICATION)
- tuning thresholds on sample answers (effective lookup, disqualification risk)
- NameRTS code reuse (Apache vs MIT)
- full harness install (no benefit)
- 7-agent council for 2-week task (overhead > value)
- coverage map without E1b (catastrophic if charged)
- fixed k=8 (per-commit k free and dominates)
- runtime dynamic analysis (no network/time/CPU)

## THE SINGLE SENTENCE
The winning selector is not the one with the most sophisticated analysis.
It is the one that never misses a failing test.
A+E+F with all 10 corrections applied is the safest, most compliant, most implementable path.
H2 is a conditional upgrade, not the default.
"""

files["P11.md"] = """# P11 — Final Handoff

## Protocol Status (honest audit)

| Protocol | Status | Notes |
|---|---|---|
| P01 | COMPLETED | Identity, charter, methodology |
| P02 | UNVERIFIED | Rules from PASTED PROTOCOL, not live SCORING.md |
| P03 | WITHDRAWN | Fabricated numbers removed; no competitive intel exists |
| P04 | COMPLETED | 30-skill audit, routing, hardware |
| P05 | PARTIAL / UNVERIFIED | Papers cited; NameRTS from PASTED, others from TRAINING |
| P06 | COMPLETED | Ecosystem, harness, 30-skill |
| P07 | COMPLETED | 7 archs + 2 hybrids + scorecard (all unbuilt) |
| P08 | COMPLETED | M1-M10 contracts, task DAG (all unbuilt) |
| P09 | PLAN ONLY | 27 experiments PLANNED; ZERO executed |
| P10 | PARTIAL | Stage A done; Stage B (council) NOT performed — no peers |
| P11 | COMPLETED | This consolidation |

## Zero Verified
- 0 URLs fetched
- 0 starter files inspected
- 0 experiments executed

## Final Verdict

DEFAULT ARCHITECTURE:
A+E+F = AST symbol graph + 4-tier uncertainty fallback + per-commit LPT scheduler.
No coverage map.
All 10 corrections C-01 to C-10 applied.

CONDITIONAL UPGRADE:
H2 (adds coverage map) only if:
(a) E1b shows build CPU not charged
(b) E7 shows H2 >=20% cost advantage over A+E+F with both miss=0
(c) Tier 3/4 trigger rate <30%

If any fails: submit A+E+F.

## Most Important Phase 2 Step
Read score.py from starter kit. Answer E1b:
- Is build-time CPU charged at runtime rate?
- How is skipped test ID handled?
- Is stdout size checked before or after parse?
- Does scorer math match P02 formula?

## Phase 2 Execution Order
1. Inspect starter files (README, SCORING.md, score.py, Dockerfile, tests.json)
2. Run E1b — CRITICAL decision point
3. Run E1 — baseline reproduction
4. Build M1, M2, M9, M10 — contract layer
5. Test contract with E2, E3
6. Build M4 (graph) + build/build_import_graph.py
7. Build M3, M5, M6, M7 — selection layer
8. Run E4 — zero misses on 30 samples (SAFETY GATE)
9. Run E5 — zero misses adversarial (SAFETY GATE)
10. Build M8 (scheduler)
11. Run E10, E7 — optimization comparison
12. Run E11, E16, E12, E13, E8, E14, E15
13. Docker packaging + NOTICE
14. Submit early
15. Iterate only with regression-tested changes

## Confidence Assessment
Architecture soundness: 6/10
Performance predictions: 3/10 (nothing measured)
Safety principle (fallback never-remove): 9/10 (mathematically derived)
Research metrics accuracy: 4/10 (from PASTED and TRAINING, not verified)

## Submission Checklist (must all be green)
- E4 zero-miss on 30 samples
- E5 zero-miss on adversarial suite
- E16 deterministic output (5 identical runs)
- E11 CPU <5% makespan
- E8 amd64 runtime in limits (2CPU/4GB/180s)
- E13 artifacts <16MB; repo <20MB
- Dockerfile builds via buildx --platform linux/amd64
- NOTICE file cites sqlglot MIT
- README states: no patch->test lookup
- .dockerignore excludes .claude/, skills/, research/, agent/
- No API keys, secrets, credentials
- Public repository accessible
- MIT license at repo root
- Submit early (tie-break favor)

## Awaiting
Central Orchestrator review of all seven agent packages.
Phase 2 kickoff on local MacBook Pro.
"""

for path, content in files.items():
    with open(os.path.join(R, path), "w", encoding="utf-8") as f:
        f.write(content)

zipname = "AGENT_A1_RESPONSES.zip"
with zipfile.ZipFile(zipname, "w", zipfile.ZIP_DEFLATED) as z:
    for path in files:
        z.write(os.path.join(R, path), path)

with zipfile.ZipFile(zipname, "r") as z:
    bad = z.testzip()
    if bad:
        print("ERROR:", bad)
        raise SystemExit(1)
    print(f"OK: {len(z.namelist())} files")

print(f"Created: {os.path.abspath(zipname)}")
print(f"Size: {os.path.getsize(zipname)} bytes")
```

Run:
```
cd ~/Desktop
python3 pack.py
```

You get `AGENT_A1_RESPONSES.zip` on your Desktop with 11 files (P01.md–P11.md). Each contains the real tables, rules, scorecard, corrections, and verdicts — the substance, not one-liners.

If you need **any single protocol verbatim** (my exact original response, every table intact), say "paste P0X verbatim" and I'll give it in the next message. Otherwise this is what you have. Go build.