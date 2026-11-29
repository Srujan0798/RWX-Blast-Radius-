# 11 — Engineering Implications (for Phase 2, not a build)

Classes: each statement is tagged. Nothing here was built against practice or final data in P02.

## 11.1 The problem decomposed into known problem classes

| Class | What the competition needs from it | Literature anchor (verified existence) | Fit and caveat |
| --- | --- | --- | --- |
| **Regression test selection (RTS)**, safe | the set of tests that *could* be affected by the diff; recall ≈ 1 | Ekstazi, file-level dynamic dependencies (https://dl.acm.org/doi/10.1145/2771783.2771784); HyRTS, hybrid granularity (https://experts.illinois.edu/en/publications/hybrid-regression-test-selection/); STARTS, static class-level (https://dl.acm.org/doi/abs/10.5555/3155562.3155684) | sqlglot is Python; dynamic attribute/dict dispatch defeats pure static RTS, and line coverage misses attribute reads (IR-010). Hybrid file/line plus static class maps is the closest fit. INFERENCE |
| **Test impact analysis (TIA)** | ranking within the safe set, by likelihood of failing | Predictive Test Selection, Facebook (https://arxiv.org/html/1810.05286) | its learned model is trained on (change, test) outcomes; shipping such a model is UNRESOLVED/treated as prohibited (06 P5). Use the idea (features such as coverage distance and test duration), not a trained table. INFERENCE |
| **Scheduling / bin packing** | split the chosen tests across ≤ 8 workers minimising max-load + 2 s × workers | makespan minimisation on identical machines; LPT makespan ≤ (4/3 − 1/(3m))·OPT (Graham, SIAM J. Appl. Math. 17(2) 1969, Theorem 2, https://dl.acm.org/doi/10.1137/0117039) | sets are small and durations integer ms, so exact DP/ILP is feasible for small sets; LPT is otherwise near-optimal. The "+2 s per worker" term makes the worker count an explicit variable. INFERENCE |
| **Risk-aware selection (decision under uncertainty)** | include a test iff P(failure missed otherwise) × 300 s > marginal cost | expected-cost decision rule derived from the official formula (02 §5) | marginal cost is 0 for "free capacity" tests, so the decision couples with packing. EXACT from the formula; probabilities are estimates |

## 11.2 Concrete architecture consequences (INFERENCE unless stated)
1. **Pipeline:** parse diff → changed regions (file, line ranges, symbols) → map join (line coverage ∪ import closure ∪ fixture consumers ∪ static class/dict maps) → candidate set with confidence tiers → risk-aware selection → packer (fill to max load) → validated emitter.
2. **Safety-first fallbacks:** unknown file kind, unparseable diff, deleted/renamed module → wider selection, never empty.
3. **Maps keyed by test id** (not number), built offline in the labelled environment, committed as compact plain files (≤ 20 MB).
4. **No run-time sqlglot import by default** (CPU ≈ 112 ms per import in my sandbox); a pure-Python selector over precomputed maps.
5. **Determinism:** no randomness and no clock-based budgets.
6. **Known blind spots to close first** (EXPERIMENTALLY VALIDATED pre-P01, sandbox): spawn-process code in test_optimizer invisible to coverage; import-time class bodies; attribute/dict reads; fixture name mapping too narrow. Each one produced a real miss on the sample.
7. **Evaluation harness:** `tools/ref_scorer.py` as the scoring oracle for any synthetic corpus, plus the kit `score.py` for the sample (P09, after the P02 boundary is lifted).

## 11.3 Relevance of the seven modes to RWX (from Version 2 protocol; INFERENCE)

| Mode | Development-time value | Should it ship in the product? |
| --- | --- | --- |
| 1 Council ("Council of Kangs" in the protocol) | independent reviews of map design, compliance (06) and final-commit choice | No |
| 2 Hierarchical multi-agent orchestration | splitting work: maps, corpus, packer, harness | No |
| 3 Research-paper integration | RTS/TIA/scheduling literature (11.1) informs the design | ideas only, no paper code required |
| 4 Specialised skills | code-mapping and QA skills, if verified in P04 | No |
| 5 Harness and loop engineering | **high**: local scorer, corpus labeller, regression loop | the validator only |
| 6 Graph engineering | **high**: import graph, dialect inheritance, call/dispatch graph as maps | yes, as precomputed static files |
| 7 Dual-layer integration | keeps dev tooling out of the shipped image (Version 2 rule: "Do not embed the complete development AI infrastructure into the final competition product") | product = small deterministic selector + maps |

## 11.4 Relevance of the 30-skill catalogue (ALL NOT VERIFIED; P04 owns verification)
The catalogue in `02_CAPABILITY_CONTEXT/RELEVANT_SKILLS.md` is unchanged. For RWX specifically, the provisional candidates are #1 Superpowers (TDD discipline for the harness), #4 Karpathy Skills (minimal changes), #8 Graphify and #10 Understand Anything (one-off mapping of sqlglot's structure) and #13 gstack (review/QA). None should ship in the product. Design, video, writing and marketing entries (#19–#30) have no measurable effect on the score. Installation, current behaviour and compatibility of every entry are **unverified**.
