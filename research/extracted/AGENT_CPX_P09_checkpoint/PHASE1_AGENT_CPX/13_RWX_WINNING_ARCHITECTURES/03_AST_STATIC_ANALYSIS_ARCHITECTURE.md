# 03 — Architecture B: AST Static Symbol Reach (P07 v1.0)

Origin: the council static designer's hypothesis (AH), checked and modified by me. The verification of its code citations is in §6.

## 1. Idea (AH)
1. Apply the patch in memory to the pinned source.
2. For each changed `.py`, parse old and new with `ast`. Compute the changed top-level and class-level symbols (function, method, class attribute, module constant).
   - If `ast.dump(old) == ast.dump(new)` for every changed Python file and nothing else changed, emit `[]`.
3. Expand the symbols statically:
   - subclass overrides through the dialect class hierarchy;
   - expression-key dispatch (`<key>_sql` methods ↔ `exp.<Class>`);
   - parser token tables;
   - the registry (`MODULE_BY_ATTRIBUTE`);
   - the import graph.
4. Map reached symbols to tests by the symbols referenced in test bodies (names, dialect strings in `validate_identity`/`validate_all` calls).
5. Pack with F.

## 2. Components and interfaces
| Component | Input | Output |
| --- | --- | --- |
| Patch applier (in memory) | diff + base file text | new file text, or APPLY_FAIL → fallback |
| AST differ | old/new text | set of changed symbols; NO_OP flag |
| Static reach engine | changed symbols + prebuilt symbol graph | reached symbols |
| Test index (precomputed) | — | symbol/dialect string → tests |
| Selector | reached symbols | test numbers or RUN_ALL |

## 3. Data structures and complexity
- Symbol graph: adjacency lists over ≈9k elements (P05 E-P5-3 counted 9,184 elements and 73,022 use edges for the related name graph, VF).
- Per-commit cost: parse 2 × changed files, O(file size), plus BFS O(V + E) worst case.
- Memory: a few MB.

## 4. Training / calibration / precomputed / runtime
- Training or calibration: none. The dispatch rules are hand-written from source reading. **Compliance warning:** writing rules after seeing which sample commits fail risks becoming an edit-kind table (P3). Rules must be justified from source semantics only.
- Precomputed: symbol graph, test→symbol index, dialect hierarchy.
- Runtime: patch + base text.

## 5. Correctness assumptions
1. Every dynamic dispatch in sqlglot is covered by a modelled rule.
2. AST identity ⇒ no behaviour change. This is false in general: docstrings are AST nodes (`ast.dump` *does* include them), and line numbers are not in `ast.dump` by default, yet `inspect` or traceback-sensitive tests could depend on them. It holds for comment/blank changes (comments are not in the AST).
3. The tests' own symbol references are statically visible.

## 6. Verification of the council's code citations (VF, read 2026-11-21 in `/tmp/br/sq` @ eb11aec)
- `generator.py:4421`: `ops.add(getattr(self, f"{node.key}_sql")(node, stack))`. This is string-computed dispatch.
- `dialects/__init__.py:120–126`: a module-level `__getattr__` that imports `sqlglot.dialects.{module_name}` from `MODULE_BY_ATTRIBUTE`.
- Consequence (TI): plain name resolution cannot see either edge. B needs explicit rules for both.

## 6b. Python constructs that create static uncertainty in sqlglot (VF where a location is given; TI otherwise)
| Construct | Example in pinned sqlglot | Why static analysis is uncertain |
| --- | --- | --- |
| string-computed attribute dispatch | `getattr(self, f"{node.key}_sql")` (generator.py:4421) | the callee name is built at run time |
| module `__getattr__` lazy import | `dialects/__init__.py:120–126` via `MODULE_BY_ATTRIBUTE` | the import edge exists only on attribute access |
| metaclass registration | dialect classes registered by their metaclass (P05 E-P5-1 census) | class creation has side effects in a global registry |
| class-body tables of callables | `TRANSFORMS`, `FUNCTIONS` dicts of lambdas/methods (file 05 R2) | entries are data at definition time and calls at run time |
| inheritance + overrides | dialect parser/generator subclasses | which method runs depends on the receiver's class (MRO) |
| `importlib.import_module` with computed names | `dialects/__init__.py:124`; `tests/test_typing.py` iterates `pkgutil.iter_modules` | the target is a runtime string |
| `eval`/generated code | `executor/` (P05 E-P5-1) | the code does not exist in the source |
| decorators | registry/functional decorators | change the bound object |
| tests reading source as data | `tests/test_typing.py:56–60` reads `sqlglot/typing/*.py` | a "non-semantic" edit can be observed |
| subprocess / process pools | `test_dialect.py:237`, `test_executor.py:176`, `test_optimizer.py:111` | execution happens outside the analysed process |

## 7. Failure modes
- An unmodelled dispatch leads to a miss (300 s).
- Core symbols reach almost everything. On sqlglot, unpruned name propagation reached a median 53.9% (static visibility) to 67.4% (all visible) of elements per test file (E-P5-3, VF). Precision collapses for parser/generator/expression edits.
- Equivalence reasoning beyond AST identity (for example `is` ↔ `==` on interned values) is a semantic prover. That is the council's riskiest component and is **rejected** for Phase 2 shipping: unsafe, and it generalizes poorly.

## 8. Relevance to the score
- Positive: the AST-identity no-op is cheap and *sound for comments/blank lines*. On the samples, 3/30 commits are AST-identical Python only, all with empty failing sets (E-P7-2, EV on samples). Each such `[]` saves ≥ 2 s against emitting one worker.
- Negative: on the 16 code-edit samples, static reach cannot tell harmless from breaking edits (9/16 harmless, E-P7-2). Every harmless edit therefore still costs 2 s + load.

## 9. Generalization risk
High. Rules are fitted to patterns seen; unseen idioms (new decorators, `functools.singledispatch`, metaclass hooks) break silently.

## 10. Fallback behaviour
On APPLY_FAIL, syntax error, unresolved dynamic construct in the changed region, or a non-Python file outside the known fixture map: fall back to A, then RUN_ALL.

## 11. What survives into the preferred design
Only the **AST-identity no-op detector** (as tier T1, file 06), extended with a bytecode comparison inside the target image to cover docstring/constant subtleties (X-06). Everything else in B is dominated by D.
