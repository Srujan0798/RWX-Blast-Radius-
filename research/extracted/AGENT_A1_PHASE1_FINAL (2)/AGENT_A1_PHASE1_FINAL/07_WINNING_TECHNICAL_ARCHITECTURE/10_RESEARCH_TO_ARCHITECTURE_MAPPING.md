# 10 — Research-to-Architecture Mapping

## 1. Rothermel & Harrold — safe regression test selection

**Reference:** “A Safe, Efficient Regression Test Selection Technique,” ACM TOSEM, 1997, DOI 10.1145/248233.248262.  
Source: https://doi.org/10.1145/248233.248262

Transferable principle:
- Safe RTS is defined relative to explicit assumptions and dependency/control-flow models.
- A selector should over-approximate potentially affected tests when required for safety.

RWX adaptation:
- Use the concept to justify conservative reachability and fallback.
- Do not claim a formal safety proof for a Python heuristic unless assumptions cover all relevant dynamic semantics.
- Coverage and dependency maps are evidence sources, not automatically complete proof.

## 2. Yoo & Harman — RTS survey

**Reference:** “Regression testing minimization, selection and prioritization: a survey,” 2012, DOI 10.1002/stvr.430.  
Source: https://doi.org/10.1002/stvr.430

Transferable distinction:
- Minimization removes redundant tests from a suite.
- Selection identifies tests relevant to changes.
- Prioritization orders tests to improve early fault detection.

RWX adaptation:
- The main score is selection plus worker makespan and CPU. It does not reward early first-failure detection explicitly.
- Ordering tests within a worker does not change the simulated load if durations are fixed; partitioning matters.

## 3. NameRTS — Python name dependency graph

**Reference:** Wang, Pradel & Liu, “Names Are All You Need: Effective and Safe Regression Test Selection for Python,” arXiv:2605.25356, 2026.  
Source: https://arxiv.org/abs/2605.25356

Transferable principle:
- Model code elements and names in a bipartite graph.
- Use definitions/uses and import visibility to propagate impact without requiring a complete Python call graph.
- Control over-expansion with context-aware pruning.

RWX adaptation:
- Start with a static-only or additive graph derived from pinned baseline.
- Use coverage/fixture/import maps as independent evidence.
- Only add per-test accessed-name and dynamic-import metadata if the organizer accepts it as permitted baseline-derived information.
- Preserve dynamic/critical paths by widening.

Limit:
- Paper measures affected test files; RWX charges for omitted *failing tests*. Affected-test safety and failing-test safety are not equivalent.
- The paper reports 99.6% affected-test safety and two unsafe commits; this is not a zero-miss guarantee.

## 4. Ekstazi — dynamic file dependencies

**Reference:** Gligoric, Eloussi & Marinov, ISSTA 2015, DOI 10.1145/2771783.2771784.  
Source: https://doi.org/10.1145/2771783.2771784

Transferable principle:
- Per-test dynamic file dependencies can capture relationships missed by static analysis.
- A baseline execution can record which files each test touches.

RWX adaptation:
- Consider baseline-only dependency capture as an experiment, not assumed permitted. The official page explicitly lists coverage/import/fixture maps; clarify whether additional dynamic dependency traces are within the allowed map category.
- Do not include historical patch-specific failure data or test outcome answers.

Limit:
- Original evaluation is Java/JUnit; do not transfer its effectiveness percentages directly to Python/pytest.

## 5. PyCG — Python call graph

**Reference:** Salis et al., “PyCG: Practical Call Graph Generation in Python,” arXiv:2103.00587.  
Source: https://arxiv.org/abs/2103.00587

Transferable principle:
- Assignment-based static analysis can produce useful approximate call graphs.
- The paper reports high precision (~99.2%) and lower recall (~69.9%) on its benchmarks.

RWX adaptation:
- Treat call edges as positive candidate-expansion evidence, not proof that unconnected tests are unaffected.
- Any call-graph gap around reflection, callbacks, dynamic dispatch or monkey-patching triggers broadening.

## 6. Coverage.py and pytest-cov contexts

**References:**
- https://coverage.readthedocs.io/en/7.14.3/contexts.html
- https://pytest-cov.readthedocs.io/en/latest/contexts.html

Transferable principle:
- Dynamic contexts can record which test executed a line; pytest-cov documents `--cov-context=test` with test ID and setup/run/teardown phase.

RWX adaptation:
- This is a practical way to generate per-test coverage relationships at baseline build time.
- Official RWX page permits coverage maps and permits running sqlglot tests during build. Per-test contexts are strongly aligned with a coverage map, but exact artifact design should still be checked against organizer wording if any concern exists.

## 7. Longest Processing Time first (LPT)

Algorithmic principle:
- Sort test jobs by descending recorded duration and assign each to the least-loaded worker.
- Compare k from 1 to 8 under the RWX fixed worker surcharge.

RWX adaptation:
- Optimize `max worker load + 2k`, not makespan alone.
- Measure selector CPU separately.

## 8. Research conclusions

- Use graph reachability as an efficient representation, not as a substitute for semantic certainty.
- Treat per-test coverage and file/import/fixture maps as distinct evidence.
- Use union for safety-oriented combination.
- Use intersection/pruning only as a controlled experimental variant.
- Treat any learned confidence as uncalibrated until demonstrated.
- Keep test selection, worker scheduling and selector CPU as separate measured components.
