# Architecture B — Python AST Static Analysis

## Build-time extraction

Parse source files into a normalized element table:

`Element(id, file_id, kind, qualified_name, start_line, end_line, parent_id, decorators, bases, flags)`.

Extract import declarations, definitions, references, class hierarchy, selected calls, global reads/writes and likely dynamic constructs. Use Python's `ast` module or a pinned parser version that matches the build interpreter; do not assume the laptop interpreter matches the scorer image.

## Patch mapping

Parse unified diff hunks. Map changed old-line ranges to baseline elements and changed new-line ranges to new/modified elements. Changes that do not map cleanly to one or more enclosing code elements are flagged uncertain. Deleted symbols use the old baseline element; newly introduced names are attached to the nearest enclosing class/module and cause conservative expansion.

## Dependency model

Directed edge `consumer_element → referenced_element` for resolvable names/imports; separate edge types for imports, inheritance, call approximation, shared/global access, decorators/registration and fixture references. Build reverse adjacency for impact traversal.

## Python uncertainty

Static analysis cannot reliably resolve all runtime dispatch, monkey patching, `getattr`/`setattr`, `eval`/`exec`, dynamic imports, module `__getattr__`, descriptors, decorators that register callbacks, reflection, plugin registries, metaclasses, external extension modules and state mutation. Treat these as explicit flags with conservative widening.

## Role

AST analysis is useful for mapping a hunk to semantic elements and adding dependency edges. It is not a complete call graph and must not be the only basis for skipping tests. Static absence is unknown, not proof of non-dependency.

## Complexity

Build-time AST parse: linear in source size plus symbol/index construction. Graph build: `O(V+E)`. Per patch: `O(P + changed_elements + traversed_edges + output_postings)`. Memory `O(V+E+indexes)`.

## Phase 2 experiments

Compare file-only vs AST element mapping, measure unresolved constructs in sqlglot, test patch mapping for additions/deletions/renames, and inspect false-negative commits using sample answers strictly as evaluator labels—not product lookup data.
