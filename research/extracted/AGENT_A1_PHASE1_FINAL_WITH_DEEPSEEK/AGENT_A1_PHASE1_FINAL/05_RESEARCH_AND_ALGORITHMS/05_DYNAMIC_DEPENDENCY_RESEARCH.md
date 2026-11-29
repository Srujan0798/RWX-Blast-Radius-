# Dynamic Dependency Analysis Research

## 1. Ekstazi

Gligoric, Eloussi and Marinov's Ekstazi tracks dynamic dependencies of tests on files and selects tests whose recorded dependencies intersect modified files. Its practical strength is that dependencies are observed from actual test runs rather than inferred solely from static source structure. The paper evaluates Java/JUnit projects and reports meaningful end-to-end time savings in its own setting.

### Transferable principles
- Capture dependencies at test granularity.
- Store baseline dependency records.
- Reuse records incrementally when unaffected inputs remain unchanged.
- Make invalidation explicit and auditable.
- Treat missing/corrupt metadata conservatively.

### Python-specific limitation
Python eager imports can make file-level observations extremely broad. NameRTS's paper reports that in its comparison, file-level import dependency (EkstaP) is fully safe but selects most of the code/test space: the study notes very high import fanout, with many files imported by each test. This illustrates a classic safety/selectivity trade-off.

## 2. DynaPyt

DynaPyt is a Python dynamic-analysis framework with a hierarchy of instrumentation hooks and selective instrumentation. Its study reports runtime overhead from roughly 1.2x to 16x across its evaluated workloads. This is useful for understanding possible baseline instrumentation approaches but is not evidence that runtime instrumentation fits RWX's tight scorer budget.

## 3. Dynamic metadata in RWX

The competition allows baseline test execution for specified precomputed maps, including coverage/import/fixture information. Dynamic metadata may be useful if it can be collected during the build and stored within the repository-size and build-time limits. However, the official rule text must be interpreted narrowly: additional artifacts such as per-test name-access traces or critical-function invocation maps need explicit compliance review.

## 4. Candidate use

Treat dynamic test traces as a **baseline evidence layer**, not a universal proof of future non-impact. Runtime traces only record behaviors exercised by the baseline tests and inputs; they can miss dormant plugin paths, unexercised callbacks, optional branches and future dynamic imports.

Use dynamic data to add edges and improve selection, but keep static uncertainty widening and conservative fallbacks. If the rules or runtime do not permit an artifact, omit it.

## 5. Experiment

Compare:
- static imports only;
- per-test file dependency map;
- coverage-derived test-to-source map;
- hybrid file + coverage map;
- hybrid plus a name graph.

For each, record selector preprocessing time, metadata size, runtime cost, tests selected, missed failing test IDs and total official score. Dynamic data is valuable only if the improvement persists on held-out sample commits without a compliance violation.
