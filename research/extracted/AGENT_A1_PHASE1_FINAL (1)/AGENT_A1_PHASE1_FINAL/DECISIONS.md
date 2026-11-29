# NAMAZU_RESEARCH_01 — Cumulative Decision Ledger

**Project:** RWX Blast Radius — Winning Architecture
**Phase:** Phase 1 — Complete
**Last Updated:** 2026-11-21

---

## D01-D10: Competition Strategy (P01-P03)

- D01: RWX Blast Radius is the exclusive competition target
- D02: Score optimization over safety is the winning strategy (1 miss = 300s penalty)
- D03: Baseline score 1,614.1s is the reference; target is < 500s
- D04: Official rules permit coverage-based selection, import analysis, and static AST analysis
- D05: Prohibited techniques: patch-to-test lookup tables, ML on sample commits
- D06: Python standard library only at runtime; build-time deps allowed
- D07: Pre-built dependency maps are compliant if derived from baseline only
- D08: Function-level coverage is the default granularity; line-level only if E8 shows > 5% gap
- D09: 2 CPU / 4 GB RAM / 3 min runtime / 64 MB tmp / 20 MB repo size limits are non-binding
- D10: Docker build must complete within 10 minutes; pre-built maps are the solution

## D11-D20: Architecture Selection (P07)

- D11: Architecture D (Hybrid Coverage-Graph Selection) is the primary selection mechanism
- D12: Architecture E (Uncertainty-Aware Fallback) is mandatory for safety
- D13: Architecture F (Dynamic Worker Scheduling) is the primary scheduling mechanism
- D14: Combined D+E+F is the recommended winning architecture
- D15: Architecture A (Conservative File+Coverage) is Backup 1
- D16: Architecture C (NameRTS-only) is Backup 2
- D17: All Tests + 1 Worker is the Emergency Backup (Backup 3)
- D18: Monotonic union selection preserves safety: adding layers never removes tests
- D19: Per-commit independent processing is the runtime model
- D20: Build-time map generation, runtime map query is the execution model

## D21-D30: Component Design (P08)

- D21: M1 (Input Validator) validates patches/ directory and tests.json existence
- D22: M2 (Patch Parser) extracts changed files, functions, and lines from unified diffs
- D23: M3 (Change Intelligence) classifies risk as LOW/MEDIUM/HIGH/CRITICAL
- D24: M4 (Graph Engine) loads and queries precomputed dependency maps
- D25: M5 (Impact Analyzer) propagates changed elements to affected tests via graph queries
- D26: M6 (Test Selector) computes monotonic union of all layer results
- D27: M7 (Fallback Engine) adds tests based on risk classification
- D28: M8 (Worker Scheduler) assigns tests to workers using greedy LPT bin-packing
- D29: M9 (Output Serializer) writes valid JSON Lines to stdout
- D30: M10 (Output Validator) validates every output line before writing

## D31-D40: Data Structures (P08)

- D31: coverage_map.json: function -> [test_id] mapping from pytest-cov
- D32: import_graph.json: module -> [imported_module] with reverse index
- D33: name_rts_graph.json: code_element <-> name bipartite graph (DEFINES/USES edges)
- D34: call_graph.json: caller -> [callee] with reverse reachability
- D35: fixture_map.json: fixture -> [test_id] mapping
- D36: risk_thresholds.json: calibrated risk level boundaries
- D37: ChangeSet dataclass: changed_files, changed_functions, changed_lines, new_files, risk_level
- D38: ImpactResult dataclass: coverage_tests, import_tests, name_rts_tests, call_graph_tests
- D39: All maps loaded once at startup, cached in memory
- D40: JSON is the serialization format for all maps (compact, stdlib-only)

## D41-D50: Algorithm Design (P08)

- D41: Coverage query: changed_function in coverage_map -> all executing tests
- D42: Import query: changed_module in import_graph -> all importing tests (transitive)
- D43: NameRTS query: changed_function name -> propagate through DEFINES/USES edges
- D44: Call graph query: changed_function -> reverse reachability to test functions
- D45: Fallback: CRITICAL -> all tests; HIGH/MEDIUM -> all tests in changed modules
- D46: Greedy LPT: sort tests by duration descending, assign to least-loaded worker
- D47: Dynamic worker count: w* = argmin(makespan + 2000*w) for w in 1..min(8,n)
- D48: Deterministic tie-breaking: lowest test ID first, lowest worker index first
- D49: Integer arithmetic for all cost calculations (durations in milliseconds)
- D50: Global exception handler: any error -> select ALL tests for that commit

## D51-D60: Build Pipeline (P08)

- D51: Coverage recording uses pytest-cov with dynamic contexts (per-test)
- D52: Import graph built via AST parsing of all Python files
- D53: NameRTS graph built via AST name extraction and DEFINES/USES classification
- D54: Call graph built via AST Call node extraction with qualified name resolution
- D55: Fixture map built via AST parsing of conftest.py and test files
- D56: Risk thresholds calibrated on 30 sample commits (change features vs outcomes)
- D57: All build scripts use Python standard library + pytest (build-time only)
- D58: Build artifacts are JSON files committed to the repository
- D59: Build time target: 12-20 minutes locally; Docker build uses pre-built maps
- D60: Map validation script checks schema correctness and referential integrity

## D61-D70: Red Team Corrections (P10)

- D61: Call graph layer is DROPPED (PyCG 49% edge detection insufficient for Python)
- D62: NameRTS simplified to Basic Name Index (no propagation, no pruning)
- D63: Fallback thresholds made MORE aggressive (HIGH: 3+ files/50+ lines; MEDIUM: 2+ files/10+ lines)
- D64: Core module list EXPANDED to include helper.py, util.py, base.py, decorator files
- D65: Decorator change detection ADDED (explicit AST analysis for decorator definitions)
- D66: Dynamic feature pattern detection ADDED (getattr, importlib, eval, setattr, etc.)
- D67: Class hierarchy tracking ADDED (parent class changes propagate to child class tests)
- D68: Fixed 1-worker scheduling is the DEFAULT (dynamic LPT conditional on E16)
- D69: 7-agent hierarchy COLLAPSED to 3 roles (Implementer, Validator, Submitter)
- D70: All maps PRE-BUILT locally and committed (Docker build only copies files)

## D71-D80: Experiment Design (P09)

- D71: E0 (Baseline Reproduction) is the FIRST blocking experiment
- D72: E5 (Selection Correctness) is the MOST IMPORTANT experiment (zero misses target)
- D73: E14 (Fallback Ablation) is the CRITICAL safety test
- D74: E16 (Worker Scheduling) determines if dynamic LPT is worth implementing
- D75: P0 experiments must pass before first submission
- D76: P1 experiments optimize score after safety is proven
- D77: P2 experiments refine thresholds and validate generalization
- D78: All unexecuted experiments have status PLANNED, never COMPLETED
- D79: Central benchmark ledger records all experiment results with standardized fields
- D80: Experiment results drive architecture decisions, not intuition

## D81-D90: Safety and Compliance (P09-P10)

- D81: Zero missed failing tests is the ONLY non-negotiable target
- D82: One miss costs 300,000,000ms = 5,000x typical no-miss score
- D83: Over-selection is always safer than under-selection
- D84: Break-even probability for fallback is 0.17% (select 100 tests to prevent 1 miss)
- D85: All precomputed maps are compliant (derived from baseline only, no patch-specific data)
- D86: Risk threshold calibration uses general heuristics, not patch-specific optimization
- D87: MIT license required for public repository submission
- D88: No runtime network access; stdlib only at runtime
- D89: Deterministic output required (sorted sets, fixed tie-breaking, integer arithmetic)
- D90: Global exception handler selects ALL tests on any error

## D91-D100: Phase 2 Strategy (P08-P10)

- D91: First submission target: 3-4 hours into Phase 2
- D92: Emergency backup (All Tests + 1 Worker) must be ready before first submission
- D93: Submit early and iterate rather than perfecting before submission
- D94: Monitor leaderboard after every submission
- D95: If first submission shows misses, switch to emergency backup immediately
- D96: If score > 600s, investigate over-selection and relax thresholds
- D97: If score < 500s, optimize precision (drop layers, refine thresholds)
- D98: A working submission at hour 3 is better than a perfect submission at hour 20
- D99: The simplest system that achieves zero misses with a competitive score wins
- D100: Phase 1 is complete. Phase 2 implementation begins now.
