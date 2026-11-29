# P10 — Python Static-Analysis Failure Modes

## Reliability classes

- **Relatively safe under controlled assumptions:** AST extraction of explicit definitions/imports, exact path normalization, baseline file ownership, resolvable pytest fixture declarations.
- **Approximate:** call graphs, aliases, import visibility, inheritance, symbol ownership, literal `getattr`, decorators and dynamic fixture discovery.
- **Fundamentally incomplete from static source alone:** opaque reflection, runtime-generated imports, monkey patching, configuration-loaded values, arbitrary callbacks, C-extension behavior and environment-dependent dispatch.

“Safe” means useful with conservative widening, not complete semantic understanding.

## Parser attacks

| Case | Failure | Required behavior |
|---|---|---|
| Incomplete diff hunk | Hunk is not a Python module | Parse against base source spans only if permitted; otherwise file-level fallback |
| Multiple hunks/files | A path/hunk is skipped | Enumerate every path and hunk; partial parse widens |
| Decorator changes | Wrapper replaces callable | Map decorator and target; unresolved decorator widens |
| Nested/multiline defs | Naive line matching misses spans | Scope-aware source spans or file-level map |
| Async defs | Definition kind missed | Normalize async/sync ownership |
| Function-local import | Module-level scan misses dependency | Mark nested import; widen if unresolved |
| Relative import | Needs package context | Resolve from pinned tree; unresolved edge widens |
| Type annotations | Version/config-dependent evaluation | Do not assume annotation is runtime-neutral |
| Syntax-version drift | Parser/runtime mismatch | Pin actual starter interpreter/toolchain |
| Encoding/unusual identifier | Decode/tokenization failure | Fail closed on undecodable source |

## Binding attacks

Shadowed names require scope-qualified identity; aliases and re-exports require origin chains; wildcard exports can be dynamic; conditional definitions require retaining every possible target; `exec`/dynamic assignment requires widening; class attributes require MRO/override awareness; duplicate symbols must remain a multimap rather than overwrite one owner.

## Runtime attacks

`getattr`, `setattr`, `__getattribute__`, descriptors, metaclasses, monkey patching, decorators, entry-point registries, dynamic imports, shared mutable variables, import-time effects, callbacks and C extensions undermine a claim of complete static call/name graphs.

## NameRTS applicability

NameRTS is the closest researched Python RTS design: code-element/name bipartite graph, import visibility and context-aware pruning. Reported results came from 500 commits across 10 other Python projects; the paper reports two unsafe commits. Its affected-test safety metric is not the RWX failing-test-ID metric. Some metadata is bytecode-derived and interpreter-version sensitive. The official rule text explicitly names coverage/import/fixture maps but not every accessed-name or bytecode artifact.

**Decision:** research hypothesis only. Do not copy the implementation or enable its pruning in the first candidate. If permission is clarified, test AST span mapping first, then name metadata separately.
