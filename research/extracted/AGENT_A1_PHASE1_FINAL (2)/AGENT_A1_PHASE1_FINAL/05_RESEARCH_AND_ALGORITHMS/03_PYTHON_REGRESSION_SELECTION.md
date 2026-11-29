# Python-Specific Regression-Test Selection

## 1. Why Python complicates RTS

Python is dynamically typed and permits runtime behaviors that defeat simplistic static call graphs. Relevant sources of imprecision include:

- Dynamic attribute lookup, `getattr`/`setattr`, descriptors and `__getattr__`.
- Runtime method dispatch, inheritance, metaclasses and monkey patching.
- Decorators and registration/plug-in mechanisms.
- Callback invocation by external libraries.
- Dynamic imports and `importlib.import_module`.
- Reflection and runtime-generated code (`eval`/`exec`).
- Shared mutable globals and process-wide state.
- Import-time side effects and package initialization.
- Function aliases, closures, higher-order functions and callbacks.

A file-level import relation can be too broad because importing one package can make a large fraction of the repository visible to tests. A call graph can be too narrow if it misses dynamic dispatch or externally invoked callbacks. A viable method therefore needs to combine evidence and explicitly represent uncertainty.

## 2. Directly relevant Python RTS literature

NameRTS is the most direct match found: it avoids relying solely on a conventional precise call graph. It creates code-element/name relationships, uses definitions and references, tracks imports, and prunes name-matching expansion using context and information from test execution. The paper reports strong savings and high—but not perfect—affected-test safety on its external Python benchmark.

A 2021 Python RTS tool study investigates coverage-based selection in CI. Its reported mutation-based evaluation describes different miss rates for different coverage granularities. The main lesson for RWX is not to treat coverage as a proof that unexecuted code is irrelevant; measurement quality and test-data construction matter.

## 3. What sqlglot must establish in Phase 2

Do not assume the selected method's published project mix resembles sqlglot. Phase 2 should characterize:

- Python version used by the competition image.
- Project package roots and import topology.
- Number and kinds of tests in `tests.json`.
- Whether test IDs map to test files, test functions or parametrized cases.
- Existing fixtures and shared setup/teardown.
- Pytest plugins, collection hooks and test isolation.
- Dynamic imports, registry/decorator patterns and shared global state.
- Test durations and long-tail skew.
- Coverage collection overhead and completeness.

## 4. Likely failure modes to explicitly test

1. **External callback:** code is invoked by a framework/library that does not appear as a direct call in analyzed project source.
2. **Dynamic import:** a module is loaded from a string or registry at runtime.
3. **Monkey patch:** a name is rebound during test setup or by a plugin.
4. **Shared state:** test behavior depends on a shared object/global not captured by local dependency edges.
5. **Decorator/registry:** changing a registered implementation affects consumers indirectly.
6. **Class override:** method resolution changes through inheritance or subclass registration.
7. **Import side effects:** a changed module has effects during import before a test calls an exposed function.
8. **Generated code/reflection:** static parsing cannot resolve the runtime name.

For every unresolved case, widen selection rather than declaring it irrelevant.

## 5. Evidence status

The feature list above is a technical risk taxonomy inferred from Python semantics and discussed in Python RTS research. Whether each construct occurs in the pinned sqlglot revision remains **unverified until the official starter and repository are inspected in Phase 2**.
