# Graph Engineering Failures

**Protocol:** P10
**Date:** 2026-11-21
**Classification:** RED TEAM — GRAPH ANALYSIS LIMITATIONS

---

## 1. Purpose

Attempt to break the proposed dependency graph architecture. Identify missing nodes, incorrect edges, propagation failures, and computational bottlenecks that could cause missed tests or excessive runtime.

---

## 2. Graph Construction Failures

### G1: Missing Nodes — New Code Elements
**Issue:** A commit introduces a new function, class, or variable that did not exist in the baseline. The graph has no node for it.
**Impact:** No edges can be traversed from the new node. Tests depending on it are missed unless other layers catch them.
**Mitigation:** Fallback for new files/functions. Import graph catches new module. Coverage has no entry (new code not executed in baseline).
**Risk Level:** MEDIUM — Fallback must handle new code.

### G2: Missing Edges — Dynamic Relationships
**Issue:** Call graphs, import graphs, and name graphs cannot capture runtime-only relationships (dynamic dispatch, callbacks, monkey patching).
**Impact:** Tests that depend on runtime relationships are missed.
**Mitigation:** Risk classifier flags dynamic patterns. Fallback adds tests.
**Risk Level:** HIGH — This is a fundamental limitation of static graphs.

### G3: Incorrect Edge Direction
**Issue:** The import graph stores "module A imports module B" but queries need "which tests import module B?" The reverse mapping may be incomplete if test modules are not fully parsed.
**Impact:** Tests importing changed modules are missed.
**Mitigation:** Build reverse import index at graph construction time. Include all test modules in parsing.
**Risk Level:** LOW — Reverse index is straightforward to build correctly.

### G4: Stale Metadata
**Issue:** The graph is built from the baseline commit. If evaluation commits have diverged significantly, the graph may not reflect the current codebase structure.
**Impact:** Renamed files, moved functions, deleted modules may have incorrect or missing graph entries.
**Mitigation:** Graph is built from the pinned baseline commit, which matches the evaluation environment. This is a feature, not a bug.
**Risk Level:** VERY LOW — Baseline is fixed.

---

## 3. Graph Propagation Failures

### G5: Transitive Closure Explosion
**Issue:** NameRTS propagation follows DEFINES -> USES -> DEFINES -> USES chains. In a well-connected codebase, this can propagate to nearly every test.
**Impact:** Massive over-selection. Score inflates significantly.
**Example:** A change to a logging function that is used by 50% of the codebase would propagate to 50% of tests.
**Mitigation:** Limit propagation depth. Use context-aware pruning (but see N1 in static analysis failures). Or: accept over-selection as the price of safety.
**Risk Level:** MEDIUM — Over-selection is safe but hurts score.

### G6: Pruning Removes True Dependencies
**Issue:** Context-aware pruning in NameRTS filters out cross-module dependencies that appear to be false positives but are actually real.
**Example:** A name "parse" is defined in parser.py and used in dialects/postgres.py. Pruning might filter this because the defining context (parser.py) does not match the usage context (dialects/postgres.py).
**Impact:** Tests for postgres dialect are missed when parser.py changes.
**Mitigation:** Disable pruning. Accept over-selection.
**Risk Level:** HIGH — This is the red team's top concern about NameRTS.

### G7: Propagation Stops Too Early
**Issue:** Propagation depth is limited to prevent explosion. A true dependency may be 3+ hops away.
**Example:** A -> B -> C -> D -> test. If propagation stops at 2 hops, D and test are missed.
**Impact:** Missed tests.
**Mitigation:** Full transitive closure (unlimited depth) with name filtering. Or: use coverage as primary, propagation as supplementary.
**Risk Level:** MEDIUM

### G8: Propagation Expands Too Far
**Issue:** Full transitive closure without pruning selects 90%+ of tests for every commit.
**Impact:** Score approaches baseline (~1,600s). No competitive advantage.
**Mitigation:** This is the fundamental tradeoff. The red team recommends: coverage as primary, import as secondary, NameRTS only for specific high-risk cases (decorators, dynamic features), not general propagation.
**Risk Level:** HIGH — If NameRTS over-selects catastrophically, it provides no value.

---

## 4. Graph Query Failures

### G9: KeyError on Missing Function
**Issue:** A changed function name is not in the coverage map or graph because it was added in the commit or renamed.
**Impact:** Query returns empty. Test may be missed.
**Mitigation:** Fallback for functions not in any map. Import graph catches module-level changes.
**Risk Level:** MEDIUM

### G10: Ambiguous Qualified Names
**Issue:** A function may have the same qualified name in different contexts (e.g., method named "parse" in multiple classes).
**Impact:** Coverage map keys may collide or be ambiguous.
**Mitigation:** Use full qualified names: module.Class.method. Ensure uniqueness.
**Risk Level:** LOW

### G11: Test-to-Function Mapping Inversion
**Issue:** Coverage map stores function -> tests. Call graph stores caller -> callee. To find tests affected by a changed function, we need to invert these relationships.
**Impact:** Incorrect inversion may miss tests or include wrong tests.
**Mitigation:** Precompute reverse indexes at build time: function -> calling tests.
**Risk Level:** LOW

---

## 5. Graph Memory and Performance Failures

### G12: Graph Too Large for Memory
**Issue:** A fully-connected bipartite name graph for a large codebase may consume significant memory.
**Impact:** Runtime memory exceeds limits or slows down.
**Mitigation:** sqlglot is moderate size (~500 functions, ~2000 names). Graph should be < 50 MB.
**Risk Level:** LOW

### G13: Query Time Exceeds Budget
**Issue:** Transitive propagation queries may take too long per commit.
**Impact:** Selector exceeds 3-minute runtime limit.
**Mitigation:** Limit propagation depth. Use iterative deepening. Or: use coverage + import only for most commits, NameRTS only for high-risk ones.
**Risk Level:** LOW — Expected query time is < 100ms per commit.

---

## 6. Graph Engineering Verdict

**The red team concludes that graph-based dependency analysis has significant failure modes:**

1. **NameRTS propagation without pruning is too expensive** (over-selects catastrophically).
2. **NameRTS propagation with pruning is too risky** (may miss true dependencies).
3. **Import graph is reliable but coarse** (module-level only).
4. **Call graph is incomplete for Python** (49% edge detection per PyCG).
5. **Coverage map is the most reliable graph** (direct execution evidence).

**Recommendation:**
- Use coverage map as the primary selection mechanism.
- Use import graph as a module-level safety net.
- Use NameRTS ONLY for specific cases: decorator changes, dynamic feature detection, inheritance tracking.
- Do NOT use general NameRTS propagation for all commits.
- Drop call graph entirely.

**This simplifies the architecture to: Coverage (primary) + Import (safety) + Targeted NameRTS (specific cases) + Aggressive Fallback.**
