# P10 — Coverage and Dependency Reliability Attack

## What coverage establishes

A baseline coverage record establishes that a particular test execution, under a particular environment and context, executed a recorded line/arc/element. It is positive evidence about that run only.

## What it does not establish

- No hit does not mean no semantic dependence.
- Line coverage does not record all values or dynamic dispatch.
- Import/collection can fail before a test body executes.
- Fixtures, autouse fixtures, plugins, teardown and session state may create relations outside test bodies.
- Different branches may be taken only after a change or under another environment.

## Evidence categories

| Kind | Meaning | Valid claim | Invalid claim |
|---|---|---|---|
| Execution evidence | Code executed during baseline test | Positive candidate signal | Complete dependency map |
| Static dependency | Source structure suggests a link | Candidate expansion | Complete runtime call graph |
| Semantic dependence | Test behavior depends on code | Desired relation | Guaranteed from line hit alone |
| Failure causation | Test fails on a patch | Sample answer label | Semantic meaning of every non-failing selected test |

Coverage/import/fixture maps overlap. Begin with set union and retain provenance. Avoid weighted voting until calibrated. A missing relation in a map is not negative evidence.

## Planned tests

- Import changed module but never execute changed line.
- Changed branch not covered on baseline but reached after patch.
- Fixture accesses changed code indirectly.
- Autouse/session fixture mutates shared state.
- Test/module many-to-many coverage.
- Changed function has no baseline coverage record.
- Missing/corrupt coverage map.

All are PLANNED, not executed.
