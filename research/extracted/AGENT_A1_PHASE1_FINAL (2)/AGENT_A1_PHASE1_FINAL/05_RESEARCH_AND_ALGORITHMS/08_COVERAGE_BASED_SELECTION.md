# Coverage-Based Test Selection

## 1. Coverage as an observed relation

Coverage connects a test execution to code elements it actually executed. Possible granularities include file, line, branch, function and class. Finer granularity can improve selectivity, but it may also be more expensive and more vulnerable to instrumentation/measurement gaps.

Per-test coverage is most useful when a changed line or element is mapped back to the tests that executed it. Coverage is not semantic dependency by itself: unexecuted code can still affect a test through callbacks, imports, reflection, shared state, optional branches or conditions not covered on the baseline.

## 2. Python tooling

Coverage.py supports contexts that can distinguish coverage by test context when configured appropriately. `pytest-cov` can integrate with pytest. The exact compatibility, setup and cost under the competition's permitted build environment must be tested locally.

## 3. Research caution

A Python RTS paper based on coverage reports differing missed-fault rates by granularity in its evaluated projects: file-level results were reported with lower miss ranges than line-level selection in that study. This cautions against assuming that the finest granularity is always safest. Dataset, mutation model and instrumentation matter.

## 4. Recommended role in a hybrid method

Use coverage as **positive impact evidence**: if a test executed a changed element or its containing source region in the baseline, include it unless the selector can justify otherwise under the official rules. Combine coverage with static import/name/fixture relationships to widen selection for effects not directly covered at the changed line.

A conservative union of coverage and structural dependencies is a testable hypothesis. It may select too much, so quantify both cost and misses. Do not treat absence from a coverage map as proof of non-impact.

## 5. Phase 2 experiment

Compare file-level, function-level and line-level maps where feasible. Include instrumentation overhead, build duration, memory, output artifact size and scorer performance. Any context per test must map correctly to RWX test identifiers, including parametrization and setup/teardown semantics.
