# RWX Blast Radius — Coverage-Based Test Selection Research

**Protocol:** P05 — Research Area F
**Date:** 2026-11-21

---

## 1. Coverage Granularity Levels

### 1.1 Statement/Line Coverage
**Definition:** Tracks which individual source code lines are executed by each test.
**Precision:** HIGHEST — identifies exact lines affected by a change
**Map size:** LARGEST — one entry per (line, test) pair
**Construction cost:** HIGHEST — requires line-level coverage recording

**For RWX:**
- Advantages: Most precise selection; captures exact execution paths
- Disadvantages: Large map size (2–10 MB); may include many lines from eager-imported modules
- Build-time: Requires `pytest --cov-context=test` with coverage.py dynamic contexts

### 1.2 Branch Coverage
**Definition:** Tracks which branches (if/else, loop iterations) are executed by each test.
**Precision:** HIGH — more precise than line coverage for conditional code
**Map size:** LARGE — one entry per (branch, test) pair
**Construction cost:** HIGH — requires branch-level coverage recording

**For RWX:**
- Advantages: Captures dependencies through conditional paths that line coverage might miss
- Disadvantages: Even larger map than line coverage; marginal benefit for the cost
- Decision: Not recommended — line coverage is sufficient

### 1.3 Function Coverage
**Definition:** Tracks which functions are executed by each test.
**Precision:** MEDIUM — identifies affected functions but not specific lines within them
**Map size:** MEDIUM — one entry per (function, test) pair
**Construction cost:** MEDIUM — can be derived from line coverage or recorded directly

**For RWX:**
- Advantages: Smaller map size (~200–800 KB); faster to process; still captures most dependencies
- Disadvantages: May miss line-specific dependencies within functions
- Decision: STRONG CANDIDATE — good balance of precision and size

### 1.4 Class Coverage
**Definition:** Tracks which classes are executed by each test.
**Precision:** LOW — too coarse for meaningful selection
**Map size:** SMALL
**Construction cost:** LOW

**For RWX:**
- Decision: Not recommended — insufficient precision for competitive performance

### 1.5 File Coverage
**Definition:** Tracks which files are executed by each test.
**Precision:** LOWEST — equivalent to import graph for executed files
**Map size:** SMALLEST
**Construction cost:** LOWEST

**For RWX:**
- Decision: Redundant with import graph — import graph is more precise (transitive reachability)

---

## 2. Coverage Map Construction for RWX

### 2.1 Using pytest-cov with Dynamic Contexts

**Command:**
```bash
pytest --cov=sqlglot --cov-context=test --cov-branch        --cov-report=json:coverage.json
```

**What it does:**
- Runs the full test suite
- Records which lines each test executed
- Stores results with test context identifiers
- Outputs JSON or SQLite database

**Build-time considerations:**
- Full test suite execution may take 5–10 minutes
- pytest-xdist can parallelize across 4 build CPUs
- Coverage recording adds ~20–50% overhead to test execution

### 2.2 Processing Coverage Data into a Compact Map

**Input:** coverage.py JSON or SQLite database
**Output:** Compact JSON map: `{file_path: {line_number: [test_numbers]}}`

**Processing steps:**
1. Load coverage data
2. Filter to source files only (exclude test files, site-packages)
3. Map test names to test numbers (from tests.json)
4. Build line → test_numbers mapping
5. Serialize as JSON with integer keys (compact)

**Optimization:**
- Use integer test IDs instead of full test names
- Group consecutive lines into ranges where possible
- Consider function-level aggregation to reduce size

### 2.3 Coverage Map Size Optimization

| Technique | Size Reduction | Precision Impact |
|---|---|---|
| Function-level instead of line-level | ~10x smaller | May miss line-specific dependencies |
| Integer test IDs | ~2–3x smaller | None |
| Exclude test files from coverage | ~20% smaller | None (tests don't need coverage) |
| Exclude __init__.py files | ~5% smaller | LOW RISK — may miss eager-import dependencies |
| gzip compression | ~50–80% smaller | None (decompress at runtime) |

**Recommended approach for RWX:**
1. Primary: line-level coverage with integer test IDs (~2–5 MB)
2. Fallback: function-level coverage with integer test IDs (~200–500 KB)
3. Compression: gzip if line-level exceeds 10 MB

---

## 3. Coverage-Based Selection Algorithm

### 3.1 Basic Algorithm
```
selected_tests = empty set
for each changed file in patch:
    for each changed line in file:
        if line in coverage_map[file]:
            selected_tests.add_all(coverage_map[file][line])
```

**Time complexity:** O(C × L) where C is changed lines and L is lookup time (O(1) with dict)
**Space complexity:** O(T) where T is selected tests

### 3.2 Enhanced Algorithm with Line Range Expansion
```
selected_tests = empty set
for each changed file in patch:
    changed_lines = extract_changed_lines(patch)
    for line in changed_lines:
        # Direct coverage lookup
        if line in coverage_map[file]:
            selected_tests.add_all(coverage_map[file][line])
        # Also check adjacent lines (contextual dependency)
        for offset in [-2, -1, 1, 2]:
            if line + offset in coverage_map[file]:
                selected_tests.add_all(coverage_map[file][line + offset])
```

**Rationale:** Changes near a line may affect the same control flow or data dependencies. Checking adjacent lines provides a small safety margin.

### 3.3 Function-Level Coverage Algorithm
```
selected_tests = empty set
for each changed file in patch:
    changed_functions = extract_changed_functions(patch, file)
    for func in changed_functions:
        if func in function_coverage_map[file]:
            selected_tests.add_all(function_coverage_map[file][func])
```

**Advantage:** No need for line-by-line lookup; function-level aggregation is faster
**Disadvantage:** Less precise — may select tests that executed the function but not the changed lines

---

## 4. Coverage Limitations and Mitigations

### 4.1 Limitation: Only Captures Executed Code
**Problem:** Coverage only records code that WAS executed in the baseline test run. If a change introduces a new code path (e.g., a new branch in an if statement) that wasn't exercised in the baseline, tests that would execute the new path aren't in the coverage map.

**Mitigation:**
- Combine coverage with import graph (catches all tests in changed modules)
- Combine with name-based propagation (catches tests that reference changed names)
- Use conservative fallback for high-risk commits (select more tests when uncertainty is high)

### 4.2 Limitation: Eager Importing Inflates Coverage
**Problem:** Python's eager importing means that importing a module executes all parent `__init__.py` files. Many tests may have broad coverage of `__init__.py` files even if they never use the code defined there.

**Mitigation:**
- Name-based propagation is more precise for name-level dependencies
- Context-aware pruning can filter out irrelevant name matches
- Import graph provides a coarser but safer fallback

### 4.3 Limitation: Coverage Recording Overhead
**Problem:** Recording per-test coverage significantly slows test execution (20–50% overhead).

**Mitigation:**
- Use pytest-xdist for parallel execution (4 CPUs in build environment)
- Record coverage only once at build time
- Consider function-level coverage for faster recording

### 4.4 Limitation: Map Size
**Problem:** Line-level coverage maps can be large (2–10 MB), consuming repository budget.

**Mitigation:**
- Function-level coverage reduces size by ~10x
- Integer test IDs reduce size by ~2–3x
- gzip compression reduces size by ~50–80%

---

## 5. Coverage as the Primary Selection Layer

### Why Coverage Should Be the Foundation

1. **Highest precision for executed code:** Coverage directly records which tests executed which code. No static analysis can be more precise for code that was actually run.

2. **Handles dynamic features indirectly:** If dynamic dispatch, decorators, or monkey-patching caused a test to execute certain code, the coverage map captures it. Static analysis would miss these.

3. **Empirically validated:** The TSE 2021 paper "Revisiting Test Impact Analysis in CI for Python" found that hybrid static+dynamic approaches outperform either alone, with dynamic analysis (coverage) providing the most precise dependency information.

4. **Build-time only:** Coverage is recorded once during the Docker build. At runtime, it's just dictionary lookups — extremely fast.

### Coverage + Static Analysis Fusion Strategy

```
Layer 1 (Primary): Coverage map lookup for changed lines/functions
Layer 2 (Secondary): Import graph reachability for changed modules
Layer 3 (Tertiary): NameRTS reachability for changed code elements
Layer 4 (Supplementary): Call graph reachability for changed functions
Layer 5 (Supplementary): Fixture map for changed fixtures

selected_tests = union(Layer 1, Layer 2, Layer 3, Layer 4, Layer 5)
```

**Rationale:** Coverage catches execution-based dependencies. Import graph catches module-level dependencies (including code not exercised in baseline). NameRTS catches symbol-level dependencies. Call graph adds function-level precision where available. Fixture map catches test infrastructure dependencies.

**Expected behavior:**
- Most tests will be caught by Layer 1 (coverage)
- Layer 2 (import) catches tests in changed modules that weren't in the baseline coverage
- Layer 3 (NameRTS) catches tests affected through name dependencies not in coverage
- Layers 4–5 provide marginal additional recall
