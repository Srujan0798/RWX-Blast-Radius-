# 04 — Seven-Agent Responsibility Architecture (Phase 2)

Agent CPX · P04 v1.0 · 2026-11-21 ~10:45 UTC

## Interpretation
The protocol names **12 roles in 3 tiers**: 4 senior, 4 specialist, 4 execution. It asks for a **seven-agent** architecture. I map the 12 roles onto 7 agents. Each agent owns a **disjoint set of paths**, so parallel agents cannot overwrite each other. The mapping is my proposal (RECOMMENDED). Model tiers follow 03, with candidates UNTESTED.

## The seven agents

| ID | Agent | Roles covered (protocol names) | Tier | Owns (write access) | Reads | Model tier (03) |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | **Orchestrator / Architect** | Strategic architect + Technical planner | Senior | `PLAN.md`, `DECISIONS`, task DAG, merges to `main` | everything | Top (Claude Opus 5.5, current orchestrator) |
| A2 | **Critical Reviewer / Research Authority** | Critical reviewer + Research authority | Senior | `reviews/`, `COMPLIANCE.md` (review sections) | everything, no product writes | Top, **different model family from A1** |
| A3 | **Static-Analysis & Graph Engineer** | Static-analysis specialist + Graph engineer | Specialist | `tools/build_maps/`, `maps/` (generated) | sqlglot@eb11aec, tests | Mid |
| A4 | **Algorithm Engineer** | Algorithm engineer | Specialist | `selector/decide.py`, `selector/pack.py` | maps schema, scorer | Mid (Top for design reviews) |
| A5 | **Performance & Benchmark Ops** | Performance specialist + Benchmark operations | Specialist + Execution | `bench/`, `Dockerfile`, timing reports | image, selector | Fast + scripts |
| A6 | **Testing / Corpus Engineer** | Testing | Execution | `corpus/` (mutant specs, labels), `eval/` | sqlglot, selector (read-only) | Mid for the catalogue, Fast for runs |
| A7 | **Coding & Documentation** | Coding + Documentation | Execution | `selector/io.py` (parser, validator, emit), `README.md`, `LICENSE` | contracts 08/03–04 | Mid/Fast |

## Responsibilities in detail

| Agent | Phase 2 deliverable | Acceptance test (objective) | Must not |
| --- | --- | --- | --- |
| A1 | DAG, protocol gates, final-commit choice (G3) | every DAG node has an owner and a passing acceptance test before merge | write product code during a gate review |
| A2 | G1/G2/G3 reviews; compliance audit vs 08/06; research-to-rule checks (08) | each finding is tagged with evidence; accepted findings change a test or a rule | vote; edit product files |
| A3 | import graph, symbol index, fixture-consumer map, coverage map (line/file → tests), build provenance | rebuilt maps byte-identical (E-P4-1 method); size ≤ budget; no patch/commit fingerprints | ship Graphify INFERRED edges; key anything by edit kind (P3) |
| A4 | decision layer (include, fallback, D-11 never-empty-on-unknown) and packer (D-10 fill-to-max-load, exact over 1–8 workers) | held-out misses = 0 at the lowest seconds; packer equals brute force on small cases | use labels as a lookup table (P1–P4) |
| A5 | image (stdlib only), CPU timing on native x86, emulated correctness on Mac | stdout identical under `--platform linux/amd64 --cpus 2 --memory 4g --network none --read-only --user nobody`; CPU per commit measured on x86 | report Mac-emulated timings as score estimates |
| A6 | mutant catalogue (≥ 12 kinds, ≥ 200 mutants, E-P3-1), labeller, held-out split | 10 % of mutants re-labelled with identical results; kinds include ones rare in the sample | let selector authors see the held-out split before freeze |
| A7 | input parser, output validator, emit, README, MIT LICENSE, reused-code notice | 11-point emit checklist (08/04) passes; README lists the techniques used | add dependencies beyond stdlib |

## Parallel-safety analysis

| Pair | Can run in parallel? | Why / interface |
| --- | --- | --- |
| A3 ∥ A6 | **Yes** | both read the pinned sqlglot; A3 writes `maps/`, A6 writes `corpus/` |
| A3 ∥ A7 | **Yes** | interface = the maps JSON schema, frozen at DAG node N2 |
| A4 ∥ A7 | **Yes** | interface = `decide(patch_info, tests, maps) -> selection` and `pack(selection) -> workers` signatures, frozen at N2 |
| A4 → A6 eval | Sequential per iteration | A4 needs labelled corpus results; A6 provides `eval/run.py` |
| A5 ∥ A3/A4 | **Yes** for the image skeleton; sequential for final timing | timing needs the candidate |
| A2 ∥ everyone | **Yes** | read-only; findings go to `reviews/` |
| A1 merges | Serial | only A1 merges to `main`, after the acceptance test |

## Conflict prevention
1. **Path ownership.** Each agent's harness profile allows writes only under its paths. A `PreToolUse` hook denies other writes (exit 2 / `permissionDecision: deny`, S-077).
2. **Isolation.** Each specialist or execution agent works in its own git worktree (`isolation: worktree`, S-076). Merges go through A1.
3. **Frozen interfaces.** The maps schema and the function signatures are fixed at node N2 (07 §8). Changing them needs an A1 decision record.
4. **Single source of truth.** Repo `main` + `DECISIONS.md`. Agents start every task by reading `PLAN.md` at the current `main` commit (01 §8).
5. **Blind held-out split.** A6 holds the held-out mutant labels. A4 sees only aggregate miss counts until freeze, which prevents overfitting through repeated looks (09/09 F-1..F-5).

## Agent output validation
| Output type | Validator |
| --- | --- |
| Code | unit + property tests (A7/A4), determinism test (5 runs) |
| Maps | rebuild hash equality; schema check; spot-check vs Graphify (E-P4-2) |
| Corpus labels | double labelling of a 10 % sample |
| Claims in docs | must cite an S-ID or an experiment file; A2 rejects untagged claims |
| Timing claims | must come from `bench/` scripts on native x86 (09) |

## Shared state
Repo files only. There is no shared vector memory or agent-private memory as source of truth. Optional harness memory (S-076 `memory` field) may hold personal notes and is never cited.
