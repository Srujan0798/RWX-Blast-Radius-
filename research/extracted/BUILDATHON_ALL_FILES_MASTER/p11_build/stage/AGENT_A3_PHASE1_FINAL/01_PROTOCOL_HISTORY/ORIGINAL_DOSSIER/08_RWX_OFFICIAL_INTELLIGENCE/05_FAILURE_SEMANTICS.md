# 05 — FAILURE SEMANTICS

P02 v2.0 FILE 05 | AGENT A1 | 2026-11-21 | Sources: S002 L26-L27 (verbatim), S005, kit README/answers.json.

## The official definition (VERIFIED, verbatim)

"A test fails on a commit when pytest reports a failure, an error, or a timeout for it,
or when its file cannot be imported. A test with subtests is one test, and one failing
subtest fails it." [S002 L26]
"A change that only adds a comment is not promised to be harmless." [S002 L27]

## Component semantics

| Component | Meaning | Design consequence |
| --- | --- | --- |
| pytest failure | test ran and asserted wrong | normal selection target |
| pytest error | collection/runtime error (e.g., fixture error, exception outside asserts) | error paths can break broadly — a broken shared fixture/conftest fails MANY tests at once |
| timeout | test exceeded its allotted time | slow tests failing by timeout still count as misses; timeout behavior may be environment-tuned (labels were made in the pinned Docker env) |
| import failure | the test FILE cannot be imported | a patch that breaks a module's importability fails EVERY test in importing files — catastrophic-class miss (e.g., sample commit with 37 failing tests is plausibly an import/collection break) |
| subtests | one logical test; any failing subtest fails the whole numbered test | selection is at pytest-test granularity; subtest outcomes are not separately addressable |
| skipped tests | "cannot fail and have no number" [S005 L4] | fully ignorable — they never cause misses |

## Zero-break commits and the safe/unsafe distinction

- Zero-break commits are REAL and COMMON: 12 of 30 sample commits fail no tests
  (kinds: code 16, fixture 8, multi 3, comment 3 — note even "comment"-kind patches can
  break things, per S002 L27). [kit answers.json; VERIFIED data]
- SAFE zero-test decision: running nothing on a commit that truly breaks nothing = 0 s.
- UNSAFE omission: running nothing (or too little) on a commit whose failing test was
  omitted = +300 s. The asymmetry is total: best case saves ~40 s (vs starter behavior),
  worst case costs 300+ s. CALIBRATION, not bravery, is the winning posture (HYPOTHESIS
  for P07: the optimal selector is near-greedy on coverage certainty and near-empty only
  on provably-disjoint changes).
- Multi-failure commits: up to 37 failing tests on one sample commit; import-breaking
  patches fail whole files; fixture-kind patches fail every test using the fixture.

## Uncertain dependencies (the core epistemic problem)

- We never see F(c) for unseen commits; the sample answers exist only for development.
- Misses are reported as a COUNT, never which commits — feedback is intentionally blind.
- Therefore every selection decision is decision-making under uncertainty with an
  asymmetric loss (300 s vs saved seconds). The selector must reason: P(test t fails | patch p)
  from permitted evidence only (patch content + pinned-commit maps + live analysis).
- Tests that fail only under specific changes (the normal RTS case) vs tests that fail
  on almost any change (globally flaky/broad-coupled: e.g., an import-graph-adjacent
  optimizer test) have very different miss costs — the selector must distinguish them
  from map structure (e.g., tests covering many modules are high-risk-to-skip).

## Note on environment parity for failure prediction

Test outcomes were labeled in the pinned Docker environment (python:3.13-slim digest
e48f59..., per the official Dockerfile comment). Any LIVE test execution we use for
selection signals must reproduce that environment, or its conclusions may mislabel.
[kit Dockerfile; VERIFIED] (Relevant to Phase 2 implementation; recorded now as contract.)
