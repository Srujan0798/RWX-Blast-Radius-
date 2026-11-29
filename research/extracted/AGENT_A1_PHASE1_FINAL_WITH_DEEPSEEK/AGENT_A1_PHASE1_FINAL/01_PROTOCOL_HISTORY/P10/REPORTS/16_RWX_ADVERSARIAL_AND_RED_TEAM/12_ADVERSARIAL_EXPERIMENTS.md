# Adversarial experiment catalogue

All items below are **PLANNED**. They are designed to attempt to falsify the candidate, not to claim attacks have been run. Use only public baseline material, local sample assets when lawfully available, and synthetic test fixtures. Do not use hidden final patch-to-answer data.

| ID | Attack objective / input | Expected vulnerability | Detection / success condition | Compliance | Required correction |
|---|---|---|---|---|---|
| EXP-001 | Compare candidates against sample failing IDs | unsafe narrowing | any omitted known failing ID | permitted if official samples | widen or reject selector |
| EXP-002 | Unknown changed path | partial mapping | fallback not triggered | synthetic | all-tests fallback |
| EXP-003 | Broken/unparseable diff | dropped hunk | output remains narrow | synthetic | strict parse + fallback |
| EXP-004 | getattr, reflection, monkey patch, decorators | hidden dependency | affected synthetic test excluded | synthetic | conservative expansion |
| EXP-005 | inheritance, override, re-export chains | graph edge omissions | reachability mismatch vs authored oracle | synthetic | add bounded relation or fallback |
| EXP-006 | import alias / wildcard / conditional import | incomplete importer set | reference consumer missing | synthetic | resolve aliases or widen |
| EXP-007 | shared fixture, setup/teardown, indirect import | coverage/fixture blind spot | fixture-using test excluded | allowed baseline + synthetic | fixture union, fallback |
| EXP-008 | add/delete/rename/case-only rename | path mapping error | old/new paths unresolved | synthetic | delete+add semantics |
| EXP-009 | malformed JSON, BOM, duplicate IDs, bad types | schema handling weakness | serializer accepts invalid case | synthetic | strict typed validator |
| EXP-010 | k sweep and LPT / greedy / round-robin | poor worker cost | chosen cost greater than alternatives | local durations | revise deterministic scheduler |
| EXP-011 | maximum-size repository / CPU / RSS | resource failure | cap exceeded or poor headroom | synthetic and official image | compact data / simplify |
| EXP-012 | stale metadata/base commit mismatch | wrong graph reused | fingerprint mismatch not caught | synthetic | hard base-hash guard |
| EXP-013 | runtime network / filesystem / user sandbox | boundary leak | unauthorized access attempted or needed | official container | remove dependency |
| EXP-014 | repeated identical invocation | nondeterminism | byte-different output or assignment | local | stable order and serialization |
| EXP-015 | dependency SBOM and license scan | incompatible/unknown license | unresolved license in release set | public metadata | replace or preserve compliant notices |
| EXP-016 | conflicting agent branches/interfaces | integration failure | contract tests fail | development operation | freeze interfaces and assign owner |
| EXP-017 | refresh public leaderboard snapshot | stale strategic assumptions | date/row coverage mismatch | public site | timestamp and source scope |
| EXP-018 | inject failure into each fallback condition | missing fallback wiring | any uncertainty yields narrow selection | synthetic | make fallback exhaustive |
| EXP-019 | holdout structural categories | memorization of 30 examples | category-specific miss increase | synthetic/public only | broaden rules or preserve fallback |

## Execution order

P0: EXP-001, 002, 003, 009, 012, 013, 014, 018. P1: EXP-004–008, 010, 011, 019. P2: EXP-015–017. The queue does not replace P09's full benchmark ledger; reconcile IDs before execution and preserve raw artifacts.
