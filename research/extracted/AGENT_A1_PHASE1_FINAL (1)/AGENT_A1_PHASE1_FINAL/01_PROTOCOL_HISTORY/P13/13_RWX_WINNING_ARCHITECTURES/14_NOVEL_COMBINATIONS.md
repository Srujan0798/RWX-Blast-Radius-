# RWX Blast Radius — Novel Combinations Investigation

**Protocol:** P07
**Date:** 2026-11-21
**Classification:** ARCHITECTURE HYPOTHESIS

---

## 1. Purpose

Individual architectures (A–G) each have strengths and weaknesses. This document investigates combinations of architectures to determine whether they introduce genuine value or merely duplicate information. The goal is to find the simplest combination that achieves first-place competitive performance.

---

## 2. Combination A+E: Conservative Baseline + Uncertainty Fallback

**Description:** Architecture A (file-level coverage + import + fixture) enhanced with Architecture E's tiered uncertainty fallback.

**Value Proposition:**
- Coverage + import already catches most dependencies
- Uncertainty fallback adds safety for dynamic features and core modules
- Simpler than full hybrid (no NameRTS, no call graph)

**Genuine Value:** HIGH — The fallback addresses the primary weakness of Architecture A (misses on dynamic features and core module changes) without adding complex layers.

**Duplication Risk:** LOW — Fallback is an overlay, not a layer. It does not duplicate coverage or import analysis.

**Scoring Impact:** Improves Architecture A from ~150–250s to ~130–180s by eliminating catastrophic misses while maintaining simplicity.

**Verdict:** Viable as a simplified winning architecture if experiments show coverage + import + fallback achieves > 90% recall.

---

## 3. Combination C+E: NameRTS + Uncertainty Fallback

**Description:** Architecture C (NameRTS bipartite graph) enhanced with Architecture E's tiered fallback for high-risk changes.

**Value Proposition:**
- NameRTS provides excellent symbol-level precision and safety
- Fallback adds protection for core module changes and dynamic features that NameRTS might miss
- More precise than A+E (symbol-level vs file-level)

**Genuine Value:** HIGH — NameRTS handles Python dynamic features well, but core module changes (parser.py, expressions.py) can trigger massive dependency cascades. Fallback ensures zero misses on these high-risk changes.

**Duplication Risk:** LOW — Fallback triggers on different conditions than NameRTS propagation.

**Scoring Impact:** Improves Architecture C from ~140–180s to ~120–160s by preventing core-module misses.

**Verdict:** Strong combination. NameRTS precision + fallback safety is a powerful pairing.

---

## 4. Combination D+E: Hybrid Coverage-Static + Uncertainty Fallback (RECOMMENDED CORE)

**Description:** Architecture D (coverage + import + NameRTS + call graph) enhanced with Architecture E's tiered fallback.

**Value Proposition:**
- Coverage provides most precise layer for executed code
- Import graph catches module-level dependencies coverage misses
- NameRTS catches symbol-level dependencies
- Call graph adds supplementary precision
- Fallback ensures zero misses on edge cases

**Genuine Value:** VERY HIGH — This is defense in depth. Each layer catches different dependencies, and fallback covers the blind spots of all layers combined.

**Duplication Risk:** MEDIUM — Coverage and NameRTS may have significant overlap (both catch execution-based dependencies). Experiment E4 must measure overlap to justify both layers.

**Scoring Impact:** Best balance of safety and precision. Target: 120–150s.

**Verdict:** RECOMMENDED as the core selection architecture. The combination of multiple layers with fallback provides the highest safety guarantee.

---

## 5. Combination D+F: Hybrid Selection + Dynamic Scheduling

**Description:** Architecture D (hybrid selection) combined with Architecture F (greedy LPT + dynamic worker count).

**Value Proposition:**
- Selection determines WHICH tests to run
- Scheduling determines HOW to distribute them across workers
- Both contribute independently to the score

**Genuine Value:** HIGH — Selection and scheduling are orthogonal optimizations. Improving either reduces the score. Dynamic scheduling saves 60–100 seconds total without affecting selection safety.

**Duplication Risk:** NONE — Selection and scheduling address different components of the scoring function.

**Scoring Impact:** Selection: 120–150s contribution. Scheduling: -60 to -100s savings. Combined target: 400–500s total → 60–100s improvement from scheduling alone.

**Verdict:** ESSENTIAL. Every competitive submission should use dynamic worker scheduling.

---

## 6. Combination D+E+F: FULL HYBRID (RECOMMENDED WINNING ARCHITECTURE)

**Description:** Architecture D (hybrid selection) + Architecture E (uncertainty fallback) + Architecture F (dynamic scheduling).

**Value Proposition:**
- D provides multi-layer precision and safety
- E provides the safety net for edge cases
- F provides the scheduling optimization
- All three address different aspects of the scoring function

**Genuine Value:** MAXIMUM — This combination addresses all three scoring components: makespan (via selection precision), worker penalty (via dynamic scheduling), and miss penalty (via fallback safety).

**Duplication Risk:** LOW — Each component addresses a distinct aspect:
  - D: Which tests to select (makespan minimization)
  - E: When to add extra tests for safety (miss prevention)
  - F: How to distribute tests across workers (worker penalty + makespan optimization)

**Scoring Impact:**
- Selection (D): Reduces makespan from ~50,000ms to ~12,500ms per commit (avg)
- Fallback (E): Prevents 300,000ms miss penalty (catastrophic)
- Scheduling (F): Saves 60–100s total across 30 commits
- Combined target: 400–450s total

**Verdict:** RECOMMENDED as the winning architecture. The combination is greater than the sum of its parts because each component addresses a different scoring dimension.

---

## 7. Combination B+C: AST Analysis + NameRTS

**Description:** Architecture B (AST static analysis) combined with Architecture C (NameRTS).

**Value Proposition:**
- AST analysis provides call relationships and inheritance chains
- NameRTS provides name-based propagation
- Both use AST parsing (shared build step)

**Genuine Value:** LOW-MEDIUM — NameRTS already uses AST parsing for name and element extraction. The call graph from B adds some supplementary precision, but NameRTS's name propagation subsumes many of the dependencies that AST call graphs would catch. High overlap risk.

**Duplication Risk:** HIGH — Both use AST parsing. Both analyze symbol relationships. NameRTS's bipartite graph is more comprehensive for Python than a simple call graph.

**Scoring Impact:** Marginal improvement over C alone. Not worth the additional complexity.

**Verdict:** NOT RECOMMENDED. NameRTS subsumes most of the value of AST static analysis.

---

## 8. Combination A+C: Conservative Baseline + NameRTS

**Description:** Architecture A (coverage + import) combined with Architecture C (NameRTS).

**Value Proposition:**
- Coverage + import provides fast, safe baseline
- NameRTS adds symbol-level precision
- Coverage and NameRTS may have complementary blind spots

**Genuine Value:** MEDIUM-HIGH — Coverage catches execution-based dependencies. NameRTS catches symbol-based dependencies (including decorators, dynamic dispatch through names). They address different dependency types.

**Duplication Risk:** MEDIUM — Both may catch some of the same dependencies (tests that execute a function also use its name). Experiment E4 must measure overlap.

**Scoring Impact:** Improves A from ~150–250s to ~120–170s by adding symbol-level precision.

**Verdict:** Viable simplified alternative to full D+E+F if build time is constrained.

---

## 9. Combination C+F: NameRTS + Dynamic Scheduling (Minimal Viable Winner)

**Description:** Architecture C (NameRTS) combined with Architecture F (dynamic scheduling), omitting coverage and import layers.

**Value Proposition:**
- NameRTS alone achieves 99.6% safety on benchmark
- Dynamic scheduling optimizes worker allocation
- Simplest architecture with first-place potential

**Genuine Value:** MEDIUM — NameRTS is strong, but coverage provides the most precise layer for executed code. Omitting coverage loses significant precision for a small build-time savings.

**Duplication Risk:** LOW — NameRTS and scheduling are orthogonal.

**Scoring Impact:** NameRTS alone: ~140–180s. With scheduling: ~380–480s total. Competitive but may not beat full hybrid.

**Verdict:** Backup option if build-time coverage recording fails. Not the primary recommendation.

---

## 10. Simplification Opportunities

### Simplification 1: Omit Call Graph (Layer 4)
**Condition:** If E9 shows call graph adds < 3% additional recall
**Savings:** ~1–2 seconds build time, ~50–100 KB map size, simpler code
**Risk:** LOW — Call graph is supplementary only; never primary safety mechanism

### Simplification 2: Omit Fixture Map (if not needed)
**Condition:** If conftest.py and fixtures are already covered by coverage + import + fallback
**Savings:** ~10–50 KB map size, simpler build
**Risk:** LOW-MEDIUM — Fixture changes are caught by Tier 4 fallback anyway

### Simplification 3: Use Function-Level Coverage Instead of Line-Level
**Condition:** If E8 shows function-level recall >= 95% of line-level
**Savings:** ~10x map size reduction, faster build, faster runtime loading
**Risk:** LOW — Function-level is the default plan

### Simplification 4: Reduce NameRTS Propagation Depth
**Condition:** If deep transitive propagation causes excessive over-selection without recall improvement
**Savings:** Faster runtime, smaller selected test sets
**Risk:** MEDIUM — May miss indirect dependencies beyond depth limit

---

## 11. Combination Value Matrix

| Combination | Components | Genuine Value | Duplication Risk | Complexity | Scoring Potential | Recommendation |
|---|---|---|---|---|---|---|
| A+E | Baseline + Fallback | HIGH | LOW | LOW | 6/10 | Simplified fallback |
| C+E | NameRTS + Fallback | HIGH | LOW | MEDIUM | 8/10 | Strong alternative |
| D+E | Hybrid + Fallback | VERY HIGH | MEDIUM | MEDIUM | 9/10 | Core selection |
| D+F | Hybrid + Scheduling | HIGH | NONE | MEDIUM | 9/10 | Essential pairing |
| D+E+F | Full Hybrid | MAXIMUM | LOW | MEDIUM-HIGH | 10/10 | **RECOMMENDED** |
| B+C | AST + NameRTS | LOW | HIGH | HIGH | 5/10 | Not recommended |
| A+C | Baseline + NameRTS | MEDIUM-HIGH | MEDIUM | MEDIUM | 7/10 | Viable simplified |
| C+F | NameRTS + Scheduling | MEDIUM | LOW | LOW-MEDIUM | 7/10 | Backup option |

---

## 12. Final Combination Recommendation

**Primary:** D+E+F (Hybrid Coverage-Static Selection + Uncertainty Fallback + Dynamic Scheduling)
**Simplified Fallback:** A+E (Coverage + Import + Fallback) if build time or complexity constraints arise
**Emergency Fallback:** C+F (NameRTS + Scheduling) if coverage recording fails entirely

The D+E+F combination is recommended because:
1. Each component addresses a distinct scoring dimension (selection, safety, scheduling)
2. Defense in depth provides the highest safety guarantee
3. Dynamic scheduling provides meaningful score improvement with negligible risk
4. Simplification opportunities exist if experiments show redundancy
