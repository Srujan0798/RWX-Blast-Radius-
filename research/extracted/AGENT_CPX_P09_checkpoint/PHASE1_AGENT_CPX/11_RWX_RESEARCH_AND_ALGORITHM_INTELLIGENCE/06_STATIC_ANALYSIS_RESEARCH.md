# 06 — Static Analysis Research (Tiers 2–3) (P05 v1.0)

## 1. Static RTS evidence (Java, VERIFIED full texts)
- **B06** (Legunsen et al., FSE 2016; 985 revisions, 22 projects):
  - Class-level static RTS (ClassSRTS) is comparable to Ekstazi but "occasionally unsafe".
  - Method-level static RTS (MethSRTS, call-graph based) "does not provide performance benefits and is more frequently unsafe".
- **B08** (Shi et al., OOPSLA 2019; 1,173 versions, 24 projects):
  - Reflection was the only observed cause of unsafety.
  - The purely static reflection-aware variants were safe in their experiments, but cost at best 85.8% of RetestAll time vs 69.1% for the reflection-unaware variant (PAPER-REPORTED).
- **B07** STARTS is the tool. **B09/B10** are hybrid file+method approaches (metadata only, no claims used).

Transferable principle (INFERENCE): **static analysis is cheap and complete for explicit references, and unsafe exactly where the language resolves names from strings at run time.** In Python that is a much bigger fraction of the code than in Java.

## 2. Python call graphs (B16 PyCG, VERIFIED full text)
- **Mechanism:** an assignment graph over names, with inter-procedural, flow-insensitive propagation and module resolution.
- **PAPER-REPORTED:** ~99.2% precision, ~69.9% recall on its benchmark; 0.38 s per 1k LoC.
  - Recall around 70% means about 30% of the real call edges are missing. For RTS a missing edge is a potential miss.
- **Status:** the repository was archived in Nov 2023; the README says maintenance restarted in 2026 for Python 3.12+.
- **License:** Apache-2.0 (GitHub API, 2026-11-21 11:09Z).
- **RWX use:** none in the product (D-19, stdlib only; recall too low for a safety oracle). It is possibly useful as a dev-time cross-check.

## 3. sqlglot-specific dynamic constructs (E-P5-1, MEASURED, AST census of sqlglot/)
| Construct | Count | RTS consequence |
| --- | --- | --- |
| `getattr`/`hasattr`/`setattr`/`vars`/`globals` calls | 22 / 8 / 1 / 1 / 2 | string-based member access; static edges missing |
| `importlib.import_module` / `__import__` | 5 / 1 | dynamic module loading |
| module-level `__getattr__` (PEP 562 lazy loading) | 2 files (`dialects/__init__.py`, `optimizer/__init__.py`) | modules are loaded on first attribute access |
| metaclass keyword | 1 (`_Dialect`) | dialect registration at class creation (registry) |
| decorated definitions | 340 (top: `property` 179, `t.overload` 33, `unsupported_args` 33, `classmethod` 29, `trait` 18) | decorators run at import time |
| `eval` / `compile` | 1 / 1 (`executor/context.py` evaluates generated Python) | generated code; NameRTS does not model eval/exec (B12 §5) |
| class-body assignments of dict/set/list/call/binop values | 2,343 (upper bound for "shared tables") | `TRANSFORMS`, `FUNCTIONS`, `KEYWORDS`, … read by name across subclasses |
| top-level call statements | 9 | import-time side effects |

## 4. Static name fan-out (E-P5-3, MEASURED)
- 59 names are defined by ≥ 10 source elements:
  - `arg_types` (779), `_sql_names` (90), `is_var_len_args` (53), `__init__` (41);
  - `Generator` (36), `Parser`/`Tokenizer` (34 each);
  - `TRANSFORMS` (31), `KEYWORDS` (29), `FUNCTIONS` (26).
- `_parse_*` methods: 693.
- Pure name-keyed propagation therefore collapses into the dialect-subclass lattice, unless resolution uses the class hierarchy (B12 NEM "sure-attr") and the concrete dialect a test uses.

## 5. Static techniques worth adapting (INFERENCE → file 15)
1. **Import graph with the dialect registry as an explicit edge set.**
   - Map dialect name strings ("duckdb", "bigquery", …) → module, from `MODULE_BY_ATTRIBUTE` and `Dialect` subclasses.
   - Add those edges for any test whose source mentions `read=`/`write=`/`dialect=` string literals or uses `Validator` subclasses with a `dialect` attribute.
   - This is code-location-keyed (A2/A4).
2. **Class-hierarchy-resolved attribute names** (B12 NEM): `self._parse_x` in `Parser` resolves only within the class family of the dialect actually exercised.
3. **Table-entry dependencies:** for class-level dict tables, record which keys a test's executed code reads. That is dynamic and recorded at build time, keyed by code location, not by edit kind.
4. **Bytecode/AST checksums that ignore formatting** (B05, B12), to classify a change as no-op before any lookup.
   - This is computed from the patch and the code, not a table from edit kind to tests, so it is compliant (A5).
   - It must still be proven safe for docstrings: docstrings are in `co_consts`, so an edit changes the checksum, and tests can read `__doc__`.

## 6. What does NOT transfer
- Java class files and JVM class loading are a different safety model. Results for Java's `final`-field inlining do not apply.
- PyCG's recall measured on its benchmark is not sqlglot's recall. That would need an experiment, but it is not worth one because PyCG is not a product candidate.
