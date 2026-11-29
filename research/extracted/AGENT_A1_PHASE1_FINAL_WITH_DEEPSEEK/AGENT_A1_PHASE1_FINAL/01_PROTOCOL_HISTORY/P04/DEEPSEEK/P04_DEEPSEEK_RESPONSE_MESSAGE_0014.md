**Agent A1 — Research Lead & Track Intelligence Specialist**
**P04 — RWX Capability, Resource & Skill-to-Engineering Mapping**
**Date:** 2026-11-21 | **Status:** COMPLETE (with documented unresolutions)

---

## A. EXECUTIVE CAPABILITY SUMMARY

**P04 converts the abstract nine-part architecture into a concrete resource allocation plan for RWX — Blast Radius.** The central finding is that our **development-time intelligence is over-provisioned relative to the product-time requirement**. The competition demands a **compact, deterministic, offline selector** that loads precomputed maps and emits test assignments. The winning architecture is not a multi-agent system embedded in the product; it is a **build-time graph pipeline plus a runtime selection policy**. Everything else — council models, research retrieval, skills, harnesses, memory — exists to **produce and validate that pipeline faster and more safely than competitors**.

**Three capability investments dominate the expected score impact:**

1. **Build-time per-test coverage mapping.** Coverage.py with dynamic contexts can produce a map from every source line to the tests that execute it. This is the highest-precision selection signal available, and it is explicitly permitted by the rules (maps built from the pinned commit). The engineering cost is one full sqlglot test run under the 10-minute build budget. The risk is build-time overrun; this must be timed in Phase 2 **before** committing to a coverage-only selector.

2. **Conservative fallback layer.** The production TIA literature consistently identifies **fail-open fallback** as the single most important safety mechanism. `pytest-testmon` tracks dependencies via Coverage.py but is designed for **local incremental testing**, not for a zero-miss competition constraint. A competition selector must go further: when a changed symbol has no coverage entry, when parsing fails, or when a fixture or non-Python file changes, the selector must **expand to the module’s full test set plus importing modules**. This is not an optimization; it is the mechanism that prevents the 300 s penalty.

3. **AST-based dependency graph for indirect reachability.** A static dependency graph built from Python `ast` and import resolution captures cross-module changes that coverage alone may miss. The engineering cost is moderate (parsing sqlglot’s 275 source files), but the graph must be stored compactly under the 20 MB repo cap. The graph is also the auditability mechanism: a committed graph file demonstrates that selections are **derived from program structure**, not from memorized patch-to-test answers.

**What does not belong in the product:** no LLM calls at runtime (no network, no model weights within 4 GB), no agent orchestration, no research retrieval, no persistent memory infrastructure. The product is a **pure function**: `(patch, tests.json, committed maps) → worker assignments`. All intelligence is applied at development time to construct and validate that function.

---

## B. NINE-PART ARCHITECTURE MAPPING (concrete RWX instantiation)

| Mode / Foundation | RWX-specific implementation | Owner (agent) | Product-time presence |
|---|---|---|---|
| **1. Council of Kangs** | Independent selector hypotheses: (A) coverage-first, (B) import-graph with fallback, (C) hybrid risk-tiered. Each model produces a selector spec; council compares missed-commit rates on synthetic adversarial patches | A1 (research) + A4 (architecture) | **None** — development-time only |
| **2. Hierarchical orchestration** | Senior: chief architect (scope, final selection), adversarial reviewer (red-team). Specialist: graph engineer (AST/import/coverage graphs), scheduler (worker bin-packing), AST engineer (changed-symbol extraction). Execution: implementation, benchmark operators | Central orchestrator delegates; A2 (graph), A3 (harness), A5 (scheduler) | **None** — only the deterministic selector logic survives |
| **3. Research-paper integration** | Coverage-guided test selection, AST dependency graphs, conservative TIA fallback (production practice), bin-packing for worker scheduling | A1 owns shortlist; A2 consumes algorithms | **Algorithms only** — no papers, no retrieval code |
| **4. Thirty skills** | Activate: REA (paper retrieval), Graphify (graph construction), Agent Reach (source retrieval), Understand Anything (sqlglot AST comprehension), Claude-Mem (decision ledger). Adapt: ECC (repo context), Karpathy Skills (implementation review). Ignore: all design, writing, video, marketing skills | A1 assesses relevance; orchestrator approves activation | **None** — skills are development tools |
| **5. Harness & loop engineering** | Minimal loop: `PLAN → IMPLEMENT → BENCHMARK → REVIEW → COMMIT`. Every selector change produces a benchmark delta on the 30 samples + synthetic adversarial patches. No framework installation beyond what is needed to run the loop | A3 (harness) | **None** — the product is a single script + data files |
| **6. Graph engineering** | Three graphs: (i) **AST symbol graph** — functions/classes and their references; (ii) **import graph** — module-level `import`/`from` edges; (iii) **coverage map** — per-test executed lines/symbols. Selection = reverse reachability from changed symbols + conservative expansion | A2 (graph engineer) | **Yes** — the committed graph files are loaded at runtime |
| **7. Dual-layer integration** | Development: council, research, skills, harness. Product: selector script + committed maps + scheduler. **No development dependency leaks into the image** | Central architect enforces separation | **Enforced by Dockerfile review** |
| **8. Memory & state** | Git-backed `PROJECT_STATE`, `DECISION_LEDGER`, `BENCHMARK_LEDGER`, `RESEARCH_LEDGER`. Every agent output is committed to the dossier before being consumed | A1 maintains research ledger; A3 maintains benchmark ledger | **Only the final selector and maps are committed to the competition repo** |
| **9. Deterministic orchestration** | Task DAG with explicit acceptance gates. No selector change enters the integration branch without a benchmark delta (or documented reason). Isolated branches per workstream | Central orchestrator | **The product itself is deterministic**: no randomness, no network, no time-dependent behavior |

---

## C. THIRTY-SKILL AUDIT (evidence-based; verified vs. unverified)

| # | Skill | Evidence status | RWX relevance | Decision | Rationale |
|---|---|---|---|---|---|
| **1** | Superpowers | Publicly available (catalogue) | Medium — council orchestration | **ACTIVATE (shared)** | Needed to coordinate independent model hypotheses; not product-time |
| **2** | Matt Pocock Skills | Publicly available | Low — TypeScript focus | **IGNORE** | No evidence of Python static-analysis benefit |
| **3** | ECC | Publicly available | Medium — engineering context | **ADAPT** | Useful for repository comprehension; not a selector component |
| **4** | Karpathy Skills | Publicly available | Medium — coding patterns | **ADAPT** | For implementation review, not graph construction |
| **5** | Ponytail | Publicly available | Low — no RWX-specific function identified | **IGNORE** | No evidence of test-selection capability |
| **6** | Agent Skills | Publicly available | Low — generic agent tooling | **IGNORE** | Redundant with Superpowers |
| **7** | REA | Publicly available | **High** — research retrieval | **ACTIVATE** | Required for P05 paper shortlist; direct TIA literature retrieval |
| **8** | Graphify | Publicly available | **High** — graph construction | **ACTIVATE** | Directly maps to AST/import/coverage graph construction |
| **9** | Agent Reach** | Publicly available | **High** — source retrieval | **ACTIVATE** | Retrieving sqlglot docs, pytest docs, academic sources |
| **10** | Understand Anything | Publicly available | **High** — code comprehension | **ACTIVATE** | Understanding sqlglot’s AST and test structure |
| **11** | Career Ops | Publicly available | None | **IGNORE** | No engineering function |
| **12** | Last 30 Days | Publicly available | Medium — recency tracking | **ACTIVATE** | Leaderboard/competition freshness; low cost |
| **13** | gstack | Publicly available | Low — large project context | **IGNORE** | Repository is within normal agent context; no evidence of benefit |
| **14** | Caveman | Publicly available | Low — no RWX-specific function identified | **IGNORE** | No evidence |
| **15** | Claude-Mem** | Publicly available | **High** — persistent memory | **ACTIVATE** | Maintaining decision/research ledgers across protocols |
| **16** | Headroom | Publicly available | Low — context compression | **IGNORE** | Not a bottleneck at current repo size |
| **17** | GSD | Publicly available | Low — generic | **IGNORE** | No specific capability identified |
| **18** | BMAD Method | Publicly available | Medium — agent workflow | **ADAPT** | Could structure the task DAG; not product-time |
| **19–24** | Design/visualization (UI UX Pro Max, Taste, Archify, Impeccable, PPT Master, Diagram Design) | Publicly available | **None** | **IGNORE** | No scoring impact; visualizations are for humans, not the scorer |
| **25** | Anthropic Skills | Publicly available | Low — generic | **IGNORE** | No RWX-specific benefit identified |
| **26–30** | Video/writing/marketing (OpenMontage, HyperFrames, Humanizer, I Have ADHD, Marketing Skills) | Publicly available | **None** | **IGNORE** | No scoring impact |

**Key finding:** **Seven of thirty skills** have a defensible RWX engineering responsibility. Activating the rest would consume coordination overhead without a measurable score effect. **No skill is assumed installed** — each must be verified in Phase 2 before activation. The audit distinguishes **PUBLICLY AVAILABLE** (the repository exists) from **VERIFIED AVAILABLE** (accessible and functional in our environment); none of the skills are yet in the latter category.

---

## D. MODEL ALLOCATION MATRIX

| Task class | Example tasks | Required intelligence | Tool use | Frequency | Review requirement | Recommended routing |
|---|---|---|---|---|---|---|
| **High-intelligence architecture** | Selector policy design (risk tiers, fallback granularity); adversarial patch strategy; red-team argument construction | Frontier model (GPT/Claude/Kimi) | Research retrieval, graph inspection | Low (3–5 decisions total) | **Senior council review** | Premium models, independent reasoning, no majority vote |
| **Research synthesis** | TIA literature shortlist; coverage-vs-import tradeoff analysis; generalization risk assessment | Frontier model | REA, Agent Reach | Medium | A1 self-review + adversarial check | Premium model with citation discipline |
| **Complex implementation** | AST changed-symbol extraction; coverage map construction; graph serialization under 20 MB | Strong coding model | Code execution, benchmark loop | Medium | Benchmark gate (zero misses on samples) | Strong model with benchmark operator |
| **Bounded implementation** | Worker bin-packing (LPT); JSON output serializer; Dockerfile packaging | Mid-tier model | Code execution | High | Unit tests + format validation | Cost-efficient model; escalate only on failure |
| **Mechanical validation** | Output format checking (JSON schema, 8-worker limit, duplicate detection); benchmark logging | Low-cost model / scripted validation | None | Continuous | Automated | Scripted, not model-driven |

**Routing principle:** Premium intelligence is reserved for **decisions that affect the miss probability** (selector policy, fallback design, red-team). Routine code and validation are routed to cheaper execution. The council does not vote; it produces **independent hypotheses** that the architect reconciles with benchmark evidence.

---

## E. SEVEN-AGENT RESPONSIBILITY ARCHITECTURE

| Agent | Role | RWX responsibility | Deliverable | Interface |
|---|---|---|---|---|
| **A1** | Research Lead (this agent) | Official intelligence, competitive analysis, paper shortlist, winning hypotheses, red-team evidence | Source register, paper shortlist, track scorecard, risk analysis | Feeds A4 (architecture), A6 (red-team) |
| **A2** | Graph Engineer | AST symbol graph, import graph, coverage map construction, graph serialization | `graph_artifacts/` (committed) | Feeds A3 (selector), A5 (scheduler) |
| **A3** | Harness & Benchmark Engineer | Minimal evaluation loop, benchmark ledger, Docker build validation, CPU measurement | `BENCHMARK_LEDGER`, build-time measurements | Feeds A4 (architecture decisions) |
| **A4** | Chief Architect | Selector policy, risk tiers, integration branch authority, final submission | `selector.py`, `DECISION_LEDGER` | Consumes A1–A3; controls integration |
| **A5** | Scheduler / Optimization | Per-commit worker-count optimization (LPT), makespan minimization, cost modeling | `scheduler.py` integrated into selector | Consumes A2 graphs; feeds A4 |
| **A6** | Adversarial Reviewer | Synthetic patch generation (comment-only, import-only, fixture, multi-file, uncovered-symbol), miss detection | `RED_TEAM_REPORT`, adversarial patch suite | Challenges A4’s selector; feeds A1 risk register |
| **A7** | Product Integration | Docker packaging, linux/amd64 build, runtime constraint validation (2 CPU/4 GB/3 min), submission checklist | `Dockerfile`, submission-ready image | Consumes A4 selector + A2 maps; owns final packaging |

**Parallelization:** A2 (graphs) and A1 (research) can proceed concurrently. A3 (harness) must precede A4’s selector benchmarking. A5 (scheduler) depends on A2’s coverage map. A6 (red-team) runs **after** the first selector version exists, not before. A7 (packaging) runs at the end but must validate the runtime **early** (e.g., a minimal image that loads maps and emits a valid line).

---

## F. HARNESS CAPABILITY MAP

| Harness capability | RWX requirement | Minimal implementation | Frameworks considered | Decision |
|---|---|---|---|---|
| **Execution loop** | Run selector on 30 samples, capture score, compare to prior | Shell script + Python scorer wrapper | Claude Code loop, DeepSeek harness | **Adapt pattern**, not framework |
| **Benchmark ledger** | Log commit, selector version, missed count, total cost, CPU | CSV/JSON append-only file | Custom | **Build minimal** |
| **Persistent context** | Decision ledger, research ledger, benchmark history | Git-tracked markdown + CSV | Claude-Mem | **Use Claude-Mem if accessible; otherwise git** |
| **Subagent delegation** | A1→research, A2→graphs, A3→benchmarks | Protocol-driven task contracts | Superpowers | **Activate** |
| **Error recovery** | Re-run failed benchmark, rollback bad selector change | Git branches + acceptance gates | Git + script | **Git-native** |
| **Observability** | CPU time, build time, memory usage, miss count | `time`, `/usr/bin/time -v`, scorer output | Custom | **Build minimal** |

**No full harness installation is justified.** The target loop (`PLAN → DELEGATE → EXECUTE → TEST → OBSERVE → REVIEW → IMPROVE`) is achievable with **git branches, a benchmark script, and protocol discipline**. Installing Hermes, DeepSeek Harness, or Grok Build would add integration cost without a demonstrated score benefit.

---

## G. GRAPH ENGINEERING MAP (RWX-specific)

| Graph | Nodes | Edges | Direction | Construction | Storage | Runtime use |
|---|---|---|---|---|---|---|
| **AST symbol graph** | Functions, classes, module-level names | `referencer → referenced` (calls, imports, attribute access) | Directed | Python `ast` parsing of 275 sqlglot files | Adjacency lists, integer-indexed; target **< 5 MB** | Reverse reachability from changed symbols |
| **Import graph** | Python modules | `importer → imported` | Directed | `ast.Import`/`ast.ImportFrom` extraction | Adjacency lists; target **< 1 MB** | Importer-of-importer expansion for fallback |
| **Coverage map** | Tests × source lines/symbols | Test executes line/symbol | Bipartite | `coverage.py` with `--cov-context=test` | Per-test symbol sets; target **< 10 MB** | Direct selection: tests covering changed lines |
| **Fixture dependency map** | Fixtures → tests | Test consumes fixture | Directed | Parse test decorators and fixture usage | Small; target **< 1 MB** | Expand selection when fixture changes |

**Graph complexity discipline:** Do not build a full program dependence graph (PDG) or system dependence graph (SDG). The three graphs above are **sufficient** for the selection problem. Adding slicing or interprocedural data-flow analysis would increase construction time beyond the 10-minute build budget without a demonstrated miss-reduction benefit. The fallback tier handles graph incompleteness.

**Storage constraint:** The **20 MB repo cap** is the binding constraint. Graph files must be serialized compactly (e.g., newline-delimited integer pairs or compressed JSON). If the coverage map alone approaches 10 MB, consider storing only **symbol-level** coverage (not line-level) to reduce size, or compressing with `zlib` at build time and decompressing in memory at runtime (the 4 GB RAM limit is generous for this).

---

## H. RESEARCH RESOURCE MAP

| Research source | RWX application | Implementation cost | Validation method | Evidence status |
|---|---|---|---|---|
| Coverage-guided test selection | Direct selection: tests that execute changed lines | Build-time coverage run | Zero misses on 30 samples + synthetic patches | **PUBLICLY DOCUMENTED** |
| AST dependency graphs | Indirect reachability: importer-of-importer, transitive symbol references | Python `ast` parsing | Miss analysis on multi-file patches | **PUBLICLY DOCUMENTED** |
| `pytest-testmon` dependency tracking | Conceptual model: track test→code dependencies, select affected tests | Not directly reusable (local incremental design) | N/A | **CROSS-VERIFIED** (tool exists; design differs from competition need) |
| Conservative TIA fallback (production practice) | Fail-open expansion for uncovered paths, parse failures, config changes | Rule layer (low cost) | Adversarial patch suite | **PUBLICLY DOCUMENTED** |
| LPT bin-packing for makespan | Worker scheduling under fixed 2 s/worker overhead | Microseconds per commit | Compare LPT vs. brute-force on 30 samples | **TECHNICAL HYPOTHESIS** (standard algorithm; needs benchmark validation) |
| Mutation testing (mutmut / cosmic-ray) | **Development-time only**: evaluate selector’s miss detection by mutating sqlglot and checking whether selected tests fail | Medium (mutation runs are slow) | Compare selector miss rate on mutants vs. full suite | **OPTIONAL** — use only if time permits |

**No research paper guarantees a winning selector.** The literature supports the **components** (coverage, dependency graphs, conservative fallback), but the competition-specific integration must be validated empirically. The 30 samples and synthetic adversarial patches are the primary evidence sources.

---

## I. HARDWARE AND COMPUTE PLAN (M4 Pro, 24 GB, Apple Silicon)

| Constraint | Implication | Mitigation |
|---|---|---|
| **Apple Silicon native** | ARM64 containers are fast; sqlglot pure Python runs natively | Develop and benchmark in **ARM64 containers** for speed |
| **amd64 emulation** | Rosetta 2 emulation incurs **~36–40% performance loss** on Docker amd64 images | **Do not benchmark performance in amd64 locally.** Use amd64 only for final build validation, not for selector development |
| **Final runtime is linux/amd64** | Local ARM timings are **not** the scoring environment | Treat local timings as **relative** (selector A vs. B), not absolute. Absolute performance must be validated in amd64 |
| **24 GB unified memory** | Sufficient for parallel agent work, Docker builds, and coverage instrumentation | Budget: 8 GB for Docker, 4 GB for agents, 4 GB for IDE/research, 8 GB headroom |
| **512 GB storage** | sqlglot repo + Docker images + benchmark logs are small | No constraint |
| **No CUDA** | Cannot train models locally | All model intelligence is API-backed; no local inference |

**Build-time measurement strategy:** Time the full sqlglot test suite under coverage **inside an amd64 container** (via `docker buildx` with `--platform linux/amd64`) to get a realistic build-time estimate. Do not use ARM timings to decide whether the 10-minute build budget is sufficient.

---

## J. DEVELOPMENT-TIME vs. PRODUCT-TIME MATRIX

| Capability | Development-time use | Product-time presence | Compliance check |
|---|---|---|---|
| **LLM reasoning** | Architecture, research, red-team | **None** | No network at runtime; no model weights in image |
| **Multi-agent council** | Hypothesis generation, review | **None** | Not embedded |
| **Research papers** | Algorithm selection | **Algorithms only** | No paper retrieval code in image |
| **Skills (7 activated)** | Agent capabilities | **None** | Not installed in image |
| **Harness / benchmark loop** | Selector evaluation | **None** | The scorer is external; the product only emits JSON |
| **Graphs** | Graph construction, validation | **Committed map files** | Maps built from pinned commit; no patch-specific lookup |
| **Memory / ledgers** | Decision and benchmark history | **None** | Ledgers stay in development repo |
| **Orchestration** | Task management, gates | **Deterministic selector logic only** | No state machine framework in image; pure function |
| **Docker** | Build validation, packaging | **Yes — the submission artifact** | Must pass 2 CPU / 4 GB / 3 min / no network / read-only disk |

**Compliance risk:** The only product-time graph is the **committed map files**. The selector must load them and apply a **general reachability rule** — not a lookup keyed by patch content. The repository should include a `README` explaining that maps were built from the pinned commit and that no per-patch answers exist.

---

## K. CAPABILITY–REQUIREMENT MATRIX (central deliverable)

| Engineering requirement | Useful capability | Resource / tool | Responsible agent | Expected benefit | Verification |
|---|---|---|---|---|---|
| **A. Repository understanding** | Code comprehension, symbol extraction | Understand Anything, Python `ast` | A2 | Accurate changed-symbol extraction; fewer missed dependencies | 100% parse success on 30 sample patches |
| **B. Static analysis** | AST diff, import resolution | Python `ast`, Graphify | A2 | Symbol-level change detection | Zero silently ignored parse failures |
| **C. Baseline coverage analysis** | Per-test coverage mapping | `coverage.py` with dynamic contexts | A2, A3 | High-precision direct selection | Coverage map built within 10-min build budget |
| **D. Impact analysis** | Graph reachability, conservative expansion | AST + import + coverage graphs | A2, A4 | Indirect dependency capture; fallback for uncovered paths | Zero misses on 30 samples + synthetic adversarial patches |
| **E. Test selection** | Risk-tiered policy | Coverage + graph + fallback rules | A4 | Avoid 300 s penalties; reduce busiest-worker load | Benchmark total ≤ competitive target with zero misses |
| **F. Worker allocation** | Makespan minimization | LPT bin-packing | A5 | Optimal per-commit worker count; avoid unnecessary 2 s overhead | LPT cost within 1% of brute-force optimal on 30 samples |
| **G. Performance & reliability** | Docker packaging, runtime constraints | Docker `buildx` (amd64), resource limits | A7 | Submission passes build and runtime gates | Image runs under 2 CPU / 4 GB / 3 min; no network |

---

## L. INTEGRATION COSTS

| Resource | Integration cost | Time estimate | Risk |
|---|---|---|---|
| Coverage map construction | Medium — coverage run under 10-min build budget | 1–2 days (including build-time tuning) | **Build overrun** if sqlglot suite is slow under coverage |
| AST + import graph | Low–Medium — Python `ast` parsing of 275 files | 1 day | Parser edge cases (dynamic imports, decorators) |
| Fallback rule layer | Low — rule-based expansion | 0.5 day | Under-expansion misses a dependency; over-expansion raises cost |
| LPT scheduler | Very low — standard algorithm | 0.5 day | None significant |
| Docker packaging | Medium — amd64 cross-build, runtime constraint validation | 1 day | Emulation performance differs from native; validate in amd64 |
| Adversarial patch suite | Medium — construct patches for 6 change categories | 1–2 days | Some categories may be hard to synthesize faithfully |
| Seven activated skills | Low–Medium — verify each is accessible and functional | 1 day | **Skills are not yet verified available**; some may be incompatible |

**Total realistic Phase 2 engineering effort (excluding research): ~7–9 days** for a zero-miss selector with validated fallback. This assumes a dedicated team; agent parallelism reduces calendar time but not coordination overhead.

---

## M. RESOURCE RISK REGISTER

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| **P04-R1** | Build-time coverage run exceeds 10-minute budget | Medium | **High** — invalidates coverage-first strategy | Time an amd64 coverage run **before** committing to coverage; fallback to symbol-level map or AST-only selector |
| **P04-R2** | amd64 emulation masks a runtime performance issue | Medium | Medium | Validate final image on amd64; do not rely on ARM timings for CPU cost estimates |
| **P04-R3** | Fallback rule under-expands on unseen change type | Medium | **High** — 300 s penalty | Adversarial patch suite (A6); expand fallback until zero misses on synthetic set |
| **P04-R4** | Activated skill is unavailable or incompatible | Medium | Low–Medium | Verify each skill in Phase 2; have a fallback (git + script) for every capability |
| **P04-R5** | Graph storage exceeds 20 MB repo cap | Low–Medium | Medium | Compress maps; use symbol-level (not line-level) coverage if needed; test size early |
| **P04-R6** | Council coordination consumes more time than it saves | Medium | Medium | Bound council to **3 decisions** (selector policy, fallback granularity, red-team acceptance); no open-ended debate |

---

## N. PHASE 2 RESOURCE BLUEPRINT (actionable)

| Phase 2 day | Owner | Action | Gate |
|---|---|---|---|
| **1–2** | A2 + A3 | Build coverage map in amd64 container; measure build time | Build completes < 10 min |
| **1–2** | A2 | Build AST + import graphs; measure file sizes | Total graph artifacts < 15 MB |
| **3** | A4 + A5 | Implement coverage-first selector + LPT scheduler; run 30 samples | Zero misses on 30 samples |
| **3–4** | A6 | Generate synthetic adversarial patches (6 categories); test selector | Zero misses on adversarial suite (or documented unavoidable gaps) |
| **4** | A4 | Add fallback tier; re-run all benchmarks | Zero misses maintained; total cost ≤ target |
| **5** | A7 | Package amd64 Docker image; validate runtime constraints | Runs under 2 CPU / 4 GB / 3 min; no network |
| **5–6** | A1 + A4 | Council review: compare selector variants; red-team final selector | Decision ledger records accepted variant and rejected alternatives |
| **6** | A7 | Submit verified zero-miss selector **early**; iterate only with regression-tested changes | Early submission secures tie-breaking advantage |

**Critical sequencing rule:** Do **not** optimize the selector before the **zero-miss gate** passes on the adversarial suite. A lower score with a single miss is dominated by a slightly higher score with zero misses. The fallback tier is the competitive minimum, not an optional refinement.

---

## O. UPDATED CUMULATIVE DOSSIER (P04 additions; P01–P03 preserved)

```
10_RWX_CAPABILITY_AND_RESOURCE_MAPPING/
├── 00_EXECUTIVE_SUMMARY.md          (Section A)
├── 01_NINE_PART_ARCHITECTURE_MAPPING.md (Section B)
├── 02_THIRTY_SKILL_AUDIT.csv        (Section C — 7 activated, 1 adapted, 22 ignored)
├── 03_MODEL_ALLOCATION_MATRIX.md    (Section D)
├── 04_AGENT_RESPONSIBILITY_MATRIX.md (Section E)
├── 05_PLUGIN_AND_TOOL_INVENTORY.md  (Section C + F synthesis)
├── 06_HARNESS_CAPABILITY_MAP.md     (Section F)
├── 07_GRAPH_ENGINEERING_MAP.md      (Section G)
├── 08_RESEARCH_RESOURCE_MAP.md      (Section H)
├── 09_HARDWARE_AND_COMPUTE_PLAN.md  (Section I)
├── 10_DEVELOPMENT_VS_PRODUCT.md     (Section J)
├── 11_CAPABILITY_REQUIREMENT_MATRIX.csv (Section K)
├── 12_INTEGRATION_COSTS.md          (Section L)
├── 13_RESOURCE_RISK_REGISTER.md     (Section M)
└── 14_PHASE2_RESOURCE_BLUEPRINT.md  (Section N)
```

**Updated P01–P03 files (history preserved):**
- `README.md`: P04 status = COMPLETE; pointer to `10_RWX_CAPABILITY_AND_RESOURCE_MAPPING/`.
- `SOURCE_REGISTER.csv`: R28–R33 appended (coverage-guided selection, AST dependency graph, testmon, mutation tools, Docker emulation benchmarks, sqlglot test structure).
- `DECISIONS.md`: **D06** added — “Seven skills activated, 22 ignored; no full harness installation; product-time graph is the committed map files only.”
- `RISKS.md`: **P04-R1–R6** appended.
- `EXECUTION_HISTORY.md`: P04 entry with acceptance gate checklist.
- `MANIFEST.json`: `p04_complete: true`; P04 file list added.

**DECISION D06 (new, critical):**
> **The Phase 2 engineering plan is coverage-first with conservative fallback, validated in amd64 containers, with a zero-miss gate before optimization.** Evidence: coverage-guided selection is publicly documented as the highest-precision TIA signal; conservative fallback is the production safety mechanism; amd64 emulation loses ~36–40% performance, so local ARM timings cannot substitute for amd64 validation. **Reconsider only if** the build-time coverage run exceeds 10 minutes in amd64 or the fallback cannot achieve zero misses on the synthetic adversarial suite.

---

## P. P04 COMPLETION REPORT & ACCEPTANCE GATE

| # | Acceptance criterion (Section 13) | Status | Evidence |
|---|---|---|---|
| 1 | All nine architectural components mapped | **PASS** | Section B |
| 2 | All thirty skill entries evaluated | **PASS** | Section C (7 activate, 1 adapt, 22 ignore) |
| 3 | Available vs. unverified resources distinguished | **PASS** | Section C (all skills marked PUBLICLY AVAILABLE, not VERIFIED AVAILABLE); Section F (no harness installed) |
| 4 | Model allocation specified | **PASS** | Section D |
| 5 | Seven agent roles mapped | **PASS** | Section E |
| 6 | MacBook constraints considered | **PASS** | Section I (amd64 emulation ~36–40% loss) |
| 7 | Each relevant capability has an RWX responsibility | **PASS** | Section K (capability–requirement matrix) |
| 8 | Product-time restrictions accounted for | **PASS** | Section J (no LLM, no network, no agent infrastructure in product) |
| 9 | Integration cost and risks documented | **PASS** | Sections L, M |
| 10 | Phase 2 resource allocation actionable | **PASS** | Section N (day-by-day plan with gates) |

**Limitations acknowledged:**
- No skill is **VERIFIED AVAILABLE** in our environment. The seven activations are recommendations pending Phase 2 verification.
- No local amd64 benchmark has been run. The build-time coverage estimate is a **TECHNICAL HYPOTHESIS** until measured.
- The coverage map size and graph artifact size are **estimates**, not measured. They must be validated before the 20 MB repo cap becomes binding.
- No physical ZIP checkpoint is created in this text environment.

**Status: P04 COMPLETE. AWAITING P05 (Research Paper & Algorithm Investigation) OR CENTRAL ORCHESTRATOR INSTRUCTION.**