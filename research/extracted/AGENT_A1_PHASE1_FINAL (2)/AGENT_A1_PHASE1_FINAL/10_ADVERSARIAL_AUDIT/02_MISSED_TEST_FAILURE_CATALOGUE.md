# P10 — Missed-Failing-Test Attack Catalogue

One omitted failing test incurs a **300-second per-commit penalty**. Entries below are theoretical attack paths, not reproduced failures.

| ID | Trigger | Why selector misses | Conservative response | Validation |
|---|---|---|---|---|
| MT-01 | Alias / re-export | File or symbol ownership unresolved | Include importer/exporter tests; widen on ambiguity | Alias-chain patch |
| MT-02 | Wildcard import | Export set not enumerated | Widen importing package | `from x import *` case |
| MT-03 | `getattr` / `setattr` | String-based target invisible | Widen module/package | Dynamic attribute test |
| MT-04 | Reflection / `globals()` / `locals()` | Runtime-selected binding | Full-suite fallback for affected region | Reflection fixture |
| MT-05 | Monkey patch | Runtime binding differs from source | Include patching tests and module consumers | Monkey-patch case |
| MT-06 | Decorator registry | Registration/dispatch implicit | Widen registry consumers | Decorator dispatch |
| MT-07 | Inheritance / override | Parent edit affects subclass dispatch | Include descendant tests or module fallback | Base-class method patch |
| MT-08 | Descriptor / metaclass | Attribute behavior computed at runtime | Widen owning package | Descriptor test |
| MT-09 | Shared mutable global | Cross-test/import state coupling | Include importing tests | Global-state test |
| MT-10 | Import-time side effect | Test fails during collection/import | Include importer tests, not coverage-only hits | Import-error test |
| MT-11 | Dynamic import | Computed module path | Widen package/full suite | Dynamic-import test |
| MT-12 | Indirect fixture | Fixture reaches changed code | Include fixture consumers | Indirect fixture test |
| MT-13 | Autouse/plugin fixture | Plugin behavior hidden from local fixture map | Widen package/full suite | Autouse/plugin test |
| MT-14 | Callback/event hook | Registration and invocation disconnected | Include registrations/consumers | Callback test |
| MT-15 | External configuration / registry | Runtime behavior selected by config | Include registry/config tests | Config-driven test |
| MT-16 | Multi-file patch | Parser stops after first path/hunk | Union all changed paths; fallback if partial | Multi-file diff |
| MT-17 | Rename/delete/add | Status/path normalization fails | Include old and new paths; unknown side widens | Rename/add/delete |
| MT-18 | Comment-only/syntax change | Comments not promised harmless; parse failure | File/whole-suite widening as appropriate | Comment-only / invalid syntax |
| MT-19 | Import cycle | Traversal loops or drops edges | Cycle-safe traversal; widen on ambiguity | Cyclic synthetic repo |
| MT-20 | Stale metadata | Map base differs from patch base | Reject map and widen | Hash mismatch |
| MT-21 | Duplicate basenames/parametrized IDs | Path→single-ID loss | Maintain path→multiple exact test IDs | Duplicate basename suite |
| MT-22 | Uncovered new module/path | Missing coverage treated as no impact | Absence is not negative evidence | Add module with hidden path |
| MT-23 | Quoted/unicode/path traversal | Path parser/canonicalizer fails | Reject mapping and fallback | Unusual path fixtures |
| MT-24 | Test file cannot import | Coverage may miss collection-time failures | Include plausible import dependencies | Collection/import failure |

The sample answers give failing test IDs, not the full semantic affected-test set. Report failing-test recall and missed commits; `selected_nonfailing_count` is only a cost diagnostic, not proof of semantic false positives.

**Safety rule:** unknown, malformed or weakly resolved dependencies widen selection, never shrink it.
