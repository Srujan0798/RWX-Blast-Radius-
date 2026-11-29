# Required architecture corrections

1. **Make baseline-first implementation mandatory.** Inspect official starter and run `make sample` before building advanced logic.
2. **Separate evidence indexes.** Keep coverage, import, fixture, file, symbol and name relationships separate with edge provenance and confidence; merge only at candidate-union layer.
3. **Treat coverage as positive evidence only.** Never exclude solely because a test did not cover a changed line/module in baseline.
4. **Patch failures widen.** Unsupported diff syntax, rename ambiguity, unknown path, parser error or stale base revision must trigger broad/full selection when inventory is trustworthy.
5. **Inventory corruption is distinct.** If test metadata itself is corrupt, do not serialize a partial guessed response; surface controlled fatal failure through the actual permitted interface.
6. **Gate AST/name/NameRTS.** Keep them off by default until permission and measured total-score benefit are established.
7. **Optimize full objective.** Use integer-ms loads, `max_load + 2000*k`, then include actual selector user+system CPU in comparisons.
8. **Use virtual workers only.** Worker lists are schedule representation, not an instruction to spawn processes.
9. **Stabilize determinism.** Sort equal-duration tests by test ID; stable output ordering; repeat-run byte comparison.
10. **Bound resources.** Single-process runtime target, compact arrays, no runtime network, no unnecessary Python packages.
11. **Separate model development from code acceptance.** Model outputs are proposals; tests, code review and official scoring are authoritative.
12. **Require license/SBOM gate.** No copied implementation or dependency without exact revision and license review.
