# Safety Validation Methodology

## Safety dimensions

1. **Input coverage:** all patch file paths and change forms are classified; unknown paths are surfaced.
2. **Dependency completeness:** direct and transitive relationships used by selection are traceable to permitted baseline maps.
3. **Python dynamism:** unresolved imports, reflection, dynamic dispatch, monkey patching, decorators, global/shared state and import-time effects increase uncertainty.
4. **Test discovery:** tests without usable coverage or known fixture edges are not silently treated as unrelated.
5. **Fallback monotonicity:** increasing uncertainty must never narrow the candidate set.
6. **Evaluation separation:** ground-truth answers are consumed only by the external evaluator.

## Safety experiments

| ID | Technique | Main risk | Evidence / acceptance |
|---|---|---|---|
| SAFE-01 | File overlap | Coarse false negatives from indirect effects | Zero missed practice failures; fallback on unknown paths |
| SAFE-02 | Import map | Dynamic import / re-export gaps | Include importer closure conservatively; audit unresolved imports |
| SAFE-03 | AST symbols | Alias, descriptor and dynamic dispatch gaps | Unknown binding must widen to containing module/file candidates |
| SAFE-04 | Name graph | Incorrect name binding / over-pruning | Compare against sample failure labels and held-out structural tests |
| SAFE-05 | Coverage | Unexecuted path absent from baseline coverage | Coverage absence is not proof of irrelevance; combine with imports/fixtures |
| SAFE-06 | Fixture mapping | Indirect fixture/conftest dependency | Unknown fixture references widen tests sharing relevant fixture scope |
| SAFE-07 | Dynamic Python catalogue | Reflection, monkey patch, globals, import effects | Predefined synthetic code cases; conservative expansion required |
| SAFE-08 | Fallback monotonicity | Faulty risk controller returns fewer tests | Property test: adding uncertainty flags cannot remove selected IDs |
| SAFE-09 | Stale metadata | Maps built from wrong pinned tree | Hash/commit mismatch triggers broad fallback or controlled fatal error |

## Fallback policy (hypothesis)

- Known, supported path and high-quality baseline evidence: use direct and transitive candidate union.
- Changed import/config/fixture/`__init__.py`, unresolved symbol, or dynamic marker: include wider module/file/import/fixture scope.
- Unsupported patch shape, source file unknown to metadata, metadata mismatch or parser failure: select all numbered tests as the fail-safe if `tests.json` is still valid.
- Corrupt test inventory or inability to produce valid output: controlled fatal error; do not fabricate test IDs.

The fallback hierarchy is an empirical policy, not a mathematical guarantee that all unseen failures are covered. It must be validated on sample answers and structural tests.

## Formal versus empirical claims

A static graph can only claim formal safety if its dependency model is demonstrably conservative for the language constructs in scope. A dynamic Python program makes a complete static call graph difficult; do not label empirical zero-miss performance as a proof. Report: formal argument, observed sample recall, structural scenario results, statistical estimate (only if calibrated), and untested assumptions separately.
