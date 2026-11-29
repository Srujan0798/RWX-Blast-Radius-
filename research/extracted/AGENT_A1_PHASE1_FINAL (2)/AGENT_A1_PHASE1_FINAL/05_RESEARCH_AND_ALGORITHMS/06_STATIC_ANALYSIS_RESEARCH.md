# Static Program Analysis Research

## 1. Candidate analysis layers

| Technique | Information extracted | Main strength | Main risk |
|---|---|---|---|
| Python AST | Syntax tree, definitions, imports, decorators, assignments | Standard-library parser; fast structural view | Does not resolve all runtime name/call behavior |
| Tree-sitter | Concrete syntax tree and robust source parsing | Useful for source elements and byte-range mapping | Grammar and semantic resolution remain separate concerns |
| Symbol table / scope analysis | Names, definitions, scopes, bindings | More precise than file-level relations | Dynamic rebinding, reflection and attributes |
| Import graph | Module/package imports | Simple and useful for coarse propagation | Eager imports can over-select broadly |
| Call graph (PyCG-like) | Potential caller/callee relations | Handles several Python constructs via assignment analysis | Reported recall is not complete; cannot safely stand alone |
| Bytecode inspection | Loaded instruction/name-use facts | Sees compiled names and some implicit behavior | CPython implementation/version sensitive; build and runtime parity required |
| Control/data-flow graphs | Execution paths and value flow | Supports slicing and changed-path analysis | High complexity and incomplete dynamic semantics |
| Program slicing | Statements/elements influencing a criterion | Explains indirect impact | Cost and precision vary; requires sound dependence model |

## 2. PyCG

PyCG builds an assignment graph and resolves possible calls from function/variable/module assignments. The ICSE 2021 paper reports approximately 99.2% precision and 69.9% recall in its evaluation. High precision means many reported edges may be correct; recall below 70% means a substantial portion of true relationships were not recovered in that benchmark. For a selector where missing one dependency can cause a 300-second penalty, PyCG-style edges may supplement other evidence but should not be the sole safety mechanism.

These figures are paper-specific and not sqlglot measurements.

## 3. AST and bytecode

AST parsing is an attractive first layer because it is built into Python and does not require arbitrary execution. It can identify changed definitions, imports, decorators, class members and assignment patterns. However, AST alone does not resolve all dynamic names or runtime call targets.

Bytecode can expose name references and runtime-compiled details that are not obvious from an AST. But the Python `dis` documentation records version-specific changes to the bytecode instruction set and disassembly details. A build-time artifact generated under a different Python interpreter from the scoring image may be inconsistent. First inspect the official Docker image/interpreter.

## 4. Recommended analysis principle

Prefer a layered *may-impact* relation, not a fragile exact call graph:

1. Parse source and identify changed elements.
2. Map files/import parents.
3. Add module/class/function/shared-variable and name definition/use edges.
4. Add baseline coverage and fixture relations where permitted.
5. Use call graph edges as supplementary evidence.
6. Retain ambiguous/dynamic edges or widen affected tests.

The selector should over-approximate plausible impacts when uncertainty is high. A precise but incomplete call graph is not a safety proof.
