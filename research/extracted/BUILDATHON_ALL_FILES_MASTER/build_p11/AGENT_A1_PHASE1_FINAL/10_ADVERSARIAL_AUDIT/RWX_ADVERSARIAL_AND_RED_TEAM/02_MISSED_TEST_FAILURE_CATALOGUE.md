# 02 — MISSED TEST FAILURE CATALOGUE (ADVERSARIAL ATTACK A)

P10 FILE 02 | RED-TEAM LANE RT-AG4 (Critical Reviewer — highest-consequence attack) | 2026-11-21
Protocol P10 §4. Objective: enumerate EVERY plausible mechanism by which the selection
architecture omits a failing test (+300 s per affected commit). Honesty rule: Phase 1 has no
executable selector, so NO scenario below is a "demonstrated false negative" — every entry is
a mechanism analysis with a mandatory validation experiment. Classes: HIGH-CONFIDENCE RISK
(mechanism + kit-data arithmetic evidence), THEORETICAL FAILURE (plausible, untested),
UNKNOWN (evidence insufficient), DELIBERATELY UNSUPPORTED (residual accepted and documented).
This catalogue is the adversarial superset of P09 ADV-01..ADV-20 (15_/11) and drives FMEA
rows FMEA-001..FMEA-024 (11_) and experiments E-120..E-141 (12_).

---

## 1. The one-line summary of the attack

Every layer below L1 (whole-file coverage-hash union) trades a little miss-risk for seconds;
the architecture is only as safe as its MOST conservative sound layer, so the attack targets
each precision layer's soundness claim, the union's blind spots, and the trigger/gate rules
that can produce an empty or thin plan.

## 2. Failure scenario catalogue (24 scenarios)

Legend: COMP = component that should detect; DPI = detection possible from permitted
information?; FB = required conservative fallback; EXP = validation experiment.

| ID | Trigger | Why the architecture could miss it | COMP | DPI | FB | EXP | Class |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN-01 | File-level dependency miss: test executes changed code only via a re-export chain (`pkg/__init__.py` re-exports `impl.f`) | L1 records direct coverage (should catch if test ran at build); miss only if coverage entry absent AND import edge resolves to the wrong module | A1+A3 | YES | import reverse closure at file granularity is a sound superset; re-export resolution in A3 build | E-125 | HIGH-CONFIDENCE RISK (mechanism; coverage normally dominates) |
| FN-02 | Incomplete import relationships: function-level/conditional imports | AST walk must cover whole module incl. function bodies; a missed conditional import removes the only edge | M3/A3 build | YES | whole-tree AST walk + import edge union with L1; unparseable → file tier | E-120 | THEORETICAL FAILURE |
| FN-03 | Unresolved names (aliasing `import x as y`, shadowed names) | name-graph edges attach to the wrong definition; Visible scoping must demote to module tier on ambiguity | A5 | YES | on ambiguity → widen to module/file tier, never drop | E-122 | THEORETICAL FAILURE |
| FN-04 | Dynamic attribute access (`getattr`, `setattr`, `hasattr` with computed names) | no static edge exists for computed names | A7 triggers | PARTLY | string-literal registry edges; widened owner set; file tier of defining module; documented residual for computed names | E-132 | THEORETICAL FAILURE |
| FN-05 | Reflection (`__import__`, `importlib.import_module(f-string)`) | computed import names invisible to static analysis | A7 | NO (computed) | trigger tier widens to importer ring of the containing module; residual documented | E-132 | THEORETICAL FAILURE |
| FN-06 | Decorator change alters runtime behavior (registry registration, wrapping) | decorator call semantics are runtime; static sees only name | A5+A7 | PARTLY | treat decorator-argument strings as registry edges (P07 §4); widen to decorator-defining module's importers | E-133 | THEORETICAL FAILURE |
| FN-07 | Inheritance modification (new base, `super()` resolution, MRO change) | subclass relation edges must exist in both directions; dynamic bases unresolvable | A5 | PARTLY | class→subclasses inverse edges; widen to all named subclasses + importers | E-133 | THEORETICAL FAILURE |
| FN-08 | Monkey patching (test replaces module attribute) | patching test imports the module → import edge exists; miss only if BOTH coverage and import edges absent | A1/A3 | YES | file-level union already sound here; keep as replay assertion | E-139 | THEORETICAL FAILURE (low) |
| FN-09 | Shared variable / module-global modification | name-graph Use edges must fire on global reads/writes (ADV-05) | A5/M5 | YES | any detected module-global write → widen to ALL importers of the module | E-102/E-126 | THEORETICAL FAILURE |
| FN-10 | Global state via `globals()`/`setattr(module, ...)` | computed names evade static binding | A7 | NO | conservative: module-level mutation trigger widens import ring | E-132 | THEORETICAL FAILURE |
| FN-11 | Import-time effects (module-level registration, side effects — sqlglot dialect/tokenizer registration is exactly this) | changed module fails at import or registers differently | L2b insurance | YES | import-failure insurance: changed module's importer files selected whole — the strongest sound rule in the design | E-139 | HIGH-CONFIDENCE RISK mitigated by insurance |
| FN-12 | Dynamic imports at runtime (`importlib` by string) | edges only via string-literal registry | A7 | PARTLY | string edges; residual = computed keys (documented) | E-132 | THEORETICAL FAILURE |
| FN-13 | Runtime dispatch (sqlglot dialect registry, tokenizer maps, `VAR_LENGTH_TOKENS`-style class attrs) | dispatch target chosen by string keys at runtime | A7+A5 | PARTLY | registry string edges + trigger tier; deliberately unsupported: fully computed dispatch | E-133 | THEORETICAL FAILURE |
| FN-14 | Test fixtures (conftest chains, autouse fixtures, factories) | fixture→test closure must include conftest inheritance across directories | A4/L1f | YES | conftest directory closure at build; fixture-request widening | E-127 | THEORETICAL FAILURE |
| FN-15 | Indirect calls (callbacks, operator overloads, `__getattr__` dispatch) | no call edges statically | A5/A7 | PARTLY | name-graph Use edges over-approximate (safe direction); residual documented | E-134 | THEORETICAL FAILURE |
| FN-16 | Cross-module transitive dependencies | reverse closure must be complete + cycle-safe (ADV-07) | A3/M4 | YES | precomputed full reverse closure at build (not per-commit incremental) | E-128 | THEORETICAL FAILURE |
| FN-17 | Multiple changed files with interaction effects (each fine alone, break together) | no static channel models interactions | M7 R-rules | NO | multi-file core-change rule: widen one import ring beyond union; residual acknowledged (only execution reveals) | E-136 | THEORETICAL FAILURE |
| FN-18 | Renamed file (similarity-index renames, `rename from/to` headers) | rename parsed as delete+add (ADV-03); string-based module references break silently | M2/M3 | YES | delete closure (importers of old) ∪ add handling (importers of parent pkg); string-literal module-path edges | E-101/E-136 | THEORETICAL FAILURE |
| FN-19 | Deleted file | importers of deleted module all raise ImportError at collection → EVERY test importing it (transitively) fails (official failure semantics) | A3 insurance | YES | reverse import closure incl. transitive importers — sound at file level | E-101 | HIGH-CONFIDENCE RISK mitigated by closure |
| FN-20 | External configuration change (pyproject/pytest.ini/tox.ini/setup.cfg/conftest) | collection behavior, markers, xdist config change globally → any test may flip | M7 R-rules | YES | hard rule: any change to collection/config files → SUITE (whole suite) for that commit | E-140 | HIGH-CONFIDENCE RISK (rule already drafted; verified it is in the R-rule set) |
| FN-21 | Unrecognized patch structures (binary diffs, mode-only changes, git rename with similarity, truncated hunks) | M2 may raise or mis-classify (ADV-01) | M2/M10 | YES | unparseable → file/module tier widen with audit reason; never silent drop | E-100/E-146 | THEORETICAL FAILURE |
| FN-22 | Changed file unreachable from any test's static import/coverage (dead code at pin) | no layer selects anything; only dynamic import or registry could break | all | PARTLY | honest residual: if truly unreachable at runtime, no test can fail through normal channels; static unreachability ≠ runtime unreachability → keep trigger tier + gate discipline (never silent empty) | E-141 | UNKNOWN |
| FN-23 | Tests whose dependencies are created dynamically (tmp_path-written modules imported later) | dependencies exist only at runtime | A7 | NO | deliberately unsupported residual; frequency measured on corpus before any tuning | E-134 | DELIBERATELY UNSUPPORTED (measured) |
| FN-24 | Added test files in a final patch (not in tests.json at pin) | new tests have no numbers; cannot be selected; official handling not specified | M1/R-rules | YES (file-level) | never emit unlisted tests; widen to affected module's listed tests + importers | E-155 | UNKNOWN (official behavior) |

## 3. Class summary (honesty ledger)

| Class | Count | Notes |
| --- | --- | --- |
| Demonstrated false negative | 0 | NOTHING has been executed in Phase 1; a demonstrated FN requires the built selector + corpus replay (E-49 mutant gate). This count is a feature of the honesty discipline, not a safety claim. |
| HIGH-CONFIDENCE RISK | 4 (FN-01, FN-11, FN-19, FN-20) | mechanism + kit/official-semantics evidence; each already carries a sound structural counter-rule |
| THEORETICAL FAILURE | 17 | mandatory experiments attached |
| UNKNOWN | 2 (FN-22, FN-24) | documented residuals; conservative posture kept |
| DELIBERATELY UNSUPPORTED | 1 (FN-23) | accepted residual, frequency-measured, never silently dropped |

## 4. The three structural conclusions of this lane

1. **The union's safety rests on exactly two VERIFIED-semantics rules**: the import-failure
   insurance (L2b — a module that fails to import fails all its tests, so changed-module
   importers must be selected whole) and the reverse import closure for deletions. These two
   rules, not the name graph, are the load-bearing safety wall; the name graph's contribution
   is precision, not safety. Any simplification that keeps L2b + closure + config-SUITE keeps
   the wall.
2. **No precision layer may ever subtract**: L1b/L2/LANCE may only intersect inside
   already-selected files (L1b's current scope) or be gated OFF (LANCE). The attack found no
   scenario where intra-file refinement inside a selected file can cause a miss — the
   refinement CANNOT remove a file from the plan; it can only drop tests INSIDE selected
   files, which is exactly where FN-risk concentrates → refinement soundness requires
   checksum+name evidence INSIDE that file only (E-14/E-17 corpus gates).
3. **The gate is the only component that can output an empty plan**, so it inherits the whole
   300 s asymmetry: COR-03 (re-derive θ0 from the actual defensive-plan cost) and ADV-14's
   "no unconditional empty plans" become the single most safety-critical calibration in the
   system.

## 5. Verification matrix (every scenario → one experiment)

Covered by: E-100..E-109 (ADV injection, inherited), E-120..E-141 (new adversarial battery,
12_/§2), plus the E-49 mutant-corpus safety gate and E-14 labeled-corpus replay from P07/P09.
No scenario is closed by analysis alone: each carries an experiment with a miss=0 acceptance
threshold and a mandatory fallback assertion.

STATUS: RT-AG4 independent review COMPLETE. 24 mechanisms filed; 0 claimed as reproduced.
