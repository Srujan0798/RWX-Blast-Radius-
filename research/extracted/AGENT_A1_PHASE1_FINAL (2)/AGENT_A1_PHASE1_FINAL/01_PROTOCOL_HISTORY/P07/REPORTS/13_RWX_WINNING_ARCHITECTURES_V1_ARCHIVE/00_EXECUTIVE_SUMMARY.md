# P07 Executive Summary — RWX Winning Technical Hypotheses

**Agent:** AGENT_01 — Independent Competition Selector & Strategic Analyst  
**Protocol:** P07  
**Scope:** RWX — Blast Radius only  
**Status:** Architecture hypotheses; no product implementation or benchmark executed.

## Decision in one paragraph

Advance a **conservative incremental hybrid** as the leading Phase 2 candidate: permitted baseline-derived per-test coverage + import/fixture/file evidence + a lightweight Python AST/name-dependency graph, combined by **union/over-approximation**, uncertainty-triggered widening, deterministic validation, and a separately tuned worker scheduler. Treat NameRTS as the strongest Python-specific research inspiration, not a drop-in selector. Do not use NameRTS runtime accessed-name/invocation metadata unless the organizers explicitly confirm that it is permitted. Any changed region whose impact cannot be bounded safely should widen to a package or full-test fallback. Scheduling must preserve the selected set and optimize `max_virtual_worker_load + 2s × nonempty_virtual_workers`; separately minimize the selector container CPU. The output workers are scored assignment bins, not test-runner processes.

## Why this is the leading hypothesis

1. The RWX loss function makes false negatives exceptionally expensive: one commit with one or more omitted failing tests incurs one 300-second miss penalty.
2. Static Python call graphs can be incomplete; file-only and coverage-only selection can be overly broad or miss dynamic semantics.
3. A combined evidence model can use each layer as a positive reason to select tests. It must not treat absence from a coverage/dependency map as proof of irrelevance.
4. A compact, precomputed, immutable index can keep per-patch work small under the 2-CPU/4-GB/3-minute practice runtime, while the build-time phase performs permitted baseline analysis.
5. Scheduling is a separate optimization stage and can be measured independently without changing test-selection safety.

## Seven architectures investigated

| ID | Architecture | Role | Provisional disposition |
|---|---|---|---|
| A | Conservative file/coverage/import/fixture baseline | Safe, simple comparator and fallback floor | Keep as comparator/fallback |
| B | Python AST structural analysis | Fast source-level change mapping | Keep as evidence layer; not sole selector |
| C | NameRTS-inspired bipartite graph | Fine-grained Python name dependency | Highest-value research component; adapt conservatively |
| D | Coverage + static graph hybrid | Fuse independent baseline evidence | Core candidate |
| E | Uncertainty-aware tiered selector | Safety policy around incomplete analysis | Mandatory guardrail |
| F | Score-aware worker scheduler | Optimize worker partition/count | Independent product module |
| G | Incremental conservative hybrid | Integrated, compact, change-local system | Preferred architecture for Phase 2 validation |

## Exact score model

For commit `c`, each selected test `i` has duration `d_i_ms = round(seconds_i × 1000)`. For nonempty worker `j`, `L_cj = Σ d_i_ms`. Let `k_c` be the number of nonempty workers after empty workers are dropped, `0 ≤ k_c ≤ 8`. Then:

`commit_cost_ms(c) = 0`, when `k_c = 0`; otherwise `max_j(L_cj) + 2000 × k_c`.

Let `F_c` be the set of failing test numbers and `S_c` the union of tests selected across workers. `miss_c = 1` iff `F_c` is not a subset of `S_c`, else 0. One or more omitted failing tests in a commit still produce one 300-second penalty for that commit.

`simulated_seconds = Σ_c(commit_cost_ms(c) / 1000) + 300 × Σ_c miss_c`  
`run_total_seconds = simulated_seconds + container_CPU_microseconds / 1,000,000`.

The image is run three times; all three must be valid. The score is the middle total, rounded to one decimal using the official half-up formula. Build CPU/time is not charged. Source: official `SCORING.md`.

## Important research boundaries

- NameRTS reports 99.6% commit-level safety on its own 500-commit, 10-project affected-test-file benchmark. This is not 100%, not sqlglot evidence, and not the RWX failing-test ground truth.
- NameRTS uses per-test accessed-name metadata and invocation information. Their use in RWX must be checked against the event's permitted baseline artifact rules before adoption.
- PyCG reports high precision but materially lower recall in its benchmark; do not use an incomplete call graph as an exclusion oracle.
- File-level, coverage and fixture maps are useful evidence but do not prove semantic non-dependence when a relationship is absent.
- The exact scorer and local sample answer labels may be used for evaluation only; never embed patch-to-failing-test answers or edit-kind lookup tables in the product.

## Phase 2 go/no-go gates

1. Reproduce the official sample scorer and validate output contract.
2. Establish a full-suite / conservative baseline and record exact score, CPU, wall time, memory and artifact size.
3. Measure A–G ablations on a fixed train/held-out commit split.
4. Record missed-failing-test **commits**, not only number of omitted tests.
5. Only consider pruning when held-out evidence shows zero misses and a score improvement; this is necessary evidence, not a proof of final safety.
6. Tune `k=1..8` and LPT/greedy assignments with measured container CPU.
7. Preserve determinism and all three valid scorer runs.

## Unresolved gates

- Confirm exact Python version / bytecode compatibility in the official build image.
- Confirm what baseline-run instrumentation is permitted beyond named coverage/import/fixture maps.
- Confirm whether any per-test runtime name/access metadata is allowed.
- Inspect the actual starter archive and scorer in Phase 2 before finalizing parser, schemas, or data structures.

**P07 conclusion:** The recommended experiment target is G, built from D + E + F, with C-style static name propagation only where it can be implemented conservatively and legally. The preferred architecture is a hypothesis awaiting official-scorer validation, not a claimed winning implementation.
