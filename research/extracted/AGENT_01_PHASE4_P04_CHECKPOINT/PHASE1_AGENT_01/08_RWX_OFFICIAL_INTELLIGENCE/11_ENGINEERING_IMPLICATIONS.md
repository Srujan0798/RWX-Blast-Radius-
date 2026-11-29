# 11 — ENGINEERING IMPLICATIONS

**Class: CROSS-VERIFIED** where a number supports it; **INFERENCE** for the
forward-looking design.

P02 §9 and §12 ask for implications, not implementation. These are the
implications the reverse-engineering produces, ordered by how much score they
carry.

## 11.1 The five consequences that shaped the architecture

| # | Consequence | Derived from | Design response |
|---|---|---|---|
| **E1** | The penalty is **per commit** and equals 2.9× the whole suite's test time | SCORING.md | A **sound over-approximation, then prune** policy. A *ranking* is useless; a calibrated threshold is needed and cannot be calibrated from 30 samples ⇒ ML-based selection is **REJECTED** |
| **E2** | The **2 s worker fee** dominates small selections | SCORING.md | Per-commit **optimal W** (94.351 s vs 107.194 s for W=1 — **13.6 % free**) |
| **E3** | Coverage is **sound but not complete**; the incompleteness is an *environment* property | measurement | Measure the map in an environment that **executes the same code the evaluator does**, and re-inject the known difference explicitly |
| **E4** | The **fixture framework** maps one `.sql` file to exactly one pytest function | the pinned tree | An AST-derived **fixture map** turns 8 of 30 commits into 1-test selections (~2 s each instead of 21.8 s) |
| **E5** | The final is ~60 commits, scored blind, with a **1-second band and a submission-time tie-break** | track page + arithmetic | Submit early and often-but-not-carelessly; pick the **earlier** entry when two are within 1 s |

## 11.1b The three mechanisms that close the remaining gap — and why they generalise

The live board (10:52 UTC) puts the leader at 131.5 s against an oracle floor
of ≈125.8 s. The gap between our 317.8 s and that floor is **twelve commits,
192 s scaled**, eight of which should run nothing. Three sound mechanisms
cover them (INTEL-007 §5):

| | Mechanism | Covers | Scaled saving | Cost |
|---|---|---|---|---|
| **A** | **Behaviour-preserving comparison rewrites** — `x is None` ≡ `x == None`; `x is EnumMember` ≡ `x == EnumMember`; therefore output `[]` | `2haz`, `66ks` | **82 s** | 1 day |
| **B** | **Branch-outcome reachability** — a condition change can only affect a test that *takes that branch*; branch arcs say which | `8y7j`, `fryt`, `gbav`, `2qn5` + narrows everything else | 27 s + narrowing | 65 min build + 1 day |
| **C** | **Constant-usage reachability** — a value change can only affect a test that *observes that value* | `5y72`, `4d63`, `ktz3` | 70 s | 2 days |

**Why these generalise rather than memorise:** each is a fact about Python or
about the pinned repository, applied to the patch's *shape*. A final commit
that swaps `is` for `==` on an enum member is caught by Mechanism A without
ever having seen it. A mechanism that only recognised the nine patches we have
seen would be memorisation — and would be both prohibited and worthless.

## 11.2 The implications for the *measurement apparatus*, not the product

This is the part P02 §12 (Foundations 8 and 9) is really about, and it is
where the effort actually went.

**Foundation 9 (deterministic orchestration) in practice is the golden
harness.** The official scorer *is* the fitness function; a single command
scores any candidate and exits non-zero on any miss. Every improvement in this
project was adjudicated by that one gate, not by opinion.

**Foundation 8 (memory and state) in practice is five files.** `PROJECT_STATE`,
`TASK_GRAPH`, `RESEARCH_LEDGER`, `BENCHMARK_LEDGER`, `DECISION_LEDGER` — and
the rule that **state lives in files, never in an agent's head**. That rule
is what let this dossier be assembled from six independent workstreams
without contradiction.

**The meta-lesson worth carrying to Phase 2:** the highest-return hours in
this project were spent on *measurement*, not on algorithm design:

| Work | Hours | Score effect |
|---|---|---|
| Reproducing the baseline, the oracle and the file-level oracle | ~1 | the yardstick |
| Discovering the 40-commit practice set | ~0.2 | every ratio in every plan |
| Building and **correcting** the coverage map (two full rebuilds + three fixes) | ~2 | 6 misses → 0 |
| Deriving the exact fixture map | ~0.5 | 8 commits to ~2 s each |
| The dialect index | ~0.5 | 130 s on the sample |
| The worker-partition optimum | ~0.2 | 12.8 s |
| **Optimising the selection algorithm beyond this** | — | the remaining ~70 s, for five commits |

## 11.3 Implications that are explicitly *not* in the product

P02 §12: *"Do not force every capability into the submitted product."* The
dual-layer split for this track is:

| Development-time (never shipped) | Product-time (shipped) |
|---|---|
| the agent council, the research briefs, the skills matrix, the harness | the selector script |
| the coverage **build** (40 min, needs the test suite) | the coverage **map** (1.13 MB, committed) |
| the AST indexes | the AST indexes (committed) |
| the golden harness, the ledgers, the held-out mutation generator | **nothing** of these |
| the pinned sqlglot **checkout** and its test suite | the pinned sqlglot **source** (3.5 MB), read-only |

The product is **one Python script, four data files and a source tree**: no
agent runtime, no model weights, no network, no test execution, no writes.
It runs in **2.6 s** and uses **1.8 s of CPU** against a 3-minute, 2-CPU,
4 GB, no-network container.

## 11.4 The implications the seven modes actually have on this track

| Mode | Effect on the *product* | Effect on the *process* |
|---|---|---|
| **1 Council** | none | adjudicated the three conflicting selection-policy results by **experiment**, not by vote |
| **2 Hierarchy** | none | one owner per module; one integration gate |
| **3 Research** | the **cost-sensitive decision rule** (§02.3) and the rejection of ML selection | the shortlist |
| **4 Skills** | none — Graphify/Understand-Anything are *map generators* used at development time only | the 30-skill matrix: 10 ACTIVATE, 14 IGNORE |
| **5 Harness** | none | the golden harness as the fitness function |
| **6 Graph engineering** | **the entire product** — coverage map + def-use graph + fixture map + dialect index | the task DAG |
| **7 Dual-layer** | the map is committed; the agents are not | the boundary |

**Mode 6 is the only mode that touches the shipped artefact.** For a task
whose score is a function of a cut through a dependency graph, that is not a
coincidence — it is the reason this track fits an agentic workflow at all.
