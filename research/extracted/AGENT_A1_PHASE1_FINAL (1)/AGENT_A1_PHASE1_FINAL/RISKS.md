# NAMAZU_RESEARCH_01 — Cumulative Risk Register

**Project:** RWX Blast Radius — Winning Architecture
**Phase:** Phase 1  Complete
**Last Updated:** 2026-11-21

---

## R01-R10: Competition and Strategy Risks

- R01: One missed failing test costs 300,000,000ms — more than 5,000x typical no-miss score. This is the single highest-consequence risk.
- R02: Over-selection inflates score; under-selection causes catastrophic miss penalty. The balance is critical.
- R03: Official scoring interpretation may differ from our understanding. E0 (baseline reproduction) is the validation.
- R04: Docker build timeout (10 min) may prevent submission if maps are generated during build.
- R05: Runtime limits (3 min / 4.5 min) are generous but must be verified with actual measurements.
- R06: Repository size limit (20 MB) is non-binding but must be checked before submission.
- R07: Network restrictions at runtime require stdlib-only selector implementation.
- R08: Read-only filesystem at runtime means no caching or temp files.
- R09: CPU limit (2 cores) is non-binding for single-threaded selector but must be respected.
- R10: Memory limit (4 GB) is non-binding (expected < 50 MB) but must be verified.

## R11-R20: Architecture Risks

- R11: Coverage map may not include all functions if baseline test suite has gaps. Fallback must handle uncovered functions.
- R12: Import graph may miss transitive dependencies if closure is not computed. Reverse index must be precomputed.
- R13: NameRTS pruning without multi-revision traces may filter true dependencies. CORRECTED: NameRTS simplified to Basic Name Index (no pruning).
- R14: Call graph is fundamentally incomplete for Python (49% edge detection per PyCG). CORRECTED: Call graph layer DROPPED.
- R15: Dynamic Python features (imports, getattr, eval) bypass all static analysis. Risk classifier must detect patterns.
- R16: Decorator changes may not be caught by coverage if decorator definition is not executed. CORRECTED: Decorator detection ADDED.
- R17: Inheritance changes affect child class tests that may not directly execute parent methods. CORRECTED: Class hierarchy tracking ADDED.
- R18: New files are not in coverage map. CORRECTED: New file detection ADDED.
- R19: File renames may be treated as deletion + addition, losing change tracking. Patch parser must detect renames.
- R20: Threshold calibration on 30 sample commits may overfit. Cross-validation and conservative defaults required.

## R21-R30: Implementation Risks

- R21: Build scripts may fail due to environment differences (Python version, pytest version).
- R22: Coverage recording may take longer than expected on the full sqlglot test suite.
- R23: AST parsing for 4 graph layers may have edge cases with Python syntax features.
- R24: Map JSON files may become corrupt or invalid. Validation script must check integrity.
- R25: Patch parser may fail on unusual diff formats. Fallback to safe mode required.
- R26: Worker scheduler may produce invalid output (overlap, empty workers, > 8 workers). Validator must catch these.
- R27: Serializer may produce non-deterministic output if sets/dicts are not sorted. Explicit sorting required.
- R28: Global exception handler may mask bugs. Logging must capture exception details for debugging.
- R29: Unit tests may not cover all edge cases. Synthetic patch testing is supplementary validation.
- R30: Integration between modules may have interface mismatches. Explicit contracts required.

## R31-R40: Experiment and Validation Risks

- R31: E0 (baseline reproduction) may fail if official starter differs from documentation.
- R32: E5 (selection correctness) may reveal misses that require architecture changes.
- R33: E14 (fallback ablation) may prove fallback is essential but also over-conservative.
- R34: E16 (worker scheduling) may show dynamic LPT saves less than expected (< 20s).
- R35: Sample commits may not represent all change types in final evaluation.
- R36: Build timeout risk is HIGH if maps are generated during Docker build. CORRECTED: Pre-built maps adopted.
- R37: Determinism validation (E24) may reveal non-deterministic behavior from os.walk() or set iteration.
- R38: Docker reproducibility (E26) may fail due to base image differences or environment issues.
- R39: Synthetic patch testing (E10) may not cover all edge cases.
- R40: Performance profiling (E18-E20) may reveal unexpected bottlenecks.

## R41-R50: Agentic and Process Risks

- R41: 7-agent hierarchy may cause role confusion and slow development. CORRECTED: Collapsed to 3 roles.
- R42: Context window limitations may cause critical information loss during compaction.
- R43: Skill activation errors may block tasks at critical moments.
- R44: Tool permission errors may prevent necessary operations.
- R45: Duplicate implementation by different agents may cause conflicts.
- R46: First submission may score poorly, requiring significant changes under time pressure.
- R47: Time running out with no competitive submission is a catastrophic risk.
- R48: Emergency backup (All Tests + 1 Worker) must be ready at all times.
- R49: Over-engineering the architecture may consume time better spent on experiments.
- R50: The red team may have missed failure modes not covered in the adversarial catalogue.

## R51-R60: Compliance and Legal Risks

- R51: Risk threshold calibration may be interpreted as using sample answers to optimize.
- R52: Precomputed maps may be questioned as containing test-specific information (they do not).
- R53: MIT license must be included in the submitted repository.
- R54: Third-party dependency licenses must be compatible (all are MIT/Apache/PSF).
- R55: No code may be copied from third-party repositories without proper attribution.
- R56: Output validation failure on a single commit invalidates the entire submission.
- R57: Non-deterministic output may cause score inconsistency across runs.
- R58: Prohibited techniques (lookup tables, ML on samples) must be strictly avoided.
- R59: Public repository availability must be ensured for submission.
- R60: All research algorithm reimplementations must be from published descriptions, not copied code.
