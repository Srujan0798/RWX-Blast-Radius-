# 05 — COVERAGE AND DEPENDENCY RELIABILITY FAILURES (ADVERSARIAL ATTACK D)

P10 FILE 05 | RED-TEAM LANE RT-AG5 (Static-Analysis & Map Specialist) | 2026-11-21
Protocol P10 §7. Objective: challenge the reliability of baseline coverage (A1/L1) as
selection evidence; establish precisely what coverage proves and does not prove; determine
whether coverage and static analysis complement or merely duplicate one another. Evidence:
P05 coverage-based selection research (11_/08_), DeFlaker full text, kit build-time clause
(S002 L30), P08 A1 artifact spec.

---

## 1. What coverage proves — and what it does not (protocol §7 required distinction)

| Evidence class | What it establishes | What it does NOT establish | Design consequence |
| --- | --- | --- | --- |
| Execution evidence (coverage record) | test T executed line/file F at the labeled build run | that T depends on F's *future* behavior; that T would FAIL if F changes | coverage is NECESSARY-style evidence for misses, never sufficient for causation — union semantics (superset) is the only legal use |
| Static dependency evidence (import/name edges) | T's file imports/mentions module M at pin | that T executes M's changed parts; that a breakage propagates | over-approximation only; safe direction |
| Semantic dependence | T's outcome is a function of M's behavior | NOT ESTABLISHABLE STATICALLY in general | only execution of the patched repo could establish it — unavailable at runtime; hence conservatism |
| Actual failure causation | T fails BECAUSE of the patch | NOT ESTABLISHABLE at selection time at all | the scorer defines it; we can only upper-bound the candidate set |

## 2. Coverage failure scenarios (protocol §7 investigation list)

| ID | Scenario | Effect on A1/L1 | Guard |
| --- | --- | --- | --- |
| CF-01 | One test covers many modules (hub tests: parser/optimizer round-trips) | hub test selected for almost any change → makespan floor from heavy files | unavoidable; measure hub concentration (E-129); scheduling handles the cost, not the selection |
| CF-02 | Test reaches shared functions (utils, expression base classes) | any change to a shared util pulls every covering test | same as CF-01; intra-file refinement is the only lever |
| CF-03 | Import-without-execution (test imports module, never runs changed function) | import edge exists, coverage edge absent | this is why import layer is NOT redundant (§4); L1 alone would miss the file only if coverage is the sole channel — but absence of coverage is fine here: if nothing EXECUTES the changed code, only import-time failures matter → insurance covers |
| CF-04 | Path diversity: different executions through the same function (parametrization) | one recorded path; another parametrized case exercises a different branch | coverage is per-line/file, not per-path: line-level record is the union of paths taken in THE labeled run; a patch flipping an unrecorded branch can break an uncovered sibling case → corpus replay E-14/E-35 measures; residual documented |
| CF-05 | Conditional coverage (branch not taken at pin) | same as CF-04 | same |
| CF-06 | Missing coverage records (test crashed/errored during labeled run; collection failure) | test absent from A1 → treated as uncovered | structural inclusion rule (ADV-09): no-record tests join selection on import/fixture grounds; A1 build asserts collection count == tests.json count (E-45) |
| CF-07 | Fixtures accessing changed code indirectly (factory fixtures, conftest helpers) | helper executes in fixture setup, attributed to the fixture's test — usually covered; but conftest-defined helpers executed for MANY tests may look like narrow coverage | A4 conftest closure; helper-file changes widen via name/import edges |
| CF-08 | Dynamically created dependencies (tests writing modules then importing) | invisible | documented residual (FN-23); E-134 frequency check |
| CF-09 | Setup/teardown side effects (module-level state mutations in test files) | state coupling invisible to coverage | fixture layer + global-mutation trigger (FN-09/10) |

## 3. The coverage-vs-static relationship (protocol §7 complement/redundancy question)

- **Complement, not duplicate** — the two evidence classes fail in DIFFERENT directions:
  coverage misses import-time failures (nothing executes; module fails to import → official
  semantics make ALL its tests fail — CF-03 channel); import edges miss nothing at runtime
  but massively over-select for hub modules. The union takes each layer's strength: coverage
  bounds the plan from below (execution evidence), import closure + insurance bound it from
  the safety side (structural superset).
- **Measured overlap discipline**: P09 E-58 ablation already requires the import layer's
  MARGINAL value (misses prevented + seconds cost beyond coverage union) to be measured, not
  assumed. This lane adds the mirror requirement: coverage's marginal value beyond the
  import+insurance superset must equally be measured (E-130) — if import closure ⊇ coverage
  on this corpus, A1's role reduces to the L1b refinement substrate, and the artifact
  ranking changes accordingly.
- **Never let a precision layer consume coverage's authority**: L1b/L2 may refine INSIDE
  selected files only; no layer may remove a file from the union (02_ §4 invariant).

## 4. Honesty ledger

No coverage failure has been demonstrated (nothing executed); CF-01..CF-09 are
HIGH-CONFIDENCE/THEORETICAL mechanism analyses. The single most actionable finding: A1's
build-time completeness assertion (collection count == tests.json count; per-test record
presence) is the difference between "coverage is authoritative" and "coverage has holes we
silently fill" — elevated to COR-07 (verify + assert at build; defensive structural fill for
record-less tests).

STATUS: RT-AG5 independent review COMPLETE.
