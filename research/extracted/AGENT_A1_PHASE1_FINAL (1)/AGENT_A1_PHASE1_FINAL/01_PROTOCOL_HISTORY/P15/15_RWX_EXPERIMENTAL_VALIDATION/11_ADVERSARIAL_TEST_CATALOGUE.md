# Adversarial Test Catalogue

**Protocol:** P09
**Date:** 2026-11-21
**Status:** PLANNED

---

## 1. Purpose

The adversarial test catalogue defines failure scenarios that could break the selector, cause invalid output, or lead to missed failing tests. Each scenario has a failure mechanism, expected system behavior, correct fallback, and acceptance test. The catalogue ensures the system is robust against edge cases and adversarial inputs.

---

## 2. Adversarial Test Cases

### Category A: Patch Parsing Failures

#### A1: Empty Patch File
**Failure mechanism:** Patch file has zero bytes.
**Expected behavior:** Parse returns empty ChangeSet. No tests selected.
**Correct fallback:** None needed (empty change needs no tests).
**Acceptance test:** Output is valid JSON with empty arrays.
**Compliance:** PERMITTED.

#### A2: Malformed Unified Diff
**Failure mechanism:** Patch file contains random text, not a valid diff.
**Expected behavior:** Parse error caught. Return empty ChangeSet.
**Correct fallback:** Empty selection is safe for unparseable patches (no code changed = no tests needed).
**Acceptance test:** No crash. Valid output.
**Compliance:** PERMITTED.

#### A3: Binary File Diff
**Failure mechanism:** Patch contains binary file diff markers (e.g., "GIT binary patch").
**Expected behavior:** Binary files skipped. Text files processed normally.
**Correct fallback:** None for binary; normal processing for text.
**Acceptance test:** No crash. Valid output.
**Compliance:** PERMITTED.

#### A4: Very Large Patch (10,000+ lines)
**Failure mechanism:** Patch modifies many files with thousands of lines.
**Expected behavior:** Parse completes without memory issues. All changes recorded.
**Correct fallback:** Risk classifier flags as HIGH (many files/lines). All module tests selected.
**Acceptance test:** Completes in < 1 second. Valid output.
**Compliance:** PERMITTED.

#### A5: Patch with File Rename
**Failure mechanism:** Git diff shows file rename ("rename from/to").
**Expected behavior:** Both old and new file paths tracked.
**Correct fallback:** Treat as change to both files.
**Acceptance test:** Changes in renamed file are considered.
**Compliance:** PERMITTED.

#### A6: Patch with Mode Change Only
**Failure mechanism:** File mode changed (executable bit) but content unchanged.
**Expected behavior:** No code changes detected. Empty selection.
**Correct fallback:** None needed.
**Acceptance test:** Empty selection for mode-only change.
**Compliance:** PERMITTED.

---

### Category B: Symbol Resolution Failures

#### B1: Changed Function Not in Coverage Map
**Failure mechanism:** A changed function was never executed in the baseline test suite.
**Expected behavior:** Coverage lookup returns empty. Other layers may catch it.
**Correct fallback:** If no layer catches it, risk classifier should flag based on file/module risk.
**Acceptance test:** Function not in coverage map triggers appropriate fallback.
**Compliance:** PERMITTED.

#### B2: Unresolvable Import
**Failure mechanism:** Import statement uses dynamic or conditional import that cannot be statically resolved.
**Expected behavior:** Import graph does not include the dynamic relationship.
**Correct fallback:** Risk classifier detects dynamic import pattern, flags HIGH.
**Acceptance test:** Dynamic import patterns trigger fallback.
**Compliance:** PERMITTED.

#### B3: Cyclic Import
**Failure mechanism:** Module A imports B, B imports A (cyclic dependency).
**Expected behavior:** Import graph contains cycle. Traversal must handle cycles.
**Correct fallback:** Cycle detection prevents infinite loops. All modules in cycle are considered.
**Acceptance test:** Cyclic imports do not cause infinite loops.
**Compliance:** PERMITTED.

#### B4: Name Collision
**Failure mechanism:** Same name defined in multiple modules (e.g., "parse" in parser.py and helper.py).
**Expected behavior:** NameRTS propagation may over-select due to name ambiguity.
**Correct fallback:** Context-aware pruning reduces false positives.
**Acceptance test:** Name collisions do not cause catastrophic over-selection.
**Compliance:** PERMITTED.

---

### Category C: Graph and Dependency Failures

#### C1: Missing Coverage Map
**Failure mechanism:** coverage_map.json is missing or corrupt.
**Expected behavior:** Coverage layer skipped. Other layers continue.
**Correct fallback:** Import + NameRTS + fallback must compensate.
**Acceptance test:** Selector runs without coverage map. No crash.
**Compliance:** PERMITTED.

#### C2: Missing Import Graph
**Failure mechanism:** import_graph.json is missing or corrupt.
**Expected behavior:** Import layer skipped. Other layers continue.
**Correct fallback:** Coverage + NameRTS + fallback must compensate.
**Acceptance test:** Selector runs without import graph. No crash.
**Compliance:** PERMITTED.

#### C3: Missing NameRTS Graph
**Failure mechanism:** name_rts_graph.json is missing or corrupt.
**Expected behavior:** NameRTS layer skipped. Other layers continue.
**Correct fallback:** Coverage + import + fallback must compensate.
**Acceptance test:** Selector runs without NameRTS graph. No crash.
**Compliance:** PERMITTED.

#### C4: Corrupt JSON in Map
**Failure mechanism:** A map file contains invalid JSON.
**Expected behavior:** JSON parse error caught. Layer skipped.
**Correct fallback:** Remaining layers + fallback compensate.
**Acceptance test:** Corrupt map does not crash selector.
**Compliance:** PERMITTED.

---

### Category D: Output Validation Failures

#### D1: Duplicate Test IDs
**Failure mechanism:** Bug causes same test ID to be added twice.
**Expected behavior:** Validator detects duplicates. Auto-deduplicate or fallback.
**Correct fallback:** Deduplicate automatically.
**Acceptance test:** Output contains no duplicates.
**Compliance:** PERMITTED.

#### D2: Invalid Test ID
**Failure mechanism:** Bug causes a test ID not in tests.json to be selected.
**Expected behavior:** Validator detects invalid ID. Remove or fallback.
**Correct fallback:** Remove invalid IDs, log warning.
**Acceptance test:** All test IDs in output exist in tests.json.
**Compliance:** PERMITTED.

#### D3: Worker Overlap
**Failure mechanism:** Same test assigned to multiple workers.
**Expected behavior:** Validator detects overlap. Reassign or fallback.
**Correct fallback:** Reassign to first worker or rebuild assignment.
**Acceptance test:** No test appears in more than one worker.
**Compliance:** PERMITTED.

#### D4: Empty Workers
**Failure mechanism:** Worker assignment creates empty worker lists.
**Expected behavior:** Validator detects empty workers. Remove them.
**Correct fallback:** Filter out empty workers before output.
**Acceptance test:** No empty worker lists in output.
**Compliance:** PERMITTED.

#### D5: More Than 8 Workers
**Failure mechanism:** Bug causes > 8 workers to be assigned.
**Expected behavior:** Validator detects excess workers. Reduce or fallback.
**Correct fallback:** Merge smallest workers or fallback to fewer workers.
**Acceptance test:** At most 8 workers in output.
**Compliance:** PERMITTED.

#### D6: Missing Field in JSON
**Failure mechanism:** Output JSON missing "test_ids" or "workers" field.
**Expected behavior:** Validator detects missing field. Add with empty values or fallback.
**Correct fallback:** Add missing fields with safe defaults.
**Acceptance test:** All required fields present.
**Compliance:** PERMITTED.

---

### Category E: Scheduling Failures

#### E1: Single Very Long Test
**Failure mechanism:** One test has duration > 10,000ms. Makes it impossible to balance.
**Expected behavior:** Scheduler assigns it to one worker. Other workers get remaining tests.
**Correct fallback:** None — this is optimal.
**Acceptance test:** Long test does not dominate all workers.
**Compliance:** PERMITTED.

#### E2: All Tests Same Duration
**Failure mechanism:** All tests have identical duration.
**Expected behavior:** Greedy LPT distributes evenly.
**Correct fallback:** None — works correctly.
**Acceptance test:** Balanced distribution for uniform durations.
**Compliance:** PERMITTED.

#### E3: Zero-Duration Tests
**Failure mechanism:** Some tests have duration 0ms.
**Expected behavior:** Zero-duration tests can be assigned to any worker without affecting makespan.
**Correct fallback:** None — handled correctly by LPT.
**Acceptance test:** Zero-duration tests do not cause errors.
**Compliance:** PERMITTED.

---

### Category F: System and Resource Failures

#### F1: Memory Pressure
**Failure mechanism:** Maps are larger than expected, causing high memory usage.
**Expected behavior:** Selector still completes within 4 GB limit.
**Correct fallback:** None — maps are designed to be small.
**Acceptance test:** Peak memory < 100 MB.
**Compliance:** PERMITTED.

#### F2: Runtime Timeout
**Failure mechanism:** Selector takes longer than 3 minutes for 30 commits.
**Expected behavior:** Should not happen with current design (< 12 seconds expected).
**Correct fallback:** If approaching timeout, switch to fastest mode (import-only + fallback).
**Acceptance test:** Completes in < 60 seconds even with degraded mode.
**Compliance:** PERMITTED.

#### F3: File Permission Error
**Failure mechanism:** patches/ directory or files are not readable.
**Expected behavior:** Caught by input validator. Fatal error with clear message.
**Correct fallback:** None — cannot proceed without input.
**Acceptance test:** Clear error message, non-zero exit code.
**Compliance:** PERMITTED.

---

## 3. Adversarial Test Summary Matrix

| ID | Category | Crash Risk | Miss Risk | Invalid Output Risk | Priority |
|---|---|---|---|---|---|
| A1 | Empty patch | LOW | LOW | LOW | P1 |
| A2 | Malformed diff | MEDIUM | LOW | MEDIUM | P0 |
| A3 | Binary diff | LOW | LOW | LOW | P1 |
| A4 | Large patch | LOW | LOW | LOW | P1 |
| A5 | File rename | LOW | MEDIUM | LOW | P1 |
| A6 | Mode change | LOW | LOW | LOW | P2 |
| B1 | Not in coverage | LOW | HIGH | LOW | P0 |
| B2 | Dynamic import | LOW | HIGH | LOW | P0 |
| B3 | Cyclic import | MEDIUM | MEDIUM | LOW | P1 |
| B4 | Name collision | LOW | LOW | LOW | P1 |
| C1 | Missing coverage map | LOW | MEDIUM | LOW | P0 |
| C2 | Missing import graph | LOW | MEDIUM | LOW | P0 |
| C3 | Missing NameRTS | LOW | MEDIUM | LOW | P0 |
| C4 | Corrupt JSON | MEDIUM | MEDIUM | LOW | P0 |
| D1 | Duplicate test IDs | LOW | LOW | HIGH | P0 |
| D2 | Invalid test ID | LOW | LOW | HIGH | P0 |
| D3 | Worker overlap | LOW | LOW | HIGH | P0 |
| D4 | Empty workers | LOW | LOW | HIGH | P1 |
| D5 | > 8 workers | LOW | LOW | HIGH | P0 |
| D6 | Missing JSON field | LOW | LOW | HIGH | P0 |
| E1 | Very long test | LOW | LOW | LOW | P1 |
| E2 | Uniform durations | LOW | LOW | LOW | P2 |
| E3 | Zero durations | LOW | LOW | LOW | P2 |
| F1 | Memory pressure | MEDIUM | LOW | LOW | P1 |
| F2 | Runtime timeout | LOW | LOW | LOW | P1 |
| F3 | Permission error | MEDIUM | LOW | LOW | P1 |

---

## 4. Acceptance Criteria

All P0 adversarial tests must pass before first submission:
- A2, B1, B2, C1-C4, D1-D3, D5-D6

All P1 adversarial tests must pass before second submission:
- A1, A3-A5, B3-B4, D4, E1, F1-F3

All P2 adversarial tests should pass if time permits:
- A6, E2-E3
