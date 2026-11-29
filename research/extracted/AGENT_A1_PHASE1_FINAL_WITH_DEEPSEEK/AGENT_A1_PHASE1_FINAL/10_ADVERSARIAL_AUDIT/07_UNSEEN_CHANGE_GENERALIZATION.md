# Unseen-change generalization attack

**Status:** theoretical failure catalogue; no hidden test or answer data was accessed.

| Change class | Minimum evidence needed | Likely blind spot | Safe behaviour |
|---|---|---|---|
| Function body | Patch hunk, file, baseline coverage/imports | Calls mediated by callbacks or reflection | select direct evidence; widen on unresolved names |
| Signature/default change | Definition, callers, keyword and positional call sites | Dynamic callers and generated calls | include callers/import dependants; fallback if unresolved |
| Class method | Class ownership, MRO, attribute references | Inheritance, descriptors, override dispatch | include class hierarchy / consumers only if permitted; else widen |
| Inheritance/MRO | Base-class and subclass relationships | Runtime class construction, metaclasses | conservative file/module expansion |
| Import edit | Changed import and reverse import map | conditional imports, re-exports, `sys.path` mutation | include importer and import-dependent tests |
| Shared/global variable | Definition, reads/writes, import-time state | aliasing and mutation through containers | module-level widening |
| Multiple-file change | all patch paths and per-file evidence | interaction between individually low-risk changes | union per-file candidates; global fallback on any parse ambiguity |
| New module | added path and imports/references | baseline metadata absent | select tests importing package or full fallback |
| Deleted module | deleted path and reverse import index | missing-path resolution | include importers and package-level tests; fallback if uncertain |
| Rename/move | reliable rename detection and old/new path mapping | Git diff similarity heuristics, path aliases | treat as delete+add if uncertain |
| Refactor | changed symbols and call graph | semantic-preserving edits that alter import/dispatch | do not infer harmlessness from refactor label |
| Cross-module dependency | import/reference chain | unresolved re-exports and package aliases | transitive conservative expansion |
| Decorator change | decorator expression and decorated target | wrapper replacement or registration effects | include definition and all known consumers; widen if dynamic |
| Dynamic reference | `getattr`, `globals`, registry, plugin name | string-built names and reflection | do not prune; select broad package set or full suite |
| Outside baseline coverage | static dependency and patch locality | runtime path newly activated by changed behavior | coverage absence is not exclusion evidence |

## Lawful test design

Use public baseline assets and synthetic, authored patches in a local copy. Do not infer hidden patch-to-failing-test labels. Partition synthetic cases by structural category; keep generated inputs and expected selector invariants in a test-only harness, not the submission image. Report per-category misses on known local fixtures, not as proof about unseen final evaluation.

## Acceptance

Every unsupported/unresolved category must deterministically widen selection or invoke a tested all-tests fallback. Any observed missed failing test in an available lawful sample blocks the candidate pending diagnosis.
