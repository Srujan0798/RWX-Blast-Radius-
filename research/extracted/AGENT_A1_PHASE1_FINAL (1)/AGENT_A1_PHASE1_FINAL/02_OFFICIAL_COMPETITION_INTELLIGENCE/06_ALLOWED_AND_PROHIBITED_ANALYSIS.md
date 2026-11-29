# RWX Blast Radius — Allowed and Prohibited Intelligence

**Evidence Type:** [VERIFIED FACT]
**Source:** https://www.joinbuilders.org/buildathon/tracks/blast-radius (SRC-002, fetched 2026-11-21)
**Date:** 2026-11-21

---

## 1. The Critical Rule

"No answers worked out ahead of time and looked up by patch: no table from a patch, or from a kind of edit, to the tests it breaks. Maps built from the pinned commit (coverage, imports, fixtures) are allowed. Top entries are read." [VERIFIED FACT — SRC-002]

---

## 2. What Is Prohibited

### 2.1 Patch-to-Failing-Test Lookup Tables

**Prohibited:** Any data structure that maps a specific patch (or patch characteristic) directly to the set of tests that fail on it.

**Examples of prohibited approaches:**
- Hash table: `patch_hash → [test_numbers]`
- Dictionary keyed by patch content fingerprint
- Lookup by edit type: `"parser.py line 42 modified" → [test_5, test_12]`
- Memorized answers from the sample set applied to unseen patches
- Machine learning model trained on patch-to-failure mappings from the sample set, if the model's predictions are effectively memorized answers

**Why prohibited:** The organizers want teams to build general analysis tools, not to memorize answers for specific patches.

### 2.2 Precomputed Answers by Patch Kind

**Prohibited:** "no table from a ... kind of edit, to the tests it breaks"

**Examples of prohibited approaches:**
- "If the patch changes `sqlglot/parser.py`, always run tests [X, Y, Z]"
- "If the patch adds a new dialect, always run tests [A, B, C]"
- "If the patch modifies lines 100-200 of `expressions.py`, run tests [P, Q, R]"

These are effectively compressed lookup tables keyed by patch characteristics.

### 2.3 Memorization from Sample Set

**Prohibited:** Using the 30 sample commit answers to build a lookup system that generalizes to unseen commits.

**Example:** Training a model where the input is patch features and the output is the failing test set, using the 30 samples as training data, then applying it to unseen patches. If the model has effectively memorized the 30 samples, it is a lookup table in disguise.

---

## 3. What Is Permitted

### 3.1 Coverage Maps

**Permitted:** "Maps built from the pinned commit (coverage, imports, fixtures) are allowed."

**Coverage map definition:** A mapping from source code locations (file, line, function) to the set of tests that execute that location when run.

**How to build it (permitted):**
1. Clone sqlglot at the pinned commit during build
2. Run the full test suite with coverage recording
3. For each source line, record which tests hit it
4. Save as a JSON/map file in the repository

**How to use it (permitted):**
1. Parse a patch to find changed lines
2. Look up which tests cover those lines in the coverage map
3. Select those tests

**Why permitted:** The coverage map works for ANY patch to the codebase. It is a general analysis of the codebase structure, not specific to any patch.

### 3.2 Import Maps

**Import map definition:** A mapping from source modules to the set of test modules that import them (directly or transitively).

**How to build it (permitted):**
1. Parse all Python files in sqlglot source and tests
2. Extract import relationships
3. Build forward and reverse dependency graphs
4. Save as JSON in the repository

**How to use it (permitted):**
1. Parse a patch to find changed files
2. Look up which test modules transitively import those files
3. Map test modules to test numbers
4. Select those tests

**Why permitted:** The import map is a general property of the codebase. It works for any patch that changes any file.

### 3.3 Fixture Maps

**Fixture map definition:** A mapping from fixtures (conftest.py, pytest fixtures) to the tests that depend on them.

**How to build it (permitted):**
1. Analyze pytest fixture dependencies
2. Map fixtures to the tests that use them
3. If a patch changes a fixture, select all dependent tests

**Why permitted:** Fixture dependencies are a general property of the test suite.

### 3.4 Call Graphs

**Call graph definition:** A mapping from functions/methods to the tests that call them (directly or transitively).

**How to build it (permitted):**
1. Parse the AST of all source and test files
2. Build a call graph (caller → callee relationships)
3. Compute reverse reachability (which tests reach which functions)
4. Save as JSON in the repository

**How to use it (permitted):**
1. Parse a patch to find changed functions
2. Look up which tests transitively call those functions
3. Select those tests

**Why permitted:** The call graph is a general static analysis of the codebase.

### 3.5 Risk Stratification Models

**Permitted (with caveats):** A model that takes patch features (files changed, lines changed, entropy, content signals) and outputs a risk score or recommended test selection depth.

**Why permitted:** The model generalizes to any patch. It does not contain precomputed answers for specific patches.

**Caveat:** If the model is trained on the 30 sample patches and their answers, and the model effectively memorizes those mappings, it becomes a lookup table. The model must learn generalizable patterns, not specific answers.

**Safe approach:** Train on OTHER projects (e.g., the 12 projects from the KG-AST paper) and apply to sqlglot. This is clearly general and not memorization.

---

## 4. The Boundary Principle

**The key distinction:**

| Permitted | Prohibited |
|---|---|
| Works for ANY patch to the codebase | Only works for specific known patches |
| Encodes general structural relationships | Encodes specific patch-to-answer mappings |
| Can be verified by inspecting the codebase alone | Requires knowledge of specific patch outcomes |
| Would work on a different set of patches without modification | Would fail on patches not in the lookup table |

**Auditability test:** If an organizer reads our code and data files, can they verify that our maps were built from the pinned commit alone, without reference to any specific patch outcomes? If yes, it is permitted.

---

## 5. "Top Entries Are Read"

"Top entries are read." [VERIFIED FACT — SRC-002]

**Interpretation:** The organizers will inspect the code and data of top-performing submissions to verify compliance with the rules.

**Implication for our architecture:**
1. All maps must be buildable from the pinned commit via a reproducible script
2. The build script should be included in the repository
3. The maps should not contain any data that could only come from knowing specific patch outcomes
4. The selector logic should be clearly general-purpose

**Defensive design:**
- Include `build_maps.py` that regenerates all maps from sqlglot at the pinned commit
- Document the build process in README.md
- Ensure no hardcoded patch-specific data exists
- Make the selector algorithm obviously general (e.g., "for each changed file, look up reverse import reachability")

---

## 6. Build-Time Precomputation Strategy

The official rules explicitly encourage this:

"Every submission is built from nothing, so a build that runs sqlglot's tests takes minutes each time you submit. A map you make once and commit builds in seconds." [VERIFIED FACT — SRC-002]

**Recommended permitted precomputation:**
1. Clone sqlglot at pinned commit
2. Run full test suite with coverage
3. Build import dependency graph
4. Build call graph
5. Build fixture dependency map
6. Serialize all maps as JSON
7. Commit maps to repository
8. At runtime, load maps and apply to patches

**This is the dominant competitive strategy.**
