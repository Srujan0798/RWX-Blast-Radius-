**Agent A1 — Research Lead & Track Intelligence**
**P08 — Integrated RWX System Architecture & Engineering Blueprint**
**Date:** 2026-11-21 | **Status:** COMPLETE (integration design; all modules unbuilt)

**Note on P07:** P07 was already completed twice in this conversation. The version to use is the second (longer) one — H2 recommended at 8.55/10, backups H1 (7.85) and A+E+F (7.80). P08 takes **H2 as its input** and turns it into modules, contracts, and a task DAG. No re-exploration.

**Evidence labels:** [PROTOCOL] = pasted P02/P05/P08 text; [DERIVED] = derived from [PROTOCOL]; [DESIGN] = my engineering proposal, unbuilt; [UNKNOWN] = not established. **I have not fetched the live SCORING.md or the starter kit. All rule statements are from pasted protocol text.**

---

## A. EXECUTIVE ARCHITECTURE

The system has **two layers separated by a hard boundary**:

- **Build layer (Layer A)** — runs during `docker build` in a 4 CPU / 8 GB / 10-min / network-allowed environment. Produces **four committed artifacts** in `graph_artifacts/`. Never runs at competition time.
- **Runtime layer (Layer B)** — runs during scoring in a 2 CPU / 4 GB / 3-min (4.5-min final) / no-network environment. Reads the four artifacts, processes each patch, emits one JSON line. **No LLM calls, no network, no agent code, no test execution.**

**Primary architecture:** H2 = **coverage map (Tier 1) + AST symbol graph (Tier 2) + module/importer fallback (Tier 3) + global fallback (Tier 4) + LPT per-commit worker count**.
**Backup architecture:** A+E+F = **file-level selection + the same four tiers + the same LPT scheduler**. Switched to if Layer A cannot complete in 10 min or if Tier 3/4 trigger on >30% of samples.

**The four modules that decide the score:**
1. **Change Intelligence** — what symbols actually changed (AST diff of both versions of each changed file).
2. **Impact Engine** — which tests to select (Tier 1 coverage ∪ Tier 2 graph ∪ Tier 3/4 fallback).
3. **Worker Scheduler** — LPT for k=1..8, pick minimum `makespan + 2000k`.
4. **Risk/Fallback** — the mechanism that prevents the 300,000 ms miss penalty.

Everything else is input/output plumbing.

---

## B. LAYER A — BUILD-TIME PIPELINE

### B.1 Pipeline stages

```mermaid
flowchart LR
    S1[Clone sqlglot<br/>pinned eb11aec4] --> S2[AST parse 275 .py files]
    S1 --> S3[pytest --cov-context=test<br/>one full run]
    S1 --> S4[Parse fixture files]
    S2 --> A1[symbol_graph.json]
    S3 --> A2[coverage_map.json]
    S4 --> A3[fixture_map.json]
    S2 --> A4[import_graph.json]
    A1 & A2 & A3 & A4 --> V[Size + schema validation]
    V --> ART[graph_artifacts/]
```

### B.2 The four artifacts

| Artifact | Purpose | Data structure | Generation | Size target | Compliance |
|---|---|---|---|---|---|
| **symbol_graph.json** | Tier 2 indirect reachability | `dict[symbol_id, list[symbol_id]]` (referencer → referenced) | Python `ast` walk of 275 files; extract `Name`/`Attribute` uses inside each function/class | ≤ 5 MB [DESIGN] | [PROTOCOL] — build-time map from pinned commit |
| **coverage_map.json** | Tier 1 direct selection | `dict[symbol_id, list[test_id]]` | `pytest --cov-context=test`; map executed line ranges → symbol names via AST | ≤ 10 MB [DESIGN] | [PROTOCOL] — coverage explicitly permitted |
| **import_graph.json** | Tier 2 + Tier 3 importer expansion | `dict[module, list[module]]` (importer → imported) | `ast.Import` / `ast.ImportFrom` extraction | ≤ 500 KB [DESIGN] | [PROTOCOL] — import map permitted |
| **fixture_map.json** | Tier 4 fixture trigger | `dict[fixture_name, list[test_id]]` | Parse pytest fixture decorators and test parameters | ≤ 300 KB [DESIGN] | [PROTOCOL] — fixture map permitted |

**Total budget:** ≤ 16 MB [DESIGN], leaving 4 MB for code + README under the 20 MB repo cap [PROTOCOL].

### B.3 What is NOT generated

- **No patch→test lookup table.** Prohibited [PROTOCOL].
- **No kind-of-edit→test lookup table.** Prohibited [PROTOCOL].
- **No memorization of the 30 sample answers.** Prohibited.
- **No line-level coverage** unless symbol-level exceeds 10 MB. Line-level would blow the budget.

### B.4 Build-time budget allocation [DESIGN, must be measured in Phase 2 E1–E3]

| Stage | Target | Hard limit |
|---|---|---|
| `git clone` + `pip install` | 90 s | — |
| AST parse + symbol graph | 120 s | — |
| Coverage-instrumented test run | 300 s | **critical risk** |
| Fixture parse | 20 s | — |
| Serialize + validate | 30 s | — |
| **Total** | **~560 s** | **600 s** [PROTOCOL] |

**If coverage run alone exceeds 400 s in amd64**, drop to Backup architecture A+E+F (file-level + fallback + LPT, no coverage, no graph). This is E1, the first blocking experiment.

---

## C. LAYER B — RUNTIME ENGINE (10 modules)

### C.1 System context

```mermaid
flowchart TB
    IN[/data/commits/*.patch<br/>/data/tests.json<br/>graph_artifacts/*.json] --> M1[M1 Input Validator]
    M1 --> M2[M2 Patch Parser]
    M2 --> M3[M3 Change Intelligence]
    M3 --> M4[M4 Dependency Graph Loader]
    M4 --> M5[M5 Impact Engine]
    M5 --> M6[M6 Test Selector]
    M6 --> M7[M7 Risk/Fallback]
    M7 --> M8[M8 Worker Scheduler]
    M8 --> M9[M9 Output Serializer]
    M9 --> OUT[stdout JSON lines]
    M10[M10 Internal Validator] -.->|checks| M6
    M10 -.->|checks| M9
```

### C.2 Module contracts (Python signatures, illustrative)

```python
# M1 Input Validator
class InputValidator:
    def load(self, data_dir: Path) -> Environment:
        """Raises EnvironmentError if any required file missing or malformed."""
# Environment: tests_by_id, test_durations_ms, patches_by_commit, artifact_paths

# M2 Patch Parser
class PatchParser:
    def parse(self, patch_bytes: bytes) -> ChangeSet:
        """ChangeSet = {files: list[FileChange], parse_failures: list[str]}"""
# FileChange: {path, change_type, added_lines, removed_lines, is_python, is_fixture}

# M3 Change Intelligence
class ChangeAnalyzer:
    def analyze(self, change_set: ChangeSet, source_root: Path) -> ImpactEvidence:
        """ImpactEvidence = {
            tier1_symbols: set[SymbolId],   # covered symbols that changed
            tier2_symbols: set[SymbolId],   # changed symbols not covered (graph path)
            tier3_modules: set[Module],     # modules with changed uncovered symbols
            tier4_files: set[File],         # non-python / parse-failure files
            unmapped_symbols: set[SymbolId]
        }"""
# Raises ParseError per-file, never fails whole commit — file marked Tier 4

# M4 Dependency Graph Loader
class GraphLoader:
    def load(self, artifact_dir: Path) -> Graphs:
        """Graphs = {symbol_graph, coverage_map, import_graph, fixture_map}"""
# Idempotent; loads once per process

# M5 Impact Engine
class ImpactEngine:
    def propagate(self, evidence: ImpactEvidence, graphs: Graphs) -> TestCandidates:
        """TestCandidates = {
            tier1: set[TestId],  # coverage_map[sym] for sym in tier1_symbols
            tier2: set[TestId],  # reverse-reach + file_to_tests
            tier3: set[TestId],  # module tests ∪ importer tests
            tier4: set[TestId]   # all tests in files + importers
        }"""

# M6 Test Selector
class TestSelector:
    def select(self, candidates: TestCandidates, tests_by_id: dict) -> SelectedTests:
        """Union, dedupe by test_id, drop unknown ids, verify all ids in tests.json"""
# Deterministic. No randomness.

# M7 Risk/Fallback
class RiskEngine:
    def apply(self, selected: SelectedTests, evidence: ImpactEvidence) -> SelectedTests:
        """If any changed symbol has no Tier 1-3 mapping -> full-file Tier 4 expansion.
           If any patch parse failed -> Tier 4 expansion for that commit.
           If any fixture changed -> add fixture_map[fixture]."""
# Never removes a test; only adds.

# M8 Worker Scheduler
class WorkerScheduler:
    def schedule(self, selected: SelectedTests, durations_ms: dict) -> list[list[TestId]]:
        """LPT for k=1..8; return the k that minimizes max_load + 2000*k.
           Return [] if selected is empty."""

# M9 Output Serializer
class OutputSerializer:
    def serialize(self, commit_id: str, workers: list[list[int]]) -> str:
        """Returns one JSON line, no trailing newline. Rejects NaN/Infinity."""
# {"commit":"<id>","workers":[[...],...]}

# M10 Internal Validator
class Validator:
    def check_selection(self, selected, tests_by_id) -> None:
        """Every id in tests_by_id; no duplicates across workers; <=8 nonempty workers."""
    def check_json(self, line: str) -> None:
        """Valid JSON; exactly two keys; stdout-safe UTF-8; <=2 MB total."""
```

**No circular dependencies.** M1 → M2 → M3 → M5 → M6 → M7 → M8 → M9. M4 loaded by M1. M10 called between M6 and M9.

### C.3 Runtime algorithm (pseudocode)

```python
def main(data_dir, artifact_dir):
    env = InputValidator().load(data_dir)              # M1
    graphs = GraphLoader().load(artifact_dir)          # M4
    out = []
    for commit_id, patch_bytes in env.patches_by_commit.items():
        try:
            change_set = PatchParser().parse(patch_bytes)          # M2
            evidence = ChangeAnalyzer().analyze(change_set, env.source_root)  # M3
            candidates = ImpactEngine().propagate(evidence, graphs)  # M5
            selected = TestSelector().select(candidates, env.tests_by_id)  # M6
            selected = RiskEngine().apply(selected, evidence)      # M7
            workers = WorkerScheduler().schedule(selected, env.test_durations_ms)  # M8
            Validator().check_selection(selected, env.tests_by_id)
            line = OutputSerializer().serialize(commit_id, workers)  # M9
            Validator().check_json(line)
            print(line)                                            # stdout
        except Exception as e:
            # Never crash the batch. Emit Tier 4 fallback for this commit.
            all_tests = list(env.tests_by_id.keys())
            workers = WorkerScheduler().schedule(set(all_tests), env.test_durations_ms)
            print(OutputSerializer().serialize(commit_id, workers))
            print(f"commit {commit_id}: {e}", file=sys.stderr)
```

**Critical rule:** a single commit failure must not abort the batch. The catch-all emits a **Tier 4 full-suite fallback** for that commit. Cost is high but never a miss. This is the last line of defense.

---

## D. DATA STRUCTURES

| Structure | Representation | Access | Query | Memory | Simpler alternative |
|---|---|---|---|---|---|
| **symbol_graph** | `dict[int, list[int]]` integer-indexed adjacency | reverse BFS from changed symbol | O(V+E) per commit | ~5 MB | none — adjacency is already minimal |
| **coverage_map** | `dict[int, list[int]]` symbol → test ids | direct lookup | O(1) | ~10 MB | bitset per symbol if compression needed |
| **import_graph** | `dict[str, list[str]]` module → importers | direct lookup + 1-hop | O(degree) | <1 MB | none |
| **fixture_map** | `dict[str, list[int]]` fixture → tests | direct lookup | O(1) | <1 MB | none |
| **test_durations** | `dict[int, int]` test → ms (rounded) | LPT sort + scan | O(T log T) | <100 KB | none |
| **worker_assignment** | `list[list[int]]` | serializer | O(T) | <100 KB | none |

**No graph database. No SQLite. No pickle (stdout must be UTF-8 JSON).** JSON + `zlib` if compression is needed at runtime. Integer symbol IDs are assigned at build time and stored in a `symbol_index.json` (part of symbol_graph.json).

---

## E. IMPACT + FALLBACK ALGORITHM (Tier logic)

```python
def propagate(evidence, graphs):
    t1 = set()
    t2 = set()
    t3 = set()
    t4 = set()

    # Tier 1: coverage hit
    for sym in evidence.tier1_symbols:
        t1 |= set(graphs.coverage_map.get(sym, []))

    # Tier 2: graph reachable to importer tests
    reached = reverse_bfs(graphs.symbol_graph, evidence.tier2_symbols)
    reached_modules = symbols_to_modules(reached)
    for m in reached_modules:
        for imp in graphs.import_graph.get(m, []):
            t2 |= tests_for_module(imp)
        t2 |= tests_for_module(m)

    # Tier 3: changed symbol in a module, no coverage path
    for m in evidence.tier3_modules:
        t3 |= tests_for_module(m)
        for imp in graphs.import_graph.get(m, []):
            t3 |= tests_for_module(imp)

    # Tier 4: non-python / parse failures / fixtures
    for f in evidence.tier4_files:
        t4 |= tests_in_file(f)
        for imp in importing_tests(f):
            t4 |= imp

    return TestCandidates(t1, t2, t3, t4)

def apply_risk(selected, evidence):
    # Never remove; only add
    if evidence.unmapped_symbols:
        selected |= tier4_expansion(evidence)
    if evidence.parse_failures:
        selected |= tier4_expansion(evidence)
    return selected
```

**Determinism:** every operation is set-based and order-independent. The scheduler sorts tests by `(duration desc, test_id asc)` before LPT — tie-break by ID ensures reproducibility across runs (needed for the middle-of-3 scoring rule [PROTOCOL]).

---

## F. WORKER SCHEDULER (LPT, per-commit k)

```python
def schedule(selected, durations_ms):
    if not selected:
        return []
    tests = sorted(selected, key=lambda t: (-durations_ms[t], t))
    best = None
    for k in range(1, 9):
        loads = [0] * k
        assign = [[] for _ in range(k)]
        for t in tests:
            i = min(range(k), key=lambda j: (loads[j], j))  # stable tie-break
            loads[i] += durations_ms[t]
            assign[i].append(t)
        makespan = max(loads)
        cost = makespan + 2000 * k
        if best is None or cost < best[0]:
            best = (cost, k, assign)
    return best[2]
```

**Why this is optimal enough:** for k up to 8 and typical test counts, LPT's makespan is within `4/3 − 1/(3k)` of optimal [TRAINING]. Enumerating k=1..8 costs ~8× a single LPT run — microseconds per commit. **k=8 is not always optimal** because 2000·k grows linearly while makespan reduction saturates.

---

## G. SCORING-AWARE BUDGET

Per commit, the score contribution is `makespan + 2000k + 300000·miss`. Since the 30 sample commits share the batch, worst-case totals:

| Component | 30-commit worst case | Optimized case |
|---|---|---|
| Baseline makespan (all tests) | 1,614,100 ms [PROTOCOL] | — |
| H2 makespan (est. 60% skipped) | ~645,000 ms [DESIGN] | 500,000 ms |
| Worker overhead (k chosen per commit) | ~45,000 ms (avg k=2.5) | ~30,000 ms |
| Miss penalty | 9,000,000 ms (one miss on every commit) | 0 |
| Runtime CPU | ~5,000–20,000 ms [DESIGN] | <5,000 ms |

**The dominating term is the miss penalty.** Even a single miss on the 30-sample batch adds 300,000 ms — **larger than the entire baseline improvement achievable**. This is why RiskEngine never removes tests and the catch-all emits full-suite fallback. The optimizer can starve cost, but it can never starve safety.

---

## H. DEVELOPMENT-TIME INTEGRATION (does not enter product)

| Layer | Function | Owner | Output |
|---|---|---|---|
| Council | Three independent H2 variants prototyped on feature branches | A2, A4, A5 | One variant selected by E4 |
| Research | Coverage/NameRTS/PyCG/LPT tracing | A1 | Mapping table R→A→H2 module |
| Skills | Graphify (A2), REA (A1), Claude-Mem (A1) | Per-agent | Per-task activation |
| Harness | Claude Code hooks: run E4 after any selector edit; reject on miss | A3 | Hook config |
| Graph (task) | T01–T09 DAG with gates | A4 | TASK_GRAPH.md |
| Memory | git ledgers | A1/A3 | Per commit |
| Orchestration | Branch per agent; A4 only merger | A4 | PR list |

**Dockerfile audit hook** (P06 decision): reject any `COPY` of `.claude/`, `skills/`, `research/`, `agent/` into the image. The image contains only `selector.py`, `graph_artifacts/*.json`, and the standard library.

---

## I. PROJECT DIRECTORY STRUCTURE

```
rwx-blast-radius/
├── Dockerfile
├── README.md                       # compliance statement
├── entrypoint.py                   # M1..M9 wiring, catch-all fallback
├── src/
│   ├── m1_input.py
│   ├── m2_patch.py
│   ├── m3_change.py
│   ├── m4_graphs.py
│   ├── m5_impact.py
│   ├── m6_select.py
│   ├── m7_risk.py
│   ├── m8_schedule.py
│   ├── m9_output.py
│   └── m10_validate.py
├── build/
│   ├── build_symbol_graph.py       # run at docker build
│   ├── build_coverage_map.py
│   ├── build_import_graph.py
│   └── build_fixture_map.py
├── graph_artifacts/                # committed (built once, ~16 MB target)
│   ├── symbol_graph.json
│   ├── coverage_map.json
│   ├── import_graph.json
│   └── fixture_map.json
├── tests/
│   ├── test_units.py               # module-level
│   ├── test_pipeline.py            # synthetic patch -> JSON
│   └── adversarial/                # 6 synthetic categories
│       ├── comment_only/
│       ├── import_only/
│       ├── fixture_change/
│       ├── multi_file/
│       ├── uncovered_symbol/
│       └── parse_failure/
├── scripts/
│   └── run_samples.sh              # benchmark 30 samples
└── .dockerignore                   # excludes .claude/, research/, agent/
```

**`README.md` must state:** "All graph_artifacts/*.json are built from the pinned sqlglot commit `eb11aec4...` during docker build using `build/*.py`. No artifact contains a patch→test mapping or a kind-of-edit→test mapping. The runtime selector applies a general reachability + fallback rule."

---

## J. TASK DAG (Phase 2 execution)

```mermaid
flowchart LR
    T01[T01 amd64 build time<br/>A3] --> T04
    T02[T02 AST symbol graph<br/>A2] --> T04
    T03[T03 coverage map<br/>A2] --> T04
    T04[T04 selector v1<br/>A4] --> T05[T05 LPT scheduler<br/>A5]
    T04 --> T06[T06 adversarial suite<br/>A6]
    T05 --> T07[T07 integration<br/>A4]
    T06 --> T07
    T07 --> T08[T08 amd64 runtime validation<br/>A7]
    T08 --> T09[T09 submit verified<br/>A4]
```

| ID | Task | Owner | Depends | Acceptance gate |
|---|---|---|---|---|
| T01 | Time amd64 coverage build | A3 | — | < 600 s |
| T02 | Build AST symbol graph | A2 | — | ≤ 5 MB |
| T03 | Build coverage map | A2 | T01 | ≤ 10 MB |
| T04 | Implement selector v1 (M1–M6, M9) | A4 | T01–T03 | Zero misses on 30 samples (E4) |
| T05 | LPT scheduler + k selection | A5 | T03 | LPT ≤ fixed-8 total cost |
| T06 | Generate 6 adversarial categories | A6 | T04 | 6 patches built |
| T07 | Red-team selector | A6 | T05, T06 | Zero misses on adversarial (E5) |
| T08 | Package + validate amd64 runtime | A7 | T07 | 2 CPU / 4 GB / 180 s |
| T09 | Submit verified selector | A4 | T07, T08 | Early submission, tie-break |

**Critical path:** T01 → T03 → T04 → T07 → T09. Roughly 5–6 days.

**Bottleneck risk:** T01. If amd64 coverage build exceeds 10 min, the primary architecture is rejected and Backup A+E+F is activated on the same day.

---

## K. ERROR AND RECOVERY ARCHITECTURE

| Failure | Behaviour | Reason |
|---|---|---|
| Artifact missing/corrupt | M1 raises → entrypoint emits full-suite fallback for all commits | Better to pay 300 s×0 than miss |
| Patch parse failure | M3 marks file as `parse_failure` → M7 expands to Tier 4 | Catches syntactic edge cases |
| Unknown symbol | M3 adds to `unmapped_symbols` → M7 Tier 3 expansion | Prevents silent omission |
| Cycle in symbol graph | Reverse BFS uses visited set — no infinite loop | [DESIGN] |
| Test ID not in tests.json | M6 drops it; logs to stderr | Output would be rejected [PROTOCOL] |
| Output JSON invalid | M10 raises → entrypoint falls back to full-suite for **that commit only** | Isolates failure |
| Batch exception in middle | entrypoint catches per-commit; continues with Tier 4 | Never abort batch |
| stdout exceeded 2 MB | M10 catches; falls back to k=1 per commit (smaller JSON) | If still too large, selective tier reduction |

**Never silently produce invalid output.** Every error is logged to stderr with commit id. Stderr is ignored by the scorer but preserved in the log for Phase 2 debugging.

---

## L. ARCHITECTURE DECISION REGISTER

| ID | Decision | Options | Selected | Evidence | Reconsider if |
|---|---|---|---|---|---|
| **AD-01** | Primary architecture | A / B / C / D1 / D2 / H1 / H2 | **H2** | P07 weighted score 8.55 | E1 fails, or E4 shows H2 cost ≥ A+E+F cost − 20% |
| **AD-02** | Backup architecture | A+E+F / H1 | **A+E+F** | Simpler, no build risk | — |
| **AD-03** | Coverage granularity | line / symbol | **symbol** | 20 MB cap pressure | If symbol misses too many symbols |
| **AD-04** | Fallback policy | remove-on-confident / never-remove | **never-remove** | [DERIVED] 300k penalty dominates | — |
| **AD-05** | Scheduler | fixed-k / per-commit-k | **per-commit-k** | LPT over k=1..8, O(8·T log T) | If E7 shows no gain |
| **AD-06** | Graph storage | dict-of-list / bitset | **dict-of-list JSON** | Simpler, under 20 MB | If size overflows |
| **AD-07** | Batch exception handling | abort / per-commit fallback | **per-commit Tier 4** | Batch abort loses all later commits | — |
| **AD-08** | Repository layout | monolith / modular | **modular (M1–M10)** | Testability, isolation | If docker build too slow |
| **AD-09** | NameRTS vs AST graph | NameRTS / AST | **AST graph** | License risk (Apache 2.0 vs MIT), no proven sqlglot transfer | If E8 shows AST recall inadequate |

---

## M. UNRESOLVED ENGINEERING DECISIONS

| # | Question | Blocks | Resolve via |
|---|---|---|---|
| 1 | Does amd64 coverage build fit in 600 s? | T01, whole primary architecture | E1 |
| 2 | Are symbol IDs stable across build runs? | T02, T03 consistency | Test in Phase 2 |
| 3 | Does coverage_map symbol→tests stay ≤10 MB? | T03 | E2 |
| 4 | Does AST symbol graph cascade on sqlglot's common identifiers? | T02 precision | E8 |
| 5 | Tier 3/4 trigger rate < 30%? | T04 cost advantage | E6 |
| 6 | Runtime CPU < 5% of makespan? | T04 score | E10 |
| 7 | Are all 6 adversarial categories representable as real patches? | T06, E5 | A6 |
| 8 | Does per-commit k selection save >0 over fixed-8? | T05 | E7 |
| 9 | Does the Docker image fit in 20 MB after build artifacts? | T08 | Measure |
| 10 | Does the sample scorer charge build-time CPU? | Budget allocation | Inspect `score.py` |

---

## N. COMPLETION REPORT

| # | Acceptance criterion (§17) | Status |
|---|---|---|
| 1 | All P07 candidate designs considered | **PASS** — H2 selected from P07 §J scorecard |
| 2 | Primary + backup architectures justified | **PASS** — §A, §L AD-01, AD-02 |
| 3 | All product modules defined | **PASS** — M1–M10 in §C |
| 4 | Interfaces documented | **PASS** — §C.2 Python signatures |
| 5 | Build-time vs runtime responsibilities separated | **PASS** — §B vs §C |
| 6 | Data structures specified | **PASS** — §D |
| 7 | Test-selection logic described | **PASS** — §E pseudocode |
| 8 | Scheduling integrated | **PASS** — §F |
| 9 | Safety and fallback defined | **PASS** — §E, §K |
| 10 | Official restrictions incorporated | **PASS** — §B.3, §G, §H Dockerfile audit |
| 11 | Agent ownership allocated | **PASS** — §H, §J |
| 12 | Task DAG complete | **PASS** — §J |
| 13 | Phase 2 can begin without inventing missing architecture | **PASS** — all modules, contracts, gates, and unresolved items enumerated |

**Limitations (unchanged from prior protocols):**
- No module has been built or tested. Every size/cost estimate is [DESIGN].
- The live SCORING.md was never fetched. Every rule statement is [PROTOCOL] from pasted text.
- The 30-sample answer set was not inspected. E4's "zero misses" is a hypothesis, not a measured result.
- NameRTS metrics (69.9%/45.6%/99.6%) remain [PROTOCOL]-sourced, not independently verified.
- No physical ZIP checkpoint is created in this text environment.

**Status: P08 COMPLETE. AWAITING P09 (Proof-of-Work & Evaluation Strategy) OR CENTRAL ORCHESTRATOR INSTRUCTION.**

---

## O. BUILD SCRIPT — P08 ADDITIONS

Save as `build_p08.py`, run `python3 build_p08.py`. Adds `14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/`; overwrites `DECISIONS.md`, `RISKS.md`, `EXECUTION_HISTORY.md`, `MANIFEST.json`; preserves P01–P07.

```python
import os, json, zipfile

files = {
"14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/00_EXECUTIVE_ARCHITECTURE.md": """# P08 EXECUTIVE ARCHITECTURE
Primary: H2 = coverage(Tier1) + AST graph(Tier2) + module fallback(Tier3) + global fallback(Tier4) + LPT per-commit k.
Backup: A+E+F = file-level + same tiers + same LPT. Switched if amd64 build >600s.
Two layers: build layer (4 artifacts, ~16MB, <600s) and runtime layer (10 modules, 2CPU/4GB/180s, no network).
Decisive constraint: 300,000ms miss penalty. Fallback never removes tests. Per-commit catch-all emits full-suite on any error.
""",
"14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/07_MODULE_INTERFACE_CONTRACTS.md": """# MODULE CONTRACTS
M1 InputValidator.load(data_dir) -> Environment
M2 PatchParser.parse(patch_bytes) -> ChangeSet
M3 ChangeAnalyzer.analyze(change_set, source_root) -> ImpactEvidence
M4 GraphLoader.load(artifact_dir) -> Graphs
M5 ImpactEngine.propagate(evidence, graphs) -> TestCandidates
M6 TestSelector.select(candidates, tests_by_id) -> SelectedTests
M7 RiskEngine.apply(selected, evidence) -> SelectedTests (never removes)
M8 WorkerScheduler.schedule(selected, durations_ms) -> list[list[int]]
M9 OutputSerializer.serialize(commit_id, workers) -> str
M10 Validator.check_selection / check_json -> None
No circular dependencies. M1->M2->M3->M5->M6->M7->M8->M9; M4 loaded by M1; M10 called between M6 and M9.
""",
"14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/08_DATA_STRUCTURE_DESIGN.md": """# DATA STRUCTURES
symbol_graph: dict[int, list[int]] adjacency, ~5MB
coverage_map: dict[int, list[int]] symbol->tests, ~10MB
import_graph: dict[str, list[str]], <1MB
fixture_map: dict[str, list[int]], <1MB
test_durations: dict[int, int] ms, <100KB
worker_assignment: list[list[int]], <100KB
No graph DB, no SQLite, no pickle. JSON + zlib optional.
Integer symbol IDs assigned at build time; stored in symbol_index within symbol_graph.json.
""",
"14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/09_SELECTION_AND_IMPACT_ALGORITHM.md": """# SELECTION ALGORITHM
Tier 1: coverage_map[sym] for covered changed symbols
Tier 2: reverse BFS from uncovered changed symbols through symbol_graph; map reached symbols to modules; select tests in those modules + importers
Tier 3: modules with uncovered changed symbols not reachable in graph
Tier 4: non-python files, parse failures, fixture changes -> all tests in changed files + importers
Risk engine: never removes; only adds Tier 3/4 on unmapped_symbols or parse_failures.
Deterministic: set operations; LPT sorts by (duration desc, test_id asc).
""",
"14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/11_WORKER_SCHEDULING_DESIGN.md": """# WORKER SCHEDULING
LPT for k=1..8; pick min(makespan + 2000k); tie-break smaller k.
Stable tie-break by test_id for reproducibility (middle-of-3 scoring).
k=8 not assumed optimal; per-commit k dominates fixed-k.
Cost: O(8 * T log T), microseconds per commit.
""",
"14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/13_FALLBACK_AND_ERROR_HANDLING.md": """# FALLBACK AND ERROR HANDLING
Per-commit exception -> entrypoint emits full-suite Tier 4 for that commit, logs to stderr, continues batch.
Never abort batch. Never silently produce invalid JSON. M10 validates selection and JSON before print.
Artifact missing -> M1 raises -> full-suite fallback for all commits.
Patch parse failure -> file marked Tier 4; other files continue normally.
Unknown test ID -> dropped with stderr log.
""",
"14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/15_PRODUCT_DIRECTORY_STRUCTURE.md": """# PRODUCT DIRECTORY
entrypoint.py, src/m1..m10.py, build/build_*.py, graph_artifacts/*.json, tests/, scripts/run_samples.sh, Dockerfile, .dockerignore.
README.md states: all artifacts built from pinned commit, no patch->test lookup, no kind-of-edit->test lookup.
.dockerignore excludes .claude/, research/, agent/, skills/.
""",
"14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/17_IMPLEMENTATION_TASK_DAG.md": """# TASK DAG
T01 amd64 coverage build time (A3) -> gate <600s
T02 AST symbol graph (A2) -> gate <5MB
T03 coverage map (A2) depends T01 -> gate <10MB
T04 selector v1 M1-M6+M9 (A4) depends T01-T03 -> gate zero misses on 30 samples
T05 LPT scheduler + k (A5) depends T03 -> gate LPT<=fixed8
T06 adversarial suite (A6) depends T04 -> gate 6 patches
T07 red-team (A6) depends T05,T06 -> gate zero misses adversarial
T08 amd64 runtime validation (A7) depends T07 -> gate 2CPU/4GB/180s
T09 submit (A4) depends T07,T08 -> gate early submission
Critical path: T01->T03->T04->T07->T09 (~5-6 days)
""",
"14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/18_PRIMARY_AND_BACKUP_ARCHITECTURE.md": """# PRIMARY AND BACKUP
PRIMARY (H2): coverage + AST graph + 4-tier fallback + LPT per-commit k.
  Risk: build overrun (two artifacts in 10 min), coverage map >10MB.
BACKUP (A+E+F): file-level + same tiers + same LPT.
  Risk: precision loss (file-level over-selects); trade safety for simplicity.
Switch rule: if E1 >600s, activate backup same day.
""",
"14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/20_UNRESOLVED_ENGINEERING_DECISIONS.md": """# UNRESOLVED
1 amd64 coverage build <600s? (E1)
2 symbol IDs stable across builds? (T02)
3 coverage_map <10MB? (E2)
4 AST graph cascade on sqlglot? (E8)
5 Tier 3/4 trigger rate <30%? (E6)
6 runtime CPU <5% makespan? (E10)
7 all 6 adversarial categories representable? (T06)
8 LPT k=1..8 saves >0 vs fixed-8? (E7)
9 image <20MB after build? (T08)
10 build-time CPU charged by scorer? (inspect score.py)
""",
"05_DECISION_LEDGER/DECISIONS.md": """# DECISIONS
D01 Research Lead role.
D02 Track locked RWX.
D03 Withdraw fabricated P03 numbers.
D04 Zero-miss criterion.
D05 Coverage-first + conservative fallback, amd64 validated.
D06 7 skills activated, 22 ignored.
D07 Primary selector hypothesis: coverage + NameRTS-style graph + fallback + LPT.
D08 Primary development harness = Claude Code with hooks.
D09 Primary architecture = H2 (P07 weighted 8.55). Backup = A+E+F.
D10 P08 integrated: H2 decomposed into M1-M10 modules with explicit contracts.
D11 Fallback policy = never-remove, per-commit Tier 4 on any error.
D12 Scheduler = LPT per-commit k (1..8), tie-break smaller k.
D13 Backup activation rule: if amd64 coverage build >600s, switch to A+E+F same day.
""",
"06_RISK_REGISTER/RISKS.md": """# RISKS (P08)
R1 No live source fetched.
R2 P03 fabrication (corrected).
R3 amd64 build may exceed 10 min.
R4 Fallback under-expansion -> 300s penalty.
R5 Graph >20MB.
R6 Council overhead.
R9 Coverage build may exceed 10 min.
R10 Name graph cascade may over-select.
R11 Claude Code hook system may not support external scorer.
R12 Graphify may miss dynamic constructs.
R13 H2 build-time overrun (two artifacts in 10 min).
R14 Fallback over-trigger (Tier 3/4 >30%).
R15 Name cascade (mitigated by AD-09: AST graph chosen over NameRTS).
R16 Tier 4 may miss novel artifact type.
R17 (P08) Per-commit exception path could mask a real bug in M3/M5.
R18 (P08) Coverage map symbol->test ID mapping may drift between builds.
R19 (P08) LPT with 8 workers might hit 256-process limit if runtime spawns subprocesses (it should not).
""",
"07_PROTOCOL_LOG/EXECUTION_HISTORY.md": """# LOG
P01 COMPLETE 2026-11-21
P02 COMPLETE 2026-11-21 (FROM PASTED PROTOCOL only)
P03 WITHDRAWN (fabricated numbers removed)
P04 COMPLETE 2026-11-21 (DESIGN PROPOSAL)
P05 COMPLETE 2026-11-21 (primary sources per protocol)
P06 COMPLETE 2026-11-21 (Claude Code recommended)
P07 COMPLETE 2026-11-21 (H2 weighted 8.55 recommended)
P08 COMPLETE 2026-11-21 (H2 decomposed into M1-M10; task DAG; ADR-01..09)
""",
}

manifest = {"agent_id": "A1", "protocols": ["P01","P02","P03 (withdrawn)","P04","P05","P06","P07","P08"], "zip_created": True, "files": list(files.keys()) + ["MANIFEST.json"]}
files["MANIFEST.json"] = json.dumps(manifest, indent=2)

root = "PHASE1_AGENT_A1"
for path, content in files.items():
    full = os.path.join(root, path)
    parent = os.path.dirname(full)
    if parent: os.makedirs(parent, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f: f.write(content)

zipname = "AGENT_A1_PHASE1_P08.zip"
with zipfile.ZipFile(zipname, "w", zipfile.ZIP_DEFLATED) as z:
    for dirpath, _, filenames in os.walk(root):
        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            z.write(fp, os.path.relpath(fp, "."))
print("Created " + zipname)
```

**Status: P08 COMPLETE. AWAITING P09 OR CENTRAL ORCHESTRATOR INSTRUCTION.**