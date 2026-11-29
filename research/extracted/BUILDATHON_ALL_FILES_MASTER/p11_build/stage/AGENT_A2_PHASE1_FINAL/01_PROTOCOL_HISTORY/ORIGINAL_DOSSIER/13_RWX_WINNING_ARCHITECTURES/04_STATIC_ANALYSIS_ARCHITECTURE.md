# 04 — ARCHITECTURE B: SCRYER (AST STATIC ANALYSIS / SYMBOL-LEVEL IMPACT)

P07 FILE 04 | AGENT A1 | 2026-11-21 | Family B (first list §4-B; refined §5). Pipeline required by
refined §5: PATCH → CHANGED FILES → CHANGED SYMBOLS → DEPENDENCY ANALYSIS → AFFECTED TEST CANDIDATES
→ FINAL TEST SELECTION. SCRYER is designed as a *refinement stage* inside INTEGRAL, and evaluated
standalone here per protocol §4-B.

---

## 1. Core concept

Map code changes to affected tests through Python AST symbol-level reasoning: identify which
functions/classes/module-variables a patch touches, then select tests whose recorded baseline
behavior touches those symbols. File 01 §6.2 shows why symbol granularity matters: intra-file
precision inside the heavy-4 test files is worth ~216 s per 40-commit batch.

## 2. Build-time artifact: symbol tables (from the pin only — permitted baseline-derived static analysis)

Per module: top-level and class-level defs (functions, methods, classes), module-level assignments
(shared variables), decorator expressions, base-class lists, `__all__`, and a referenced-names set
per def (AST Name/Attribute identifiers). Cross-module edges: inheritance links, decorator targets,
import bindings (which module binds which symbol). Indexed joins: symbol→tests (tests whose coverage
touch ranges intersect the symbol's line range — the H-05 function-range table) and symbol→tests via
referenced-name matching in test files. Estimated size: sqlglot is ~50 kLOC source; tables ≈ 2–5 MB
compact JSON/binary.

## 3. Runtime stage (per commit)

1. Parse patch hunks → changed (file, line-range) list; deleted/renamed files noted.
2. Re-parse ONLY changed files (sqlglot modules are ≤ a few thousand lines; ast.parse ≈ ms each).
3. Changed symbols = defs whose line ranges intersect hunks + module-level statements in hunks +
   any symbol whose def is ADDED/REMOVED (compare against build-time table).
4. Dependency analysis: forward from changed symbols through the build-time reference edges to
   consuming symbols; backward from consumers to tests (reverse index).
5. FINAL SELECTION = symbol-hit tests ∪ (file-level fallbacks: any changed symbol with no test
   evidence → its module's covering tests + importers; structural changes → importers whole-file,
   see 07 §4) → PIVOT.

## 4. Which Python constructs create uncertainty (required study; each with the SCRYER response)

| Construct | Why it defeats static symbol mapping | Response |
| --- | --- | --- |
| getattr/hasattr/setattr | binding by string, invisible to Name nodes | string-literal edges (05 §4); trigger registry |
| Dynamic dispatch / duck typing | call sites don't pin a target | over-approximate via name graph; conservative expansion |
| Monkeypatching (tests do this) | test replaces symbol at runtime; source change may not flow | name-level edges catch the patched NAME, not the call path |
| Decorators | decorator expression may transform behavior on def | treat decorator expressions as part of the def's footprint |
| Metaclasses / __init_subclass__ | class *definition* executes code | class changes → module-level closure |
| Import-time side effects | module body executes on import; any change may alter it | module-level statement in hunk → whole-module + importers rule |
| *args/**kwargs / call re-wiring | signature invisibility | name edges + conservative tier |
| String-keyed registries (sqlglot: dialect registry, TYPE_MAPPING, exp-class lookup) | dispatch keyed by string names | **P07 addition: string-literal edges** (05 §4) |
| eval/exec / __import__ / importlib | arbitrary dynamic binding | trigger registry → directory-level or full-suite expansion (L3) |

Honest framing (protocol: "Do not assume a complete call graph can be recovered statically"): SCRYER
never claims a call graph; it maintains an over-approximate reference web and leans on other layers
for completeness. Where symbol-level is trustworthy: body-only edits to named functions/methods with
direct coverage evidence. Where it is not: any of the table rows above; there SCRYER defers to
file-level or trigger-tier responses.

## 5. Algorithms (algorithm-portfolio IDs from file 19)

C AST extraction · D symbol extraction · E name resolution (module-scoped) · F import analysis ·
J test relevance · M conservative fallback · N dedup · R deterministic validation. Complexity:
build O(src bytes) one-pass per file; runtime O(hunks + touched symbols + hit tests); memory:
tables + per-commit sets, ≪ 200 MB.

## 6. Failure modes

Silent incompleteness (dynamic binding path not in the web → candidate never generated → miss);
line-range drift after mid-file edits (hunk-resolve against build-time tables — mitigated by
re-parsing changed files rather than trusting stale line maps); coverage-table join errors (function
ranges vs line coverage granularity); new functions in previously-unexecuted ranges (invisible to
coverage → L2b backstop required).

## 7. Compliance

Symbol tables are static analysis of the pinned commit — inside the "maps built from the pinned
commit" allowance read broadly (ruling + residual ambiguity logged in 12 §3 and D-039). No runtime
network, no subprocesses, tables ≤ 20 MB, no patch/answer-derived content. Verdict: COMPLIANT
(documented derivation chain required for audit).

## 8. Self-challenge and rejection conditions

Strongest counterargument: SCRYER alone is *unsafe by construction* on a dynamic language — the first
getattr-heavy patch it meets can produce a miss worth 300 s; as a standalone selector its expected
value is negative against SENTINEL. Its honest value is precision refinement INSIDE a union stack.
Rejection conditions: (a) E-17 shows any unseen-kind miss attributable to symbol pruning → SCRYER
drops from refinement to advisory; (b) reverse-index maintenance cost (mid-file drift) exceeds
measured benefit on replay → keep L1 file-level only. Phase 2 validation: E-11/E-12 components,
E-17 stress corpus.
