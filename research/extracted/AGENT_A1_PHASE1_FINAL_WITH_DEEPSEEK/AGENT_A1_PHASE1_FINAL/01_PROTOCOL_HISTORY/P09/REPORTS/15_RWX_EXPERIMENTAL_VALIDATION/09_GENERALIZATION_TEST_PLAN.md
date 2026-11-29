# Generalization and Unseen-Change Test Plan

## Objective

Evaluate whether the selector relies on general baseline relationships rather than memorized sample patch answers. The final includes unseen commits and change kinds not represented in practice.

## Development split

The official practice set has only 30 commits. After inspecting the starter's labels and diff categories, create a deterministic development/holdout split grouped by change category where possible. Store split IDs in the offline evaluation harness, not in product metadata. Because the set is small, report results per commit and warn that estimates are noisy.

Use leave-one-change-category-out where the sample distribution permits. Do not tune on the holdout until candidate configuration is frozen. If a category has only one example, treat the test as a qualitative case, not a statistically stable estimate.

## Structural scenario catalogue

- Function body edit.
- Signature/default argument edit.
- Class method edit.
- Inheritance/base-class edit.
- Import addition/removal/alias/re-export.
- Shared module/global variable mutation.
- Decorator or descriptor change.
- `__init__.py` / package export change.
- Dynamic import / `getattr` / reflection marker.
- Monkey-patching or callback registration.
- Fixture/conftest/config change.
- Multi-file coordinated patch.
- File addition/deletion/rename.
- Comment-only patch (official page explicitly does not guarantee harmlessness).
- Unknown or malformed patch form.

These scenarios test parser and fallback semantics. Unless official ground-truth failing labels exist, they do not support a numerical failure-recall claim.

## Protocol

1. Freeze candidate code/config and sample split before observing holdout metrics.
2. Use sample answer labels only in the offline evaluator.
3. Do not pass answers or per-patch failure labels into product build or runtime.
4. Run each category scenario through the selector; inspect candidate expansion and fallback class.
5. Test monotonicity: adding uncertainty markers or removing a metadata edge cannot shrink the candidate set under the conservative policy.
6. For holdout sample commits with labels, report exact misses and official per-commit penalty.
7. For synthetic structural cases without labels, report whether required fallback behavior occurred, not whether unknown failures were detected.

## Acceptance

- Zero known failing-test misses on held-out labeled practice commits is required to promote a candidate.
- All unsupported change categories trigger documented conservative expansion.
- No product artifact contains patch-to-failure answers or a map from edit kind to failing tests.
- No claim of final unseen-test correctness is made without final labels.
