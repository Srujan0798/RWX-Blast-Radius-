# Architecture Corrections

**Protocol:** P10
**Date:** 2026-11-21
**Classification:** RED TEAM — REQUIRED ARCHITECTURE CHANGES

---

## 1. Purpose

The red team has identified specific corrections that must be applied to the P08 architecture before Phase 2 implementation begins. These corrections address the disagreements resolved in the Council Disagreement Register (P10-14) and the failure modes identified in the FMEA Register (P10-11).

---

## 2. Correction C1: Drop the Call Graph Layer

**Original Design (P08):** Layer 4 of the hybrid selection used a call graph built from AST Call nodes as a supplementary precision layer.

**Red Team Finding:** PyCG research shows only 49% call edge detection for Python. Dynamic dispatch, decorators, and callbacks are inherently missed. The call graph adds build complexity, runtime code, and potential failure points with minimal expected value.

**Required Change:** REMOVE the call graph layer entirely from:
- Build-time pipeline (P08-04): Delete Stage 6 (call graph construction)
- Data structures (P08-08): Remove call_graph.json from artifacts
- Component architecture (P08-03): Remove call_graph query from M4 (Graph Engine)
- Selection algorithm (P08-09): Remove call_graph_tests from ImpactResult and union
- Graph architecture (P08-10): Delete Graph 3 (Call Graph) section

**Rationale:** The NameRTS basic index and import graph subsume the call graph's value for Python. E9 (call graph marginal contribution) would likely show < 2% additional recall. Removing it now saves 1-2 minutes of build time, ~150 lines of code, and one failure mode.

**Status:** REQUIRED before Phase 2

---

## 3. Correction C2: Simplify NameRTS to Basic Name Index

**Original Design (P08):** NameRTS used a full bipartite graph with DEFINES/USES edges, transitive propagation, and context-aware pruning.

**Red Team Finding:** Without multi-revision execution traces for pruning calibration, context-aware pruning risks filtering true cross-module dependencies. Full transitive propagation without pruning causes massive over-selection (approaching baseline). The pruning vs propagation tradeoff has no good solution without calibration data.

**Required Change:** REPLACE the full NameRTS graph with a simplified Basic Name Index:

**New Design: Basic Name Index**
- Build a mapping from function names to tests that reference those names
- For each changed function, look up its name in the index
- Add tests that reference the same name
- NO transitive propagation
- NO context-aware pruning
- NO bipartite graph structure

**Data Structure:**
```json
{
  "parse": [1, 5, 10, 15, 20],
  "Expression": [2, 3, 4, 30, 31],
  "Tokenizer": [5, 6, 7]
}
```

**Build Process:**
1. Parse all Python files with ast.parse()
2. For each test function, extract all Name and Attribute nodes in Load context
3. Record the names used by each test
4. Build reverse index: name -> list of test IDs

**Runtime Query:**
```python
def query_name_index(changed_functions, name_index):
    result = set()
    for func in changed_functions:
        # Extract the function name (last part of qualified name)
        name = func.split('.')[-1]
        if name in name_index:
            result.update(name_index[name])
    return result
```

**Why this is safer:**
- No pruning means no false negatives from filtering
- No propagation means no explosion to 80%+ of tests
- Direct name-to-test lookup is O(1) per changed function
- Over-selection is limited to tests that reference the exact name

**Why this is less precise:**
- Does not capture transitive name dependencies
- May over-select tests that reference a common name
- Does not track defining context

**Tradeoff Assessment:** The red team judges that the safety gain (no pruning false negatives) outweighs the precision loss (some over-selection for common names). Common names like "parse" may select 10-20 extra tests; this costs 1,000-4,000ms, which is negligible compared to a 300,000,000ms miss.

**Files to Modify:**
- P08-04: Replace NameRTS Stage 5 with Basic Name Index build
- P08-08: Replace name_rts_graph.json schema with name_index.json
- P08-09: Replace NameRTS propagation with name index lookup
- P08-10: Replace Graph 2 (NameRTS) with Basic Name Index

**Status:** REQUIRED before Phase 2

---

## 4. Correction C3: Make Fallback Thresholds More Aggressive

**Original Design (P08):**
- CRITICAL: parser.py, expressions.py, conftest.py changes -> ALL tests
- HIGH: 4+ files changed, 100+ lines changed, dynamic features -> all module tests
- MEDIUM: 2+ files changed, 20+ lines changed -> all module tests
- LOW: no additional fallback

**Red Team Finding:** The original thresholds are too lenient. A single-file change in a non-core module with 15 lines can still break a distant test through an indirect dependency. The break-even probability for fallback is 0.17%; even a 1% miss risk justifies selecting 100 extra tests.

**Required Change:** LOWER thresholds for all risk levels:

**New Thresholds:**
- CRITICAL: parser.py, expressions.py, conftest.py, helper.py, util.py, base.py, fixtures -> ALL tests
- HIGH: 3+ files changed, 50+ lines changed, dynamic features (eval, exec, getattr, setattr, importlib, __import__), decorator changes, inheritance changes -> all module tests
- MEDIUM: 2+ files changed, 10+ lines changed, new file addition, module deletion, file rename -> all module tests
- LOW: 1 file changed, < 10 lines changed, non-core module, no dynamic features -> layers only, no fallback

**Core Module List Expansion:**
Add to the critical file list:
- sqlglot/helper.py
- sqlglot/util.py
- sqlglot/base.py
- Any file containing decorator definitions (@ syntax)
- Any file containing metaclass or descriptor definitions
- tests/conftest.py and all fixture files

**Rationale:** Helper and utility modules are used throughout the codebase. A change to a shared utility function can break tests in any module that uses it. Decorator files affect all decorated functions. It is safer to over-select for these than to risk a miss.

**Files to Modify:**
- P08-04: Update risk threshold calibration targets
- P08-09: Update fallback algorithm thresholds
- P08-03: Update M3 (Change Intelligence) and M7 (Fallback Engine) specifications

**Status:** REQUIRED before Phase 2

---

## 5. Correction C4: Add Decorator Change Detection

**Original Design (P08):** No explicit decorator analysis in the patch parser or risk classifier.

**Red Team Finding:** Decorator definition changes are a significant miss vector (F1.5). If a decorator in helper.py is modified, all tests for decorated functions may fail. Coverage may record decorated functions but not the decorator itself.

**Required Change:** ADD explicit decorator analysis:

**In Patch Parser (M2):**
- Detect files containing decorator definitions (lines starting with `@` followed by a function definition)
- Flag decorator definition files in the ChangeSet

**In Change Intelligence (M3):**
- If a file containing decorator definitions is changed, set risk_level to at least MEDIUM
- If the decorator is in a core module, set risk_level to HIGH

**In Fallback Engine (M7):**
- If a decorator file is changed, add all tests for all functions decorated by definitions in that file
- This requires building a decorator-to-decorated-functions map at build time

**New Build Artifact: decorator_map.json**
```json
{
  "sqlglot/helper.py": {
    "decorated_functions": [
      "sqlglot.parser.Parser.parse",
      "sqlglot.transpile.transpile",
      "tests.test_parser.TestParser.test_parse"
    ]
  }
}
```

**Build Process:**
1. Parse all Python files with ast.parse()
2. For each FunctionDef, ClassDef, AsyncFunctionDef
3. Check if it has Decorator nodes
4. Record the decorator name and the decorated function's qualified name
5. Build reverse map: file containing decorator -> list of decorated functions

**Runtime Query:**
```python
def get_decorator_affected_tests(changed_files, decorator_map, coverage_map):
    affected_tests = set()
    for file in changed_files:
        if file in decorator_map:
            for func in decorator_map[file]["decorated_functions"]:
                if func in coverage_map:
                    affected_tests.update(coverage_map[func])
    return affected_tests
```

**Files to Modify:**
- P08-04: Add decorator_map.json build stage
- P08-08: Add decorator_map.json to data structures
- P08-09: Add decorator detection to selection algorithm
- P08-03: Update M2, M3, M7 specifications

**Status:** REQUIRED before Phase 2

---

## 6. Correction C5: Add Dynamic Feature Detection

**Original Design (P08):** Risk classifier checked for dynamic features but did not have an explicit pattern list.

**Red Team Finding:** Dynamic Python features (dynamic imports, getattr, setattr, eval, exec, monkey patching) bypass all static analysis layers. The risk classifier must explicitly detect these patterns and trigger fallback.

**Required Change:** ADD dynamic feature pattern detection to the Change Intelligence module (M3):

**Dynamic Feature Patterns:**
```python
DYNAMIC_PATTERNS = [
    # Dynamic imports
    r'importlib\.import_module',
    r'__import__\s*\(',
    r'eval\s*\(',
    r'exec\s*\(',
    # Dynamic attribute access
    r'getattr\s*\(',
    r'setattr\s*\(',
    r'hasattr\s*\(',
    # Monkey patching
    r'\.[\w_]+\s*=\s*[\w_]+',  # Simple pattern, may need refinement
    # Global state modification
    r'globals\s*\(',
    r'locals\s*\(',
    # Reflection
    r'vars\s*\(',
    r'dir\s*\(',
    r'inspect\.[\w_]+',
]
```

**Risk Assignment:**
- If any changed file matches 3+ patterns: HIGH risk
- If any changed file matches 1-2 patterns: MEDIUM risk
- If no patterns match: use standard thresholds

**Files to Modify:**
- P08-03: Update M3 specification with pattern detection
- P08-09: Update fallback algorithm with pattern-based risk

**Status:** REQUIRED before Phase 2

---

## 7. Correction C6: Add Inheritance Tracking

**Original Design (P08):** No explicit class hierarchy tracking in the graph engine.

**Red Team Finding:** Changes to parent classes affect child class tests. If a parent class method is modified, tests for child classes may fail even if they do not directly call the parent method. Static analysis must track inheritance chains.

**Required Change:** ADD class hierarchy graph:

**New Build Artifact: class_hierarchy.json**
```json
{
  "sqlglot.expressions.Expression": {
    "children": [
      "sqlglot.expressions.Column",
      "sqlglot.expressions.Literal",
      "sqlglot.expressions.Star"
    ],
    "parents": []
  },
  "sqlglot.expressions.Column": {
    "children": [],
    "parents": ["sqlglot.expressions.Expression"]
  }
}
```

**Build Process:**
1. Parse all Python files with ast.parse()
2. For each ClassDef, extract base classes from the bases attribute
3. Build parent -> children mapping
4. Build child -> parents mapping

**Runtime Query:**
```python
def get_inheritance_affected_tests(changed_classes, class_hierarchy, coverage_map):
    affected_tests = set()
    for cls in changed_classes:
        if cls in class_hierarchy:
            # Add tests for all child classes
            for child in class_hierarchy[cls].get("children", []):
                # Look up child class methods in coverage map
                for func, tests in coverage_map.items():
                    if func.startswith(child + "."):
                        affected_tests.update(tests)
    return affected_tests
```

**Files to Modify:**
- P08-04: Add class hierarchy build stage
- P08-08: Add class_hierarchy.json to data structures
- P08-09: Add inheritance propagation to selection algorithm
- P08-03: Update M4 (Graph Engine) with inheritance query

**Status:** RECOMMENDED before Phase 2

---

## 8. Correction C7: Simplify Worker Scheduling to Fixed 1-Worker Default

**Original Design (P08):** Dynamic LPT bin-packing with per-commit worker count selection (1-8 workers).

**Red Team Finding:** For typical test sets (10-60 tests at 50-200ms average), the 2000ms worker penalty means 1 worker is optimal for > 80% of commits. Dynamic scheduling saves an estimated 10-30 seconds total, not 60-100. The implementation complexity (greedy LPT, cost evaluation, dynamic selection) is non-trivial for marginal gain.

**Required Change:** MAKE fixed 1-worker the default scheduling strategy:

**New Design:**
- Default: All selected tests assigned to 1 worker
- Dynamic LPT implemented as a module but DISABLED by default
- Enable only if E16 proves > 20 seconds savings on sample data

**Rationale:** Fixed 1-worker is:
- Trivial to implement (5 lines of code)
- Always valid (no worker overlap, no empty workers)
- Optimal for majority of commits
- Zero risk of scheduling bugs

**Conditional Enhancement:**
If E16 shows meaningful savings (> 20s total), enable dynamic LPT with:
- w = 1 to min(8, n) evaluation
- Greedy LPT for each w
- Cost comparison
- Select w* = argmin(cost)

**Files to Modify:**
- P08-09: Simplify scheduling algorithm to fixed 1-worker default
- P08-03: Update M8 specification
- P08-07: Update worker scheduling benchmarks to compare fixed 1-worker vs dynamic

**Status:** REQUIRED before Phase 2 (simplify to fixed 1-worker)

---

## 9. Correction C8: Collapse Agent Hierarchy for Phase 2

**Original Design (P08):** 7-agent hierarchy with specialized roles, permission levels, and coordination protocols.

**Red Team Finding:** The 7-agent hierarchy adds significant overhead to a single-instance 35-hour sprint. Role-switching, permission checks, and coordination protocols consume cognitive bandwidth that should be spent on the product.

**Required Change:** COLLAPSE to 3 core roles for Phase 2:

**Role 1: Implementer**
- Writes all code (selector, build scripts, tests)
- Runs experiments
- Fixes bugs
- Makes architectural decisions based on results

**Role 2: Validator**
- Verifies output format
- Runs validation tests
- Checks determinism
- Runs official scorer
- Monitors for compliance issues

**Role 3: Submitter**
- Builds Docker image
- Submits to competition
- Monitors leaderboard
- Handles infrastructure

**One person (or AI instance) wears all 3 hats sequentially.** No formal role-switching protocol. No permission levels. No agent coordination overhead.

**What to Keep from P06:**
- Task DAG and critical path awareness
- Decision register (in dossier)
- Risk register (in dossier)
- Compliance checklist (simplified)
- Build/test/submit workflow

**What to Drop from P06:**
- 7-agent hierarchy
- 5 permission levels
- 30 skill activation matrix
- Formal agent coordination protocols
- Complex memory handoff procedures

**Files to Modify:**
- P06-04: Archive 7-agent hierarchy; use 3-role summary for Phase 2
- P06-12: Replace permission model with simple compliance checklist
- P06-17: Simplify Phase 2 blueprint to 3-role execution

**Status:** REQUIRED before Phase 2

---

## 10. Correction C9: Pre-Build All Maps Locally

**Original Design (P08):** Maps generated during Docker build.

**Red Team Finding:** Full map generation (coverage recording + 4 graph builds + calibration) takes 12-20 minutes sequentially, exceeding the 10-minute Docker build limit. Even with parallelization, the critical path (coverage recording at 5-8 minutes + NameRTS at 2-3 minutes + other stages) approaches or exceeds the limit.

**Required Change:** PRE-BUILD all maps on the local development machine and commit them to the repository:

**Build Process (Local, Not in Docker):**
```bash
# Run locally, not in Docker
./build_all_maps.sh
# Generates: maps/coverage_map.json
#            maps/import_graph.json
#            maps/name_index.json (was name_rts_graph.json)
#            maps/decorator_map.json
#            maps/class_hierarchy.json
#            maps/fixture_map.json
#            maps/risk_thresholds.json
git add maps/
git commit -m "Add precomputed dependency maps"
```

**Dockerfile Change:**
```dockerfile
# Copy pre-built maps instead of generating them
COPY maps/ /app/maps/
COPY src/ /app/src/
# No build-time test execution needed
```

**Rationale:** Maps are derived from the pinned baseline commit only. They contain no patch-specific or sample-commit-specific data. Pre-building and committing them is fully compliant with competition rules. This reduces Docker build time from 12-20 minutes to 1-2 minutes.

**Files to Modify:**
- P08-04: Replace build-time pipeline with pre-build instructions
- P08-15: Update product directory structure
- P06-17: Update Phase 2 blueprint

**Status:** REQUIRED before Phase 2

---

## 11. Correction C10: Add New File Detection to Patch Parser

**Original Design (P08):** Patch parser extracted changed files and lines but did not specifically flag new file additions.

**Red Team Finding:** New files are not in the coverage map (never executed in baseline). Import graph may not catch them if no test imports them yet. NameRTS has no entries for new code elements. New file additions are a coverage gap.

**Required Change:** ADD new file detection to Patch Parser (M2):

**Detection Logic:**
```python
def detect_new_files(patch_text):
    new_files = []
    for line in patch_text.split('
'):
        if line.startswith('--- /dev/null'):
            # Next line is the new file path
            pass
        elif line.startswith('+++ b/'):
            file_path = line[6:]
            # Check if this was preceded by /dev/null
            # (simplified; actual implementation tracks context)
    return new_files
```

**Risk Assignment:**
- Any new file addition triggers MEDIUM risk (add all tests in the new file's module)
- New file in a core module triggers HIGH risk

**Files to Modify:**
- P08-03: Update M2 specification
- P08-09: Add new file fallback to selection algorithm

**Status:** RECOMMENDED before Phase 2

---

## 12. Correction Summary Table

| ID | Correction | Priority | Effort | Impact on Score | Impact on Safety |
|---|---|---|---|---|---|
| C1 | Drop call graph layer | REQUIRED | Low | Neutral | Positive (fewer failure modes) |
| C2 | Simplify NameRTS to basic name index | REQUIRED | Medium | -10 to -30s (slight over-selection) | Major (eliminates pruning risk) |
| C3 | Aggressive fallback thresholds | REQUIRED | Low | -20 to -50s (more over-selection) | Major (prevents misses) |
| C4 | Decorator change detection | REQUIRED | Medium | Neutral | Major (closes decorator gap) |
| C5 | Dynamic feature detection | REQUIRED | Low | Neutral | Major (flags dynamic patterns) |
| C6 | Inheritance tracking | RECOMMENDED | Medium | -5 to -15s | Medium (prevents inheritance misses) |
| C7 | Fixed 1-worker default | REQUIRED | Low | -10 to -30s vs dynamic | Neutral (simpler, no scheduling bugs) |
| C8 | Collapse to 3 roles | REQUIRED | Low | Neutral | Neutral (reduces coordination risk) |
| C9 | Pre-build maps locally | REQUIRED | Low | Neutral | Positive (ensures build success) |
| C10 | New file detection | RECOMMENDED | Low | Neutral | Medium (closes new code gap) |

---

## 13. Corrected Architecture Summary

**BEFORE corrections (P08):** D + E + F
- D: Coverage (function-level) + Import + NameRTS (full propagation + pruning) + Call Graph
- E: Tiered fallback with moderate thresholds
- F: Dynamic LPT scheduling

**AFTER corrections (P10):** D'' + E'' + F''
- D'': Coverage (primary) + Import (module safety) + Basic Name Index (name safety) + Decorator Map + Class Hierarchy (optional)
- E'': Aggressive fallback with expanded core module list and dynamic pattern detection
- F'': Fixed 1-worker default, dynamic LPT conditional on E16 results

**Estimated impact of corrections:**
- Score: Slightly higher due to more aggressive fallback (+20-50s total estimated)
- Safety: Significantly improved (eliminates NameRTS pruning risk, closes decorator gap, better dynamic feature handling)
- Implementation time: Reduced by 2-3 hours (dropped call graph, simplified NameRTS, fixed 1-worker default)
- Code size: Reduced by ~300 lines
- Failure modes: Reduced from 15+ to ~8
