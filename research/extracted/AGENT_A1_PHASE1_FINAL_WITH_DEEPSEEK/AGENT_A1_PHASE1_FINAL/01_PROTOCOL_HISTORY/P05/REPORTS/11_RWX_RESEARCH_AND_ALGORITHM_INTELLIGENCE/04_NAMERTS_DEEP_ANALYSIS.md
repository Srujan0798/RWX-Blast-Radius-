# NameRTS — Deep Technical Analysis

**Paper:** You Wang, Michael Pradel, Zhongxin Liu, “Names Are All You Need: Effective and Safe Regression Test Selection for Python,” arXiv:2605.25356, 25 May 2026.  
**Repository:** https://github.com/ZJU-CTAG/NameRTS  
**License observed in repository:** Apache-2.0.  
**Status:** Research preprint and public implementation inspected; not locally cloned, executed or reproduced.

## 1. Core idea

NameRTS models a Python program using a **bipartite graph**:

- Code-element nodes: modules, classes, functions and shared variables.
- Name nodes: identifiers used or defined by those elements.
- Definition edges connect an element to names it defines.
- Usage edges connect an element to names it uses.
- An import/visibility graph represents which names can be visible from which modules, including package relationships.

A test is selected when names accessed by that test can reach a modified code element through the graph. This is a finer-grained alternative to selecting every test that imports a changed file and avoids requiring a complete conventional Python call graph.

## 2. Representation and extraction

The paper's code-element model includes element kind, name, type, checksum, used names, file and optional containing class. The four main kinds are Module, Class, Function and SharedVariable.

The implementation's parser uses Tree-sitter Python to identify structural elements such as definitions, decorated definitions and imports. Bytecode tooling compiles/loads code objects and inspects CPython instructions/metadata to extract referenced names. A checksum component normalizes instruction representation before computing a checksum to help identify changed code elements. The import collector records import relationships and resolves module paths/aliases.

The source repository files inspected included `parser.py`, `namebdp.py`, `bytecode.py`, `import_collector.py`, `checksum.py`, `framework.py`, `evaluate.py` and `config.py`. The instrumentor directory is documented in the repository, but its entire source tree was not independently audited line-by-line in P05.

## 3. Reachability and name matching

The basic algorithm starts from changed code elements, follows definition/use relationships and name visibility, and determines which names and tests may be affected. It uses static structure plus metadata from prior test execution to limit over-expansion.

The method's key insight is not merely “use a graph.” It is that Python name binding gives a tractable intermediate representation between too-coarse file dependencies and too-incomplete conventional call graphs.

## 4. Pruning mechanisms

The paper introduces two pruning mechanisms:

### Critical-function pruning

A limited set of high-expansion/critical functions is used to guide test-execution probing and to contain dependency cascades. The paper studies a parameter N; N=500 is a result for its own benchmark, not an appropriate default for sqlglot. The paper's ablation indicates that removing critical-function pruning degrades the reported reductions materially.

### Context-aware name pruning

Name references have different confidence/context classes. The paper distinguishes ordinary names, sure attributes (e.g. `self`/`cls`-context) and ambiguous attributes. It uses same-file, import and class-hierarchy context to prune some ambiguous candidates while retaining conservative behavior where context is insufficient. Decorated/registered classes require broader handling because registries and decorators can connect code indirectly.

The paper also treats dynamic import behavior by intercepting/recording `importlib.import_module` during its analysis workflow. Such information is runtime-derived and therefore must be considered separately from the competition's expressly listed baseline maps.

## 5. Paper-reported evaluation — not RWX evidence

The paper evaluates 500 commits from 10 Python projects and reports:

- 69.90% average test-file skipping.
- 45.59% end-to-end testing-time reduction.
- 99.6% affected-test safety.
- Comparison baseline BabelRTS at 76.6% safety in the reported dataset.
- A comparison to EkstaP that is reported as fully safe but much less selective (7.42% test-file skipping and 3.10% end-to-end time reduction).

**Important metric mismatch:** the paper's ground truth identifies affected test files/commits. RWX adds a penalty when any *failing test ID* for a commit is omitted. “All affected test files selected” is not logically identical to “all failing tests selected” unless the mapping and evaluation semantics establish that equivalence. Do not claim NameRTS's 99.6% proves RWX safety.

## 6. Two reported unsafe cases

The paper reports two unsafe commits among its 500-commit dataset. The discussion identifies cases involving shared state/isolation behavior and an external-library callback (e.g. a callback to a project function invoked outside the analyzed project call relationships). These examples are exactly why a fine-grained graph needs conservative escape hatches.

The paper also notes important limitations, including constructs such as `eval`/`exec` and external validity limited to its selected Python projects and commit sample. Its result is empirically strong but not a universal formal guarantee.

## 7. Cost and runtime implications

The paper reports total NameRTS overhead around 10.04% in its evaluated setting, split across instrumentation, selection and initialization. It reports that test-time savings pay for the setup after several commits on average. Those costs are not RWX measurements. The competition has a fixed build-time budget and a runtime container with tight CPU/memory limits; only locally measured Phase 2 costs can support adoption.

Bytecode analysis is CPython-version-sensitive. The Python `dis` documentation notes instruction and bytecode changes across Python releases. The exact scorer interpreter version must be identified before any bytecode-based representation is trusted.

## 8. RWX adaptation assessment

### Potentially transferable

- Bipartite code-element/name graph as a dependency representation.
- Separate definition and usage edges.
- Module/class/function/shared-variable element classes.
- Import visibility and package-parent awareness.
- Context-sensitive handling of `self`/`cls` and class hierarchy.
- Conservative treatment of ambiguous attributes and decorators/registries.
- Incremental re-analysis of changed base elements.

### Not automatically transferable

- The benchmark's N=500 critical-function threshold.
- Paper's test skip/time reduction percentages.
- Runtime instrumentation/probing in the scored selector.
- Per-test accessed-name metadata without checking permission boundaries.
- Paper's affected-test-file safety as a proxy for RWX failed-test completeness.
- Its supported Python versions and dependencies without checking the official build image and repository-size limit.

### Critical compliance question

The RWX rules expressly permit baseline-derived coverage, import and fixture maps, and permit running the sqlglot tests during build. They prohibit patch-to-failing-test or edit-kind-to-failing-test lookup tables. Whether a richer baseline metadata artifact—per-test accessed-name sets, critical-function invocation traces or runtime-import observations—is within the permitted baseline-analysis scope should be confirmed with organizers before implementation. Do not infer permission solely because a research paper uses it.

## 9. Phase 2 experiments required

1. Identify the exact competition Python interpreter and package versions.
2. Inspect whether sqlglot's AST/bytecode and imports can be mapped reliably.
3. Compare AST-only structural dependency extraction with a NameRTS-style name graph.
4. Measure build-time metadata generation overhead and artifact size.
5. Evaluate conservative vs context-pruned graph reachability using the sample scorer.
6. Record missed failing tests, not only affected test files.
7. Test dynamic-import, decorator, monkey-patch, external callback and shared-state edge cases where present in the project.
8. Tune critical-function threshold only on a training split; reserve commits for held-out validation.
9. Keep the selector deterministic, offline and below runtime limits.

## 10. Verdict

NameRTS is the most relevant research lead, not a proven RWX solution. Adopt its graph model as one candidate architecture, use the paper's limitations to define fallback cases, and require zero observed RWX misses on permitted validation data before considering a selective policy competitive. This sample-level result is necessary but not proof of final generalization.
