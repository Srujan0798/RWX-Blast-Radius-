# Architecture D — Hybrid Coverage + Static Graph

## Goal

Fuse independent baseline evidence without making one incomplete source an exclusion oracle.

## Build-time maps

1. Per-test file/line coverage where explicitly permitted.
2. Static source-file import graph and reverse import index.
3. Python AST code-element/name dependency graph.
4. Test-to-file and fixture relationship indexes.
5. Stable mapping between test IDs and test-file IDs.

## Runtime selection formula

`S_D(c) = S_cov(c) ∪ S_import(c) ∪ S_fixture(c) ∪ S_name(c) ∪ S_file(c) ∪ S_fallback(c)`.

Every set contributes positive evidence. No intersection is used to reduce selection. Absence from coverage means “not observed in this baseline run,” not “cannot depend on this element.”

## Mapping details

- Modified/deleted old lines use baseline element/coverage mapping.
- Added lines have no old coverage; map to enclosing function/class/module where unambiguous, otherwise widen.
- File rename or parse mismatch maps old and new path when safely resolvable; otherwise widen.
- A change to an imported module may bring in reverse import dependents, with package-level widening when module initialization/global code may matter.
- Fixture relationships are included for source and test configuration changes.

## Risks

Coverage can be broad due eager module initialization; static edges can be incomplete; imports can overselect; union can erode savings. The only acceptable reason to remove an edge/test from this union is a separately justified and validated rule with documented assumptions—not merely lack of evidence.

## Value test

Run each channel alone and in combinations. D is useful only if it gives a better official score or a defensible safety increase at acceptable CPU/build/runtime costs. Keep maps modular so one channel can be disabled without destabilizing others.
