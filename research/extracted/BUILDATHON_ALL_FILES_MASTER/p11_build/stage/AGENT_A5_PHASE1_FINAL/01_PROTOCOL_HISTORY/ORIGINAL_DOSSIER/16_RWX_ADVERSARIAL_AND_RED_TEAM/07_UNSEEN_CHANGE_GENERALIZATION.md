# 07 — UNSEEN CHANGE GENERALIZATION (ADVERSARIAL ATTACK F)

P10 FILE 07 | RED-TEAM LANE RT-AG2 (Technical Planner) | 2026-11-21
Protocol P10 §9. Objective: stress-test whether the architecture generalizes beyond the 30
sample commits. The final evaluation contains unseen change kinds; the sample mix (16 code /
8 fixture / 3 multi / 3 comment; 12 zero-fail) is NOT a law. Structural change scenarios are
catalogued with required information, expected behavior, blind spots, fallback necessity, and
lawful test methods. No hidden patch→failing-test derivation is constructed or stored —
generalization is tested as STRUCTURAL REASONING only (R-037/E-91 discipline).

---

## 1. Structural change scenario catalogue (16 scenarios)

| ID | Scenario | Required information | Expected architecture behavior | Likely blind spot | Conservative fallback needed? | Lawful test method |
| --- | --- | --- | --- | --- | --- | --- |
| GS-01 | Function implementation change | coverage of function; name edges | L1 file → L1b narrows inside selected files | uncovered-but-imported function (CF-03) | no (import ring + insurance) | mutation corpus (E-86) |
| GS-02 | Function signature change | callers (intra-module) + importers | same as GS-01; callers in other modules caught at FILE level | signature-only changes invisible to checksum refinement inside file → file-level union covers | no | rename/signature mutation battery (E-151) |
| GS-03 | Class method change | method ownership + subclass edges | name edges fire; importers widen | dynamic dispatch by registry string | trigger tier | mutation + registry fixtures (E-133) |
| GS-04 | Inheritance modification (new base / MRO shift) | class→subclasses inverse edges | widen to named subclasses + importers | dynamically-computed bases | yes (widen on any class-header change) | inheritance mutation (E-151) |
| GS-05 | Import modification (new/removed import) | import graph delta from patch text | L2b insurance + import-ring widening | import inside function resolved from patch only | no | import-battery (E-102) |
| GS-06 | Shared variable modification | module-global Use edges | widen to ALL importers (ADV-05) | globals()[name] writes | yes (mutation of module-level names → widen) | global-state battery (E-126) |
| GS-07 | Global-state modification | same | same | same | same | same |
| GS-08 | Multiple-file change | per-file evidence | union of per-file closures | interaction effects (FN-17) | yes (multi-file core rule: +1 import ring) | multi-file corpus (E-136) |
| GS-09 | Module addition | new-file rule | parent-package chain + importers of changed siblings | string-based registration of new module | yes | synthetic add-file corpus (E-152) |
| GS-10 | Module deletion | reverse import closure | ALL transitive importers selected (ImportError semantics) | dynamic imports of deleted module | insurance covers importers; computed imports = residual | delete-corpus (E-101) |
| GS-11 | Rename (file or symbol) | rename parsing + string references | delete+add closure (ADV-03) | module-path strings in data/config | yes (string registry) | rename corpus (E-136) |
| GS-12 | Refactor (move symbols between modules) | old+new module closures | union of delete closure and import ring of target | re-export chains (GF-07) | no (file-level sound) | refactor corpus (E-152) |
| GS-13 | Cross-module dependency change | transitive reverse closure | full closure (precomputed) | closure holes = GF-02 | no | diamond fixtures (E-128) |
| GS-14 | Decorator changes | decorator registry edges | widen to decorator-defining module importers | decorator-computed behavior | yes | decorator battery (E-133) |
| GS-15 | Dynamically resolved references | string-literal registry | widen to registered owners | computed keys (FN-04/05) | yes — permanently residual | reflection battery (E-132) |
| GS-16 | Changes outside known coverage paths | no coverage edge | name/import/trigger layers; gate discipline; defensive floor if thin | truly-unreachable code (FN-22) | yes — never silent empty | out-of-path corpus (E-141) |

## 2. The three generalization laws this lane proposes (falsifiable)

- LG-1 (Superset law): for any patch P, plan(P) ⊇ {tests whose files import, cover, or
  fixture-reach any file P touches} — testable as a property over the structural corpus with
  official ground truth ONLY on the 30 samples (E-35 replay) and as self-consistency
  elsewhere.
- LG-2 (Insurance law): if any file touched by P fails to import when applied, every test
  whose file imports (transitively) the failing file is in plan(P) — sound by official
  failure semantics (S002).
- LG-3 (No-kind-assumption law): no code path may branch on the sample answers' `kind`
  vocabulary or any patch-derived category that encodes outcomes; categories must be
  structural and live-computed (D-039). Violation = prohibited mapping, not just a
  generalization bug.

## 3. Overfitting exposure of every tuned constant

| Constant | Overfit channel | Lawful justification required |
| --- | --- | --- |
| θ0 (empty-plan gate) | answer-derived tuning (G-1) | derive from plan economics (COR-03), not answer statistics; pin provenance |
| Trigger-tier boundaries | tuned to the 30-sample mix | must each carry a structural reason (e.g., "collection config files affect global behavior") |
| L2 Visible-scoping strictness | tuned for skipping % | E-12 measures on corpus; demotion rule pre-committed |
| LANCE threshold | pure corpus artifact | OFF unless E-14/E-17 perfect |
| Scheduler local-search budget | none (deterministic arithmetic) | safe |

## 4. Verdict on generalization posture

The architecture's generalization claim is deliberately narrow and honest: it claims
STRUCTURAL SUPERSET behavior (LG-1/LG-2), not outcome prediction. The blind spots that
survive this attack (computed names, interaction effects, added-test files, truly-unreachable
code) are permanent residuals that only a conservative trigger/gate posture and measured
corpus evidence can bound. The unseen-kind risk is therefore handled by DESIGN SHAPE
(union + insurance + config-SUITE + no-kind-assumptions), not by corpus luck — which is the
only lawful posture available under R16.

STATUS: RT-AG2 independent review COMPLETE.
