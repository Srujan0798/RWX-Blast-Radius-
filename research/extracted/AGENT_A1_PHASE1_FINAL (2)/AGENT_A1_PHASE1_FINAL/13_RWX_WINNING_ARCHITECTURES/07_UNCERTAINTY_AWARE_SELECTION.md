# 07 — Architecture E: Uncertainty-Aware Conservative Selection

## Purpose

Use explicit evidence classes to decide when to select narrowly and when to widen. Do not fabricate per-test probabilities. A categorical policy is preferred initially because the sample contains only 30 commits and the hidden set includes unseen change types.

## Evidence tiers

| Tier | Evidence | Action |
|---|---|---|
| 0 — Parse/metadata failure | Invalid diff, unrecognized path, missing index, unsupported syntax | Full test suite |
| 1 — Global/dynamic risk | `conftest.py`, pytest config, package initializer, plugin/registry, global shared state, dynamic import/reflection, decorator registration, monkeypatch infrastructure | Full suite or validated broad scope |
| 2 — Direct structural evidence | Changed file/test file, baseline coverage, exact fixture dependency, direct definition/use edge | Include all linked tests |
| 3 — Indirect relation | Importer closure, transitive symbol/name relation, base class/global dependency | Include reachable tests; broaden on ambiguity |
| 4 — No candidates | No map or graph relation discovered | Full suite by default; do not return empty merely because analysis found nothing |

Tiers are not probability bands. They are deterministic safety actions.

## Monotone widening rule

Candidate scope only widens as uncertainty increases:

`direct_candidates ⊆ file/module scope ⊆ import/fixture/related scope ⊆ all_tests`

No later low-confidence model or heuristic may subtract tests from a higher-confidence evidence source.

## Change-risk flags

- Import or module-level top-level behavior.
- `__init__.py`, `conftest.py`, pytest configuration, global registry or dialect registration.
- Dynamic imports, `eval`, `exec`, reflection or `getattr` with dynamic names.
- Monkey patching, decorators that register functions/classes, metaclasses, descriptors.
- Changed base class or shared global/class variable.
- Renamed/deleted files or new definitions not present in baseline metadata.
- Parser failure, context mismatch or stale metadata checksum.
- Comment-only changes: official challenge explicitly says a comment-only change is not promised harmless. Do not auto-skip.

## Optional probabilistic calibration (not initial release)

A statistical risk model is only acceptable if:
- calibrated on a defined development partition;
- evaluated on a separate held-out partition;
- group-split by change type/commit lineage to avoid leakage;
- calibration quality is reported (reliability, Brier/log loss as relevant);
- hidden-distribution shift is acknowledged;
- fallback still protects unrepresented categories.

A confidence score is not a formal safety guarantee. With only 30 sample commits, probability estimates may have high uncertainty.

## Scoring argument

The expected benefit of including additional tests can be expressed as:

`300 × reduction_in_P(any_miss_on_commit) - increase_in_busiest_worker_seconds - 2 × extra_workers - extra_selector_CPU`

The miss probability is commit-level because the official penalty is per commit if at least one failing test is omitted. The exact change in miss probability is unknown until calibrated; do not invent it.

## Pseudocode

```text
select_E(patch, evidence):
    if not evidence.patch_parsed or evidence.index_invalid:
        return ALL_TESTS
    if evidence.global_or_dynamic_risk:
        return ALL_TESTS
    candidates = evidence.direct
    candidates |= evidence.import_and_fixture
    candidates |= evidence.static_reachability
    if evidence.unresolved_changed_element:
        candidates |= evidence.file_or_module_scope
    if candidates.empty:
        return ALL_TESTS
    return candidates
```

## Phase 2 experiments

- Compare A versus E on every sample commit.
- Bucket sample outcomes by change kind for analysis only; never embed kind-to-answer mapping.
- Leave-one-kind-out evaluation to expose distribution shift.
- Inject synthetic diff parser failures and unsupported constructs only in local tests.
- Validate widening behavior for changed config, imports, decorators, globals and new symbols.

## Rejection criterion

If categorical widening adds so many tests that the score is poor, refine only those fallback rules with evidence. Never remove fallback solely to improve practice score if held-out safety degrades.
