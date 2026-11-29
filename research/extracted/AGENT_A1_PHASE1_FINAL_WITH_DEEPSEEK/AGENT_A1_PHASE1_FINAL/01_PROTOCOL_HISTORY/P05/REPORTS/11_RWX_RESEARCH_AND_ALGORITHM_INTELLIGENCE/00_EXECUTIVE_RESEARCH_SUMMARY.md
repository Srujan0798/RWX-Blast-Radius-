# Executive Research Summary

## 1. Bottom line

The most directly relevant recent research is **NameRTS: Names Are All You Need: Effective and Safe Regression Test Selection for Python** (Wang, Pradel and Liu, arXiv:2605.25356, 2026). It models a Python program using a bipartite graph of code elements and names, with definition/use relations, import visibility, bytecode-derived name-use metadata, reachability, and context-aware pruning. In its own benchmark (500 commits across 10 Python projects), the paper reports 69.90% average test-file skipping, 45.59% end-to-end testing-time reduction and 99.6% commit-level affected-test safety. These are **paper-reported results on another dataset**, not results on sqlglot or RWX. The paper also reports two unsafe commits, so it is not a zero-miss guarantee.

For RWX, NameRTS should be treated as an architectural reference, not imported as a finished selector. The official penalty is +300 simulated seconds for a commit with at least one omitted failing test. NameRTS's safety metric concerns affected test files, not necessarily the set of failing test IDs used by RWX. These are different ground-truth targets.

## 2. Recommended research-derived hypothesis

Evaluate a **conservative baseline-derived hybrid selector** with five evidence layers:

1. **Test coverage:** per-test file/line/function coverage collected from the pinned baseline if permitted by the official build rules.
2. **Import and fixture relations:** static import dependencies and test-fixture relationships, using only allowed baseline-derived maps.
3. **Python structural dependencies:** module/class/function/shared-variable/name relationships, inspired by NameRTS; account for definitions, uses, import visibility, class hierarchy and ambiguous attributes.
4. **Patch-to-element mapping:** parse the incoming diff and map changed source ranges/elements to precomputed baseline elements, additions/deletions and file-level fallback.
5. **Conservative fallback:** widen selection where dynamic behavior or unresolved dependencies are involved—e.g. dynamic imports, reflection, monkey patching, decorators/registries, external callbacks, shared mutable state or parse failure.

This is a **hypothesis**. It must be tested on the official sample evaluator before any architecture is accepted. The exact legality of richer baseline runtime metadata (e.g. per-test accessed-name sets or function-invocation probes) is unresolved beyond the explicitly documented allowed maps; seek organizer clarification if the team intends to use such data.

## 3. Research synthesis

| Research family | Strength | Limitation for RWX | Proposed use |
|---|---|---|---|
| Safe RTS / CFG change traversal | Formal safety reasoning under controlled-program assumptions | Dynamic Python features and complete CFG/call modelling are difficult | Adopt the safety mindset and over-approximation principle |
| File-level dynamic dependencies (Ekstazi) | Practical, framework-integrated dependency capture | Python eager imports can make file-level maps extremely broad | Use as a coarse fallback / evidence layer, not sole selector |
| NameRTS | Python-specific name-level bipartite graph; balances fine-grained matching and context pruning | Still has rare misses; requires metadata/instrumentation; external benchmark differs | Leading research hypothesis to adapt conservatively |
| PyCG-style call graphs | Resolves some assignments, higher-order calls, closures and inheritance | Reported recall ~69.9% in its benchmark; incomplete graph is unsafe as sole basis | Supplementary evidence only; widen when unresolved |
| Coverage RTS | Direct per-test executed-code relation | Coverage is dynamic evidence, not semantic dependency; absent path does not prove irrelevance | Core positive-evidence map, combined with static dependencies |
| Hybrid file + method RTS | Combines coarse safe dependencies with finer call relations | Published method is Java-oriented; callback gaps remain | Design pattern to explore, not a direct port |
| Test prioritization | Reorders tests to expose faults earlier | RWX scores selected test sets and worker makespan, not time-to-first-failure | Low priority unless order changes measured CPU/makespan |
| LPT worker scheduling | Classical makespan heuristic for identical machines | RWX also charges per nonempty worker and total CPU | Compare k=1..8, LPT plus measured CPU and worker cost |

## 4. Main safety lesson

A selector that omits one failing test incurs a 300-second penalty for that commit, regardless of how many other tests it correctly skips. An aggressive fine-grained dependency model may save many test seconds but lose heavily if a single dynamic dependency is missed. The correct unit of risk is therefore:

`p_miss(commit) = P(at least one failing test for this commit is omitted)`

not the average number of omitted tests. The probability is unknown before experiments and must not be fabricated.

## 5. High-value Phase 2 questions

1. What exact Python version and dependency environment are used by the scorer? This controls AST/bytecode compatibility.
2. Which baseline-derived artifacts are explicitly permitted? The rules name coverage, imports and fixture maps. Confirm whether NameRTS-like per-test accessed-name and invocation metadata are allowed.
3. Can all tests be run at build time within the 10-minute / 8-GB build envelope, and what overhead does coverage add?
4. How does the selector map deleted/renamed elements and patch hunks to base elements?
5. What fallback policy prevents misses on dynamic or unsupported constructs?
6. Does worker assignment using LPT for each k=1..8 improve the actual aggregate score after CPU-time cost?

## 6. Research integrity and limits

- NameRTS's reported 99.6% safety is not a formal 100% guarantee and refers to affected test files in its dataset.
- Its benchmark uses 10 external Python projects, 500 commits, and paper-defined ground truth; it is not sqlglot.
- PyCG precision/recall are benchmark-specific and cannot be equated with test-selection safety.
- Ekstazi and JcgEks are primarily Java-oriented studies; their principles may transfer, but implementations and numeric results do not automatically transfer to Python.
- Research sources were inspected online; no paper reproduction or official RWX code execution occurred in P05.
- NameRTS's public repository was inspected at source/README level, not cloned and run. License review was textual, not legal advice.

## 7. Decision

Advance the conservative hybrid selector as a **Phase 2 experimental candidate**, not as a selected final algorithm. The experiment must measure exact missed-failing-test count and total official score on permitted sample data, with held-out commits used for tuning discipline. If zero misses cannot be demonstrated on the available sample, evaluate a broader fallback. Final selection must depend on the scorer, not paper prestige.
