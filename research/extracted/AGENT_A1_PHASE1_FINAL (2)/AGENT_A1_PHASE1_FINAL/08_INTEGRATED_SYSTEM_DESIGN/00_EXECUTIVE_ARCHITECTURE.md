# P08 — Integrated RWX System Architecture

**Agent:** A1 — Independent Competition Selector & Strategic Analyst  
**Protocol:** P08 v1.0  
**Status:** Architecture blueprint; not implemented or benchmarked  
**Target:** RWX — Blast Radius

## Executive decision

Adopt a **staged, compliance-gated G-Lite architecture**. The first executable candidate is permitted-map baseline + categorical fallback + virtual-worker scheduling (**A + E + F**). Add baseline AST/symbol/name analysis only after the organizer's permission boundary is clear and only if an ablation experiment demonstrates net score improvement without new held-out misses. Do not ship unapproved per-test dynamic name traces, patch-to-answer tables, or edit-kind-to-failing-test mappings.

The architecture separates:
1. **Build-time intelligence and metadata generation** — pinned sqlglot source characterization and generation of permitted baseline maps.
2. **Runtime selection engine** — deterministic patch parsing, evidence union, risk widening, selection, virtual-worker assignment and strict JSON serialization.
3. **Development-time agentic environment** — model council, skills, harnesses, research, memory and Git/task orchestration. This environment does not run inside the scorer container.

## Evidence boundary

This P08 blueprint is based on the A1 cumulative dossier P01–P07 Rev2, including the official RWX page/SCORING.md extraction, P07 architecture portfolio, score formalization, compliance register, research findings and P06 operating blueprint. The other six agents' independent P01–P07 dossiers were not supplied in this branch. Their conclusions are therefore **not** represented as reviewed or integrated. The central orchestrator should reconcile those dossiers before final architecture lock.

Evidence labels:
- **VERIFIED:** directly stated in official RWX challenge page or SCORING.md.
- **RESEARCH-SUPPORTED:** supported by research, with transfer limitations.
- **ARCHITECTURAL DECISION:** chosen from available evidence and constraints.
- **HYPOTHESIS:** requires Phase 2 experiment.
- **UNRESOLVED:** needs official clarification or local starter inspection.

## Official problem and objective

Each independent unified patch is against sqlglot commit `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`. Runtime inputs are `/data/commits/<id>.patch` and `/data/tests.json`. For every commit, output one JSON line containing exactly `commit` and `workers`.

For commit `i`, let `d_t = round(seconds_t × 1000)` in integer milliseconds, `W_i` be the non-empty virtual worker lists, `k_i = |W_i| ≤ 8`, and `L_ij` the sum of test durations in worker `j`. Let `B_i = max_j L_ij` or zero when there are no workers. Let `m_i=1` if at least one failing test is absent from the selected union, else zero.

`C_i = B_i / 1000 + 2 k_i + 300 m_i`  
`RunTotal = Σ_i C_i + CPU_seconds`

CPU time is user + system CPU for every process in the submitted container from start to exit. Build time is not charged. Three executions must all be valid; the middle total is rounded to one decimal, halves up. Lower is better.

## End-to-end architecture

### Build time
- Verify pinned source and toolchain.
- Inventory source, tests, imports and fixtures.
- Generate only clearly permitted baseline coverage/import/fixture maps.
- Store provenance, source hash, schema version and checksums.
- Keep all answer labels and sample ground truth outside runtime artifacts.
- Treat AST/symbol/name artifacts as gated/optional until permission is clarified.

### Runtime
- Validate input inventory and metadata compatibility.
- Parse each patch independently.
- Convert changes into normalized paths, hunk spans and categorical risk flags.
- Gather positive candidates from permitted coverage, import, fixture and direct test-path evidence.
- Optionally add AST/name graph evidence only when enabled by a compliance decision.
- Never prune authoritative positive evidence merely because another map is silent.
- Widen on parser failure, unsupported paths, global/dynamic behavior, metadata mismatch or unexplained empty candidates.
- Deduplicate valid test numbers.
- Schedule the fixed selected set by deterministic LPT for each `k=1..min(8,n)`, choose the minimum `max_load_ms/1000 + 2k`.
- Validate and serialize exactly one JSON line per commit; logs only to stderr.

## Primary and backup

**Primary design:** G-Lite staged conservative hybrid. Stage 0 A + E + F is the first valid candidate. Stage 1 adds AST span mapping only after compliance review. Stage 2 adds a lightweight NameRTS-inspired graph only after an independent test and ablation. D1 evidence union is preferred over D2 intersection/pruning. D2 remains an experiment-only branch.

**Backup design:** A + E + F: permitted baseline maps, monotone categorical fallback, deterministic worker scheduling. It is simpler, more auditable, and avoids the compliance uncertainty of extended static metadata.

## Phase 2 first actions
1. Open and inspect official starter archive locally; confirm actual commands and scorer code.
2. Reproduce starter `make sample` score and capture exact environment.
3. Build A + E + F only; use local answers solely inside local evaluator, never runtime artifacts.
4. Add validator for every JSON line and all commit/test IDs.
5. Measure median-of-three total, simulated score, misses, selector CPU, wall time, memory and artifact size.
6. Add AST/name stages behind flags and compare via held-out/leave-one-change-kind-out ablations.
7. Retain complexity only if official score or documented safety envelope improves.

## Non-claims
No product code was written, no starter was executed, no Phase 2 benchmark has been run, no performance gain is claimed, and no AST/name metadata has been determined officially permitted beyond explicit coverage/import/fixture examples.
