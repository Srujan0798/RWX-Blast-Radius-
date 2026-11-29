# Intelligence Records

## Status: P01 Complete — Preliminary Findings from Prior Investigation

This file contains intelligence gathered during the track selection phase, which preceded the formal P01 protocol. These findings are carried forward as the foundation for P02–P11.

---

### Track Overview Intelligence

#### Blast Radius (RWX)
**Evidence Type:** [VERIFIED FACT]
**Sources:** SRC-002, SRC-005, SRC-007, SRC-008
**Confidence:** HIGH
**Date:** 2026-11-21

**Key Facts:**
- 139 teams competing
- Baseline: 1614.1s (run all tests across 3 workers)
- Best practice score: 150.3s (team "fortnite pirate token")
- Top 5 spread: 150.3s to 165.3s (15-second gap)
- Submission rate: 1/hour
- Runtime: 2 CPU, 4 GB RAM, no network
- Miss penalty: 300 seconds per missed commit
- Final has ~1.5x commits, 4.5-minute runtime cap
- Target: sqlglot at pinned commit eb11aec4be8cb2122afe713a4816662c3f0fb2fa
- Output: one JSON line per commit with worker test number assignments
- Repo size limit: 20 MB

**Competitive Assessment:**
The 10.7x improvement from baseline to best score indicates that effective test selection is achievable. The 15-second spread at the top suggests the field is competitive but not saturated. The 1/hour submission rate limits iteration speed, favoring teams with strong local validation.

---

#### Shopping Sessions (Databricks)
**Evidence Type:** [VERIFIED FACT]
**Sources:** SRC-003, SRC-005
**Confidence:** HIGH
**Date:** 2026-11-21

**Key Facts:**
- 151 teams competing
- Baseline: 172.00s (PySpark starter)
- Best practice score: 0.65s (team "Mahalas")
- Top 5 spread: 0.65s to 0.75s (0.10-second gap)
- Submission rate: 2/hour
- Runtime: 8 vCPU, 24 GB RAM, no network
- Final: ~60M events, 3-minute cap per run
- Target practice: <60s for safety margin
- Correctness is binary: wrong table scores nothing

**Competitive Assessment:**
The field is extraordinarily compressed at the top (0.10s across 5 teams). This suggests the problem is well-understood and winning requires deep engine-specific optimization. Differentiation is harder than in Blast Radius.

---

#### Mech Royale (Builders)
**Evidence Type:** [VERIFIED FACT]
**Sources:** SRC-004, SRC-005
**Confidence:** HIGH
**Date:** 2026-11-21

**Key Facts:**
- 153 teams competing
- Baseline: 1.15 placement points (starter bot)
- Best practice score: 5.58 (teams "A-bot LLC" and "scorpion")
- Top 5 spread: 5.19 to 5.58 (0.39-point gap)
- Submission rate: 4/hour
- Runtime: 1 CPU, 512 MB RAM, 50ms decision deadline
- Practice: 48 matches vs coordinated house bots
- Final: 64-match series against qualifier bots
- Placement counts, not kills

**Competitive Assessment:**
The practice environment uses coordinated house bots that share vision and hunt the player. The final uses real qualifier bots. This structural mismatch is severe. Top scores are near theoretical ceiling for 16-mech matches. The 50ms deadline on 1 CPU / 512MB is extremely constraining.

---

### Research Paper Intelligence

#### KG-AST for Cheaper CI/CD (arXiv:2611.06950)
**Evidence Type:** [VERIFIED FACT]
**Source:** SRC-008
**Confidence:** HIGH
**Date:** 2026-11-21

**Key Claims:**
- Static call-graph selector runs ~8% of test suite while including a fix test in 85% of fix commits
- Cross-language gradient-boosted risk model covers 64.6% of bug-introducing commits at 20% budget
- About 12 training projects saturate the model performance
- Richer features, tuning, and Poincaré embeddings did NOT improve results (negative result)

**Relevance to Blast Radius:**
Directly applicable. Validates the static analysis + risk stratification approach. The 85% recall figure is a benchmark target for our selector.

---

#### Revisiting Test Impact Analysis in CI (IEEE TSE 2021)
**Evidence Type:** [VERIFIED FACT]
**Source:** SRC-012
**Confidence:** HIGH
**Date:** 2026-11-21

**Key Claims:**
- Static test impact analysis achieves similar precision to dynamic analysis at lower cost
- File-dependency and method-dependency hybrid approaches outperform pure file-level selection
- Prior studies found static techniques achieve similar precision with lower overhead

**Relevance to Blast Radius:**
Validates our multi-layer graph approach (module + symbol + coverage). Justifies investment in static analysis over dynamic instrumentation for runtime-constrained environment.

---

### Open Source Implementation Intelligence

#### dgtest (Great Expectations Labs)
**Evidence Type:** [VERIFIED FACT]
**Source:** SRC-009
**Confidence:** HIGH
**Date:** 2026-11-21

**Key Functionality:**
- AST parsing to build dependency graphs from Python codebases
- Graph traversal to select minimal test subsets
- Works with pytest only
- Handles import-based dependencies

**Relevance:** Direct implementation reference for Blast Radius import graph construction.

---

#### pytest-impacted
**Evidence Type:** [VERIFIED FACT]
**Source:** SRC-010
**Confidence:** HIGH
**Date:** 2026-11-21

**Key Functionality:**
- Reverse dependency graph traversal via NetworkX
- Handles conftest.py, pytest_plugins, invalidation patterns
- Transitive dependency tracing from changed modules to test modules
- __init__.py changes count as changes to entire package

**Relevance:** Direct implementation reference for reverse import walk and edge cases.

---

#### pytest-diff-selector
**Evidence Type:** [VERIFIED FACT]
**Source:** SRC-013
**Confidence:** HIGH
**Date:** 2026-11-21

**Key Functionality:**
- AST-based call graph construction
- Line-number-aware diff scanning
- Finds paths from changed code to tests through the call graph

**Relevance:** Reference for symbol-level call graph construction from patches.
