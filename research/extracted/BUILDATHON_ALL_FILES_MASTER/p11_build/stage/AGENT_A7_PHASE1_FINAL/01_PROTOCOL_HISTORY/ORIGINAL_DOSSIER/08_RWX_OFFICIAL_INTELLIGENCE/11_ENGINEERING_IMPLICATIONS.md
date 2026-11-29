# 11 — ENGINEERING IMPLICATIONS: MODES, SKILLS, AND PROBLEM CLASSES FOR RWX

P02 v2.0 FILE 11 | AGENT A1 | 2026-11-21 | Analysis and relevance mapping only — no product design (Phase 2 boundary respected).

## 1. Problem-class map (P02 Section 10) with literature anchors

| Problem class | Fit to RWX | Evidence/anchor | Confidence |
| --- | --- | --- | --- |
| Regression test selection (RTS) | THE core class | Ekstazi (Gligoric et al., ICSE 2015): file-level dynamic dependency tracking; 32% avg end-to-end reduction, 54% on long suites [S017 search pointers; PDFs queued for P05] | pointer-verified |
| Test impact analysis (industry form of RTS) | Direct | Same literature family; STARTS framework compares RTS approaches [S017] | pointer-verified |
| Change impact analysis | Direct — patch -> changed symbols -> impacted tests | Standard SE technique; maps to permitted pinned-commit maps | established technique (source reading queued P05) |
| Static program analysis | Supporting — AST/import graphs of pinned sqlglot | sqlglot is a Python AST-heavy codebase; import graphs cheap | established |
| Dependency analysis | Core substrate of the permitted maps | officially named "coverage, imports, fixtures" [S002 L47] | VERIFIED (permission) |
| Test prioritization | Secondary — order inside workers does not affect cost (any order allowed [S005 L21]) | scoring model | VERIFIED-irrelevant |
| Test scheduling / resource-constrained parallelism | The worker split = makespan minimization with 2 s per-machine startup: LPT-style bin packing on predicted loads | cost model (02) | VERIFIED arithmetic |
| Runtime-aware scheduling | Worker count from predicted load; w* = sqrt(L/2s) | cost model | VERIFIED arithmetic |
| Risk-aware optimization | The 300 s asymmetry makes this a risk-calibration problem, not pure minimization | S002 L21-L22 | VERIFIED |
| Conservative vs aggressive selection | Explicit tension; near-frontier play is conservative-with-precise-maps | 02 consequences; 05 | INFERENCE |

Tension analysis (P02 Section 10): fewer tests saves d(t) but risks 300 s per miss;
worker count trades parallelism (max-load term) against 2 s fees; CPU spent analyzing is
score paid. The optimum is a calibrated risk policy, not maximal aggression — and the
final's unseen kinds punish overfit aggression structurally.

## 2. Seven-mode relevance for RWX (P02 Section 12)

| Mode | RWX relevance | Note |
| --- | --- | --- |
| 1 Council of Kangs | HIGH for strategy/hypothesis review | independent model opinions on selector policy + P10 red-team |
| 2 Hierarchical orchestration | HIGH during Phase 2 build | bounded tasks: map generation, selector, packing, audit package |
| 3 Research integration | HIGH | RTS literature (Ekstazi et al.) -> implementable advantages |
| 4 Skills inventory | MODERATE | see tier table below; no product-time skill inclusion |
| 5 Harness engineering | HIGH dev-time | local scorer loop, map regeneration, submission gating, feedback capture (miss counts) |
| 6 Graph engineering | HIGHEST — this track is graph-native | import graph + coverage map + test-module bipartite graph + reachability; all inside 2 CPU/4 GB/3 min, CPU-charged |
| 7 Dual-layer integration | CRITICAL wall | product = maps + selector only; everything else (agents, papers, harness) stays dev-time; CPU-charging makes product minimalism a score strategy |
| F8 Memory/state | HIGH | dossier + ledgers (this system); plus product-side versioned map provenance |
| F9 Deterministic orchestration | MODERATE | submission pipeline state machine (build->validate->submit->record) |

## 3. 30-skill inventory — RWX relevance tiers (catalogue-only; nothing activated)

CORE for RWX Phase 2 (dev-time): 7 REA (paper integration), 8 Graphify (graph
construction/visualization), 13 gstack (large-codebase context), 10 Understand Anything
(sqlglot comprehension), 15 Claude-Mem + 16 Headroom (long-run context), 17 GSD + 18
BMAD Method (task DAG discipline for the build sprint).
SUPPORT: 1 Superpowers, 3 ECC (engineering checks), 6 Agent Skills, 14 Caveman (context
compression), 2 Matt Pocock Skills (Python/TS practice), 5 Ponytail (verify at P04),
24 Diagram Design + 23 PPT Master (handoff artifacts only).
EXCLUDED for RWX: 4 Karpathy Skills (no ML training relevant inside 2-core product),
9 Agent Reach + 12 Last 30 Days (research-collection lane — P03/P05 use only),
11 Career Ops, 19-22 design cluster, 25 Anthropic Skills (report lane), 26-30
video/writing/marketing cluster.
Activation cost/benefit and actual functionality remain UNVERIFIED until P04 executes
its capability mapping (catalogue != installation; no skill activated at P02).

## 4. Hard engineering implications carried into Phase 2 (summary of this protocol's findings)

1. Build-time/free vs run-time/charged is THE architectural axis (S005 L33).
2. Miss asymmetry (300 s) -> calibrated conservatism; no-op detection is the single
   biggest lever on the sample set (12/30) [kit answers.json].
3. Worker count must be computed per commit from predicted load (2 s fees; w* formula).
4. Determinism across the 3 scored runs is a validity requirement, not a preference.
5. Environment parity: pinned base-image digest labels outcomes; live test signals must
   match it (kit Dockerfile).
6. Audit-readiness (derivation chains, provenance, grep-clean) is a design requirement
   because "top entries are read" [S002 L47].
7. Earliness owns ties within 1 s of the best in the final [S002 scoring table] — a
   defensible submission should land early; refinement follows.
8. Submission budget (1/hour, rejections burn slots, one queued at a time) makes the
   pre-submission validation checklist (04) mandatory machinery.
