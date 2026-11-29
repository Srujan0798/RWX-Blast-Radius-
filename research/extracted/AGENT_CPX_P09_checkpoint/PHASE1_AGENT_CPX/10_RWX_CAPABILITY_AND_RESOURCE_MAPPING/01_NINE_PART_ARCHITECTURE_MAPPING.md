# 01 — Nine-Part Architecture → RWX Engineering Responsibilities

Agent CPX · P04 v1.0 · 2026-11-21 ~10:45 UTC. Builds on `02_CAPABILITY_CONTEXT/NINE_PART_ARCHITECTURE.md` (P01, preserved unchanged).
Evidence classes (P04): VERIFIED AVAILABLE · PUBLICLY AVAILABLE · COMPATIBLE · UNTESTED · RECOMMENDED · REJECTED. Statements without a source ID are my INFERENCE.

Central question per component: **what resource, which task, which architecture, what measurable benefit, how verified.**

The RWX product is fixed by the official contract (08/01, 08/07): one linux/amd64 image whose default command reads a patch and `tests.json` and prints a selection. It runs with no network, 2 cores and 4 GB. The score is the busiest worker's recorded seconds plus 2 s per worker plus 300 s per miss, plus container CPU (S-003). Every component below is judged by how it reduces **misses on unseen change kinds** (D-16) or **seconds**, or by how it protects against compliance or reproducibility failure.

---

## 1. Council of Kangs (independent multi-model review)

| Field | Mapping |
| --- | --- |
| RWX responsibility | Independent challenge at **three gates only**: (G1) the map design and its compliance with 08/06 A1–A7 / P1–P5; (G2) the decision layer (include rules, fallback, packer); (G3) the final-commit pick. |
| Resource | 2–3 models from different vendors (listed in this environment, all UNTESTED for this task; 03). Each gets the same evidence pack: rules excerpt, map stats, held-out miss table. |
| Architecture | Blind parallel review → each reviewer returns findings tagged with evidence → the orchestrator settles every disagreement **by experiment or by official text, never by vote** (V2 rule). Disagreements that cannot be settled go to the risk register. |
| Expected benefit (measurable) | Number of distinct defects found before submission (compliance issues, missed change kinds, packer edge cases). Target ≥ 1 accepted defect per gate. Otherwise, cut the council to one reviewer at G3. |
| Verification | Each accepted finding must change a test, a rule or a held-out result; log it as `COUNCIL-Gx-n` in DECISIONS. A finding that changes nothing measurable counts as zero. |
| Product-time | **No.** |
| Evidence | Review value: Luo et al. show that most flaky tests are flaky from the start (S-086). Independent checks at creation time are the cheapest point. Three-gate scheduling: INFERENCE from the ≈29 h window (09/05). |

## 2. Hierarchical multi-agent orchestration

| Field | Mapping |
| --- | --- |
| RWX responsibility | Splits Phase 2 into **parallel-safe workstreams with disjoint file ownership**: maps, corpus and labeller, decision and packer, validator and harness, docs and compliance (04). |
| Resource | One orchestrator (senior). Specialists and execution agents run as harness subagents. Claude Code documents separate context windows, per-agent tool allowlists, a `model` field and `isolation: worktree` (S-076). |
| Architecture | Task DAG (07 §8). Each node lists inputs, outputs, an owner, and an acceptance test. One writer per path. A merge happens only after the acceptance test passes. |
| Expected benefit | Wall-clock: critical path ≤ 60 % of the serial sum of tasks. Measure it as the sum of task durations divided by elapsed time between the P05 start and the first valid submission. |
| Verification | EXECUTION_HISTORY timestamps per task; zero merge conflicts on owned paths (git log). |
| Product-time | **No.** |
| Evidence | Subagent isolation and the concurrency limit (default 20) are documented (S-076). Our speed-up is a HYPOTHESIS until measured. |

## 3. Research-paper integration

| Field | Mapping |
| --- | --- |
| RWX responsibility | Turns established RTS/impact/scheduling results into **testable design rules** (08 §RESEARCH): file-level dependency selection (Ekstazi S-015, STARTS S-021), hybrid granularity (HyRTS S-016), list scheduling (Graham S-022), and coverage-based prioritisation (Rothermel S-088). |
| Resource | The papers in 08_RESEARCH_RESOURCE_MAP. No paper code is reused. Only the ideas, re-implemented in stdlib Python. |
| Architecture | Paper → claim → experiment ID → acceptance metric. A paper can enter the design only through an experiment. |
| Expected benefit | Each adopted idea must show Δmisses ≤ 0 and Δseconds < 0 on the held-out corpus versus the previous baseline. |
| Verification | Experiment table E-P4-*/E-P3-* with before and after numbers. |
| Product-time | Ideas only. |

## 4. Skills, tools and plugins (30-item catalogue)

| Field | Mapping |
| --- | --- |
| RWX responsibility | Development-time discipline and exploration only: test-first changes to the selector and harness, surgical diffs, codebase exploration of sqlglot, and architecture diagrams for the README. |
| Resource | Per 02: ACTIVATE 2 (Karpathy guidelines, Graphify dev-time) and ADAPT 5 (Superpowers TDD and plan subset, gstack review prompts, Ponytail review, Diagram Design, Headroom optional). 1 is REFERENCE only (Anthropic Skills). 5 are IGNORE and 17 are REJECTED. |
| Architecture | Skills are loaded per agent role (skill frontmatter in subagent definitions, S-076), not globally. |
| Expected benefit | Per-skill metric in 02 (e.g. Superpowers TDD: share of Phase 2 commits that land with a failing-then-passing test ≥ 80 %). |
| Verification | Git log audit at the P05 and P08 gates. A skill that misses its metric is removed. |
| Product-time | **No skill ships.** |
| Evidence | All 30 repositories exist publicly (S-040…S-069, retrieved 10:31–10:35 UTC). **None is VERIFIED installed on the team Mac.** In this sandbox, only Graphify was installed and run (E-P4-2). |

## 5. Harness and loop engineering

| Field | Mapping |
| --- | --- |
| RWX responsibility | The **evaluation loop**: generate a held-out mutant → label it with the real suite → run the selector → score it with `ref_scorer.py` → record misses and seconds. Plus the coding loop: plan → edit → test → review. |
| Resource | One primary coding harness, RECOMMENDED: Claude Code (documented subagents, hooks and worktrees, S-073/S-076/S-077). The others (Codex CLI S-074, Grok Build S-072, Hermes Agent S-070) are compatible alternatives. DeepSeek Harness (S-071) is REJECTED for this window because it is a developer preview with announced breaking changes. Details in 06. |
| Architecture | A `PreToolUse` hook blocks writes to protected paths: `kit/`, the starter, and committed maps outside the map builder. Exit code 2 or `permissionDecision: deny` (S-077). A `Stop` hook runs the fast test subset. |
| Expected benefit | The evaluation loop runs ≥ 200 labelled mutants without manual steps. Hook-blocked writes to protected paths are counted (target: every attempt is blocked, none succeeds). |
| Verification | Loop log with corpus size, misses and seconds; hook log. |
| Product-time | **No.** The loop's validator logic may ship only as the output validator. |

## 6. Graph engineering

| Field | Mapping |
| --- | --- |
| RWX responsibility | The **product's core maps**: module import graph, symbol definition index, test → source coverage and fixture consumers, plus the dev-time agent task DAG (07). |
| Resource | Our own stdlib `ast` builder (E-P4-1: 250 modules, 1,155 import edges, 2,201 top-level symbols, 74.6 KB JSON, 1.33 s CPU, deterministic across runs). Graphify is for dev-time exploration only (E-P4-2: 5,838 nodes, 21,658 edges, 6.86 MB, 2,632 INFERRED edges). |
| Architecture | Plain dicts and bitsets serialised as JSON or compact binary, built at commit or build time and loaded at run time. No graph database and no graph library in the image. |
| Expected benefit | Recall: zero held-out misses at the lowest seconds. Run-time map load CPU ≤ 50 ms (HYPOTHESIS until measured in the image). |
| Verification | Held-out corpus (E-P3-1); CPU per commit measured on native x86 (09). |
| Product-time | **Yes, as data files only** (allowed A1–A4, 08/06). |

## 7. Dual-layer integration

| Field | Mapping |
| --- | --- |
| RWX responsibility | Enforces the boundary: the development layer (models, harness, skills, Graphify, corpus) never enters the product layer (selector, maps, validator). |
| Resource | `10_DEVELOPMENT_VS_PRODUCT.md` matrix; a build-time allowlist check. |
| Architecture | The product repo's Dockerfile copies an explicit file list only. CI asserts: no network imports, no non-stdlib imports, image within size, no commit ids or patch hashes in any shipped file (08/06 §6.3). |
| Expected benefit | Zero compliance findings at review. Image builds in < 60 s. |
| Verification | A grep/AST audit script in the repo, plus `COMPLIANCE.md`. |
| Product-time | It is the boundary itself. |

## 8. Memory and state engineering

| Field | Mapping |
| --- | --- |
| RWX responsibility | Keeps decisions, experiment results and the current best candidate durable across agents and context compactions. |
| Resource | This dossier plus git (source of truth). Claude Code subagent `memory` scopes (S-076) are optional. Claude-Mem is REJECTED as the source of truth: its telemetry is on by default and it needs a sign-in or trial (S-054). |
| Architecture | Append-only ledgers (DECISIONS, RISKS, EXECUTION_HISTORY, experiment JSON) plus a manifest hash chain. |
| Expected benefit | Any agent can reconstruct the current state in ≤ 5 minutes from README + ledgers. Zero lost results after compaction. |
| Verification | Manifest hash check at each protocol gate (already practised P01–P03). |
| Product-time | **No.** |

## 9. Deterministic orchestration and control

| Field | Mapping |
| --- | --- |
| RWX responsibility | (a) Dev-time: protocol gates, task DAG, retries with a cap, isolation. (b) Product-time: a **deterministic selector**. The same input always gives the same output (D-13, D-17), because the score is the median of 3 runs (S-003). |
| Resource | Python stdlib; sorted iteration; no randomness; no time-based budgets in the selection. |
| Architecture | The selector is a pure function of (patch, tests.json, maps). Dev orchestration is a DAG with an explicit state per node (07 §8). |
| Expected benefit | Identical stdout across 5 runs under `--cpus 2` for 100 % of corpus commits. |
| Verification | Determinism test in CI (E-P3-3 gate, D-17). E-P4-1 shows the map build is byte-identical across runs. |
| Product-time | **Yes**: determinism is a product property. The orchestration machinery itself is not shipped. |

## Integration summary
9 sequences the work, 8 preserves it, 2 assigns it, 1 challenges it, 3/4/5/6 supply the means, and 7 decides what ships (P01 reading, unchanged). P04 adds one constraint: **only components 6, 7 and 9 have product-time presence. They appear as data files, a boundary check and a determinism property, never as frameworks.**
