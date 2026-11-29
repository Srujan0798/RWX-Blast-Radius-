# 03 — PYTHON STATIC ANALYSIS FAILURES (ADVERSARIAL ATTACK B)

P10 FILE 03 | RED-TEAM LANE RT-AG3 (Research Authority) | 2026-11-21
Protocol P10 §5. Objective: challenge every static-analysis assumption in L1b/L2/M3/A5;
classify each technique safe / approximate / fundamentally-limited under static analysis
ALONE; and challenge NameRTS transfer to the pinned sqlglot codebase. Evidence: P05 full
texts (11_/04_, 06_), CPython semantics, pinned-repo structure census, S048 re-verification.
No paper-reported safety number is accepted as an RWX guarantee.

---

## 1. Parsing problems (M3/A6 build + runtime path)

| Problem | Where it bites | Safe / Approximate / Limited | Required treatment |
| --- | --- | --- | --- |
| Syntax changes in a patch (new syntax vs builder's parser version) | runtime parse of reconstructed changed file | LIMITED | never parse unverified: if the reconstructed file fails to parse under the build-pinned parser, treat as STRUCTURAL-UNKNOWN → file/module tier widen; never guess |
| Incomplete fragments (patch hunks are diffs, not files) | M2/M3 | SAFE (we parse the pin; the changed file is reconstructed by applying the patch) | apply-failure → conservative tier (ADV-01) |
| Multiline constructs (implicit joins, nested brackets) | AST handles natively | SAFE | none |
| Decorator changes | decorator expressions evaluated at import | APPROXIMATE | decorator-argument string literals become registry edges; decorator name edges |
| Type annotations (string forward refs, `if TYPE_CHECKING`) | annotation-only names are NOT runtime deps | APPROXIMATE | annotations must not create runtime-Use edges (or L2 over-selects — safe but wasteful); TYPE_CHECKING imports excluded from runtime import graph |
| Nested definitions (closures) | name binding scope | APPROXIMATE | Visible scoping (P08 A5); ambiguity → widen |
| Async functions/await | AST handles; runtime scheduling invisible | SAFE (syntax) | none beyond generic dispatch limits |
| Imports inside functions | missed by import-statement-only scans | LIMITED if scan is top-level only | whole-module AST walk (already specified) + regression fixture E-120 |
| Relative imports | require package-context resolution | SAFE with care | resolve against package at build; unresolved → module tier |

## 2. Binding problems (A5 name graph)

| Problem | Failure mechanism | Class | Treatment |
| --- | --- | --- | --- |
| Shadowed variables (same name, different scopes) | false Use edges to wrong definition → BOTH over- and under-selection possible | APPROXIMATE | Visible scoping + ambiguity → module tier; never drop on unresolved |
| Different scopes (function-local vs module-global) | same as above | APPROXIMATE | same |
| Aliases (`import numpy as np`, `from x import y as z`) | edges lost without alias map | APPROXIMATE | alias resolution table at build; unresolved → module tier |
| Re-exports (`pkg/__init__: from .impl import f`) | edge must traverse the re-export chain | APPROXIMATE | re-export chain resolution at build (FN-01); failure → file closure |
| Wildcard imports (`from x import *`) | all public names edge-blasted | SAFE direction (over-selection) | resolve to module-level edge, not per-name |
| Conditional definitions (platform/version branches) | pin-state only shows one branch | APPROXIMATE | union of branches where statically enumerable; else widen |
| Dynamic assignment (`f = getattr(...)`) | unresolvable | LIMITED | trigger registry; conservative widening |
| Class attributes / inherited members | MRO resolution needed | APPROXIMATE | class→bases/subclasses edges; inherited-name edges to ALL bases (over-approx) |

## 3. Runtime problems (fundamental limits — no static method sees these)

| Problem | Static visibility | Consequence | Treatment |
| --- | --- | --- | --- |
| Dynamic imports by computed name | NONE | possible FN | trigger tier + documented residual (FN-05) |
| `getattr`/`setattr` computed names | NONE | possible FN | string-literal registry + residual |
| Monkey patching | import edge only | usually covered | replay assertion E-139 |
| Reflection/inspect-driven dispatch | NONE | possible FN | trigger tier + residual |
| Dynamic dispatch (registries, string keys — sqlglot dialects) | PARTLY (string literals) | possible FN for computed keys | registry edges; residual documented |
| Callbacks/handlers passed as values | PARTLY (name edges) | over-selection mostly | accept over-selection |
| Descriptor behavior (`__get__`, properties) | LIMITED | subtle | name edges on property names; residual |
| Shared mutable state (module-level dicts/lists mutated cross-module) | PARTLY | FN-09 channel | module-global mutation trigger widens import ring |

Classification summary: SAFE = coverage-hash union (L1), file-level import closure (A3),
fixture map (A4), config→SUITE rule. APPROXIMATE = name graph (A5) with Visible scoping,
function refinement (A6+checksums), re-export/alias resolution. FUNDAMENTALLY LIMITED =
computed-name reflection, dynamic dispatch by computed keys, runtime-created dependencies.
The design's soundness does not depend on the LIMITED class: every LIMITED channel is
backstopped by a SAFE layer (union semantics) or an explicitly documented residual.

## 4. NameRTS transfer challenge (protocol-mandated skepticism)

| Claim in the paper (S035/S048) | Transfer status to RWX/sqlglot | Reason |
| --- | --- | --- |
| 69.90% test-file skipping; 45.59% e2e time reduction | NOT TRANSFERABLE as an expectation | measured on their benchmark projects with a runtime instrumentor + modified pytest-xdist; neither mechanism is available in our runtime contract; our L2 uses only the static core |
| 99.6% safe commits | NOT a guarantee for us | different codebase, different change distribution, no runtime probes to replicate their evidence capture; our safety is by CONSTRUCTION (union with sound layers), not by replicating their measurement |
| Bipartite code-element/name graph with Def/Use + two pruning strategies | mechanism RESEARCH-SUPPORTED; parameter-free static core adopted | mechanism is simple and conservative (reachability over names) |
| Pruning (context-based) | REJECTED in runtime form (P08 §6: needs runtime evidence) | contract + CPU |
| Suitability for sqlglot specifically | UNRESOLVED until E-12 | sqlglot is an adversarial target for name matching: (a) heavy class-hierarchy dispatch with kwargs-based APIs; (b) string-keyed registries (dialects, tokenizers) — names appear as DATA; (c) module-level registration dicts (import-time effects); (d) short generic names (`parse`, `build`, `exp`) collide across modules → Visible scoping must be strict or L2 degrades to module granularity |
| Per-commit affected-file ground truth dataset (first for Python RTS) | dev-time comparison only | dataset is Apache-2.0-shipped; usable for understanding, NOT redistributable, NOT a patch→tests oracle for our product (R16 ban) |

Lane verdict: the static core is sound ONLY as an over-approximation engine inside a union
whose sound layers are structural. The name graph is a precision instrument with an
UNRESOLVED yield question on sqlglot (E-12 decides; <15% duration-weighted skipping at zero
misses → demote to module granularity per 13_/16 §H-1). The paper's numbers must never be
quoted as projections for our score (anti-fabrication charter, D-050).

STATUS: RT-AG3 independent review COMPLETE.
