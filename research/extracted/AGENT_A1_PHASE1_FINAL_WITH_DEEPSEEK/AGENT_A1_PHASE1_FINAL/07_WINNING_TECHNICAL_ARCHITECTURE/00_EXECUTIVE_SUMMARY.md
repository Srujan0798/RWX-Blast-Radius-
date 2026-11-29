# P07 v2 — Executive Summary: RWX Winning Technical Hypotheses

**Agent:** A1 — Independent Competition Selector & Strategic Analyst  
**Target:** RWX — Blast Radius  
**Protocol version:** P07 v2, based on the revised user-supplied P07 protocol  
**Status:** Architecture hypotheses and experiment designs only; no implementation or benchmark execution.

## Executive finding

The strongest *candidate* is a staged **G-Lite Conservative Hybrid**:

1. Establish a conservative file/coverage/import/fixture baseline.
2. Add a baseline-derived Python AST index for changed-span mapping.
3. Add a lightweight definition/use name graph only if it improves held-out selection efficiency without introducing misses.
4. Union positive dependency evidence rather than intersecting incomplete signals.
5. Widen selection on unresolved/dynamic/global changes using categorical fallback rules.
6. Treat worker partitioning as a separate deterministic optimization over the selected set.
7. Measure the selector's own CPU cost and include it in the official score.

This is a testable hypothesis, not an established winner. Architecture A remains the simple comparator and safe fallback. Architecture E is the safety controller. Architecture F is an orthogonal scheduling layer, not a test detector.

## Critical scoring insight

For commit `i`, let `S_i` be the union of selected tests across all workers, `F_i` the tests that fail on that commit, `k_i` the count of nonempty workers, and `L_ij` worker `j`'s integer-millisecond load:

`commit_cost_i = max_j(L_ij)/1000 + 2*k_i + 300*I(F_i ⊄ S_i)`

with zero worker cost when no test is selected. The run's simulated total is the sum of commit costs; whole-container user+system CPU seconds are then added. The image is run three times; all runs must be valid and the middle total is rounded to 0.1 seconds (half-up). These semantics are taken from the official scoring document.

The miss indicator is per commit: missing one or several failing tests on the same commit incurs one 300-second penalty for that commit. This discontinuity means a high-recall but still-missing selector may lose to a broader selector.

## Recommended architecture families to compare in Phase 2

| Candidate | Role | Main strength | Main risk |
|---|---|---|---|
| A — Conservative baseline | Comparator / fallback | Simplicity, auditable broad maps | Low selectivity |
| B — AST/symbol impact | Static refinement | Fine-grained changed-span mapping | Dynamic Python gaps |
| C — Name graph | Research-inspired refinement | Avoids relying on a complete call graph | Metadata/pruning assumptions |
| D1 — Safety union hybrid | Positive-evidence combiner | Independent evidence widens, not narrows | Candidate explosion |
| D2 — Selective corroboration | Experimental precision path | Can reduce over-expansion | Unsafe intersection if used as exclusion |
| E — Categorical uncertainty controller | Safety policy | Broadens on ambiguity without fake probabilities | Conservative fallbacks may cost much |
| F — Worker scheduler | Orthogonal optimizer | Optimize `makespan + 2k` | Does not identify failing tests |
| G — Incremental hybrid | End-to-end candidate | Combines permitted maps, AST/name evidence, fallback, scheduler | Complexity and compliance burden |
| G-Lite — staged G | Primary Phase 2 hypothesis | Adds complexity only after measured gains | Must earn each stage |

## Architecture decision

**Primary experiment:** G-Lite, implemented incrementally from A and D1, with E as the selection safety policy and F as an independent scheduler.

**Backup:** A + E + F — the conservative file/coverage/import/fixture selector with uncertainty fallback and optimized worker partitioning.

**Optional precision experiment:** D2, only as a controlled variant. It must never prune a test selected by an authoritative positive signal unless a separate, demonstrably sound rule justifies the exclusion.

## Non-negotiable boundaries

- Never embed patch-to-failing-test or edit-kind-to-failing-test lookup answers.
- Use sample answers only in local evaluation, never in runtime code or committed lookup tables.
- The official page explicitly names coverage, import and fixture maps as permitted baseline-derived artifacts.
- Fine-grained AST/name/bytecode metadata beyond those named maps is marked **clarification required** until the organizer's rules are interpreted or confirmed.
- No runtime network dependency.
- No product-time LLM, agent swarm, MCP, skill registry or remote API.
- No claimed score improvement until measured with the official local scorer and repeated in the official runtime.

## P07 output

This dossier contains seven architecture families, two materially different hybrid variants, the exact optimization model, data structures, pseudocode, diagrams, a weighted architecture scorecard, compliance analysis, red-team cases and Phase 2 experiment designs.
