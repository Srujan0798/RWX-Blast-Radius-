# Generalization and Hidden-Change Robustness

## Threat model for unseen patches

1. **New/renamed/deleted function or module:** old coverage cannot directly describe new code; map enclosing structure and widen if unresolved.
2. **Imports and package initialization:** Python eager import executes parent-package and module-level code; imports can create broad effects.
3. **Class/inheritance changes:** subclass override, base class change and MRO alterations can redirect behavior; expand descendants/related methods where resolvable and widen on ambiguity.
4. **Dynamic dispatch and callbacks:** static call targets may be incomplete; preserve ambiguous candidates or fallback.
5. **Reflection/metaprogramming:** `getattr`, descriptors, decorators, metaclasses, module `__getattr__`, monkey patching and registries may create edges not visible in basic AST.
6. **Dynamic imports/eval/exec:** generated names and code can invalidate static maps; broad fallback.
7. **Shared state/global writes:** tests may interact through module globals, caches, environment variables or process-wide registration; identify broad global-state changes and widen.
8. **Fixture/config changes:** `conftest.py`, pytest config, environment setup and test helpers can affect many tests; use fixture maps and broad fallback.
9. **Multi-file patch:** union all change impacts before selection; do not independently emit/overwrite per-file test sets.
10. **Parser/version drift:** parser behavior must match the pinned runtime and source; mismatch triggers full or package fallback.

## Generalization protocol

- Keep sample commit answer labels exclusively in evaluator-side measurement.
- Partition commits into development/tuning and held-out validation before tuning thresholds.
- Prefer change-type-held-out tests where categories are documented; do not tune based on hidden final patches.
- Report count of held-out commits, number of missed commits, omitted failing tests, selected tests, simulated score, CPU time and fallback frequency.
- Include synthetic adversarial patches for parser/edge-case tests, but do not turn their labels into product lookups.
- Change one component per ablation.
- Freeze the selected policy before final unseen evaluation.

## Safety language

“Zero misses on the supplied sample” is an empirical result on that sample, not a formal guarantee. “Safe” should be reserved for a proof under explicit assumptions; otherwise use “no observed misses.”
