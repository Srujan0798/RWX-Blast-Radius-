# 12 — Compliance and Safety Audit

## Officially stated rules

The official RWX challenge page states:
- Baseline-derived coverage maps, import maps and fixture maps are allowed.
- No answers worked out ahead of time and looked up by patch or kind of edit.
- No runtime network access.
- Public repository, own team's code, no sharing between teams.
- Build may access public package registries, fixed-tag GitHub releases and pinned sqlglot commit only.
- Runtime limits apply; logs to stderr and strict output contract.

Source: https://www.joinbuilders.org/buildathon/tracks/blast-radius

## Artifact classification

| Artifact | Data basis | Status | Risk / action |
|---|---|---|---|
| `tests.json` index | Official runtime input | Allowed input | Use exact numbering |
| Test duration vector | Official `tests.json` | Allowed input | Convert to integer ms |
| Test-file mapping | Official input | Allowed input | No answer labels |
| Baseline coverage map | Pinned baseline test run | Explicitly allowed | Make per-test provenance clear |
| Import map | Pinned baseline | Explicitly allowed | No patch-to-answer entries |
| Fixture map | Pinned baseline | Explicitly allowed | Preserve generic fixture relations |
| Static AST index | Pinned baseline source | Not expressly named | Treat as plausible but clarify if storing as a precomputed map |
| Static name/definition/use graph | Pinned baseline source | Not expressly named | Clarify organizer boundary; do not contain failing-test answers |
| Per-test runtime accessed names | Baseline test execution | Unresolved beyond “coverage map” wording | Ask organizer; use only if accepted |
| Dynamic import/test dependencies | Baseline execution | Unresolved | Ask organizer |
| Patch ID → failing tests | Sample/hidden answer lookup | Prohibited | Never embed |
| Edit kind → failing tests | Derived answer table | Prohibited | Never embed |
| Sample `answers` data | Local evaluation ground truth | Local evaluation only | Keep outside product artifacts and runtime |
| Historical per-patch failure cache | Prior commits and labels | Prohibited/unsafe | Do not use |

## Safety rules

1. Never let a low-confidence relation remove a direct coverage/file/fixture hit.
2. Parser failure widens scope.
3. Unknown changed line mapping widens scope.
4. `conftest.py`, pytest config, package init, plugin registry, global state and dynamic import risks widen scope.
5. Comment-only diffs are not assumed harmless.
6. Empty selection is not a generic “no relation” result; it needs evidence or full fallback.
7. Sample answers are used only by the independent local evaluator.
8. All output IDs are validated; duplicates rejected before serialization.

## Uncertainty flags

Use deterministic flags, not uncalibrated probabilities:
- `PATCH_PARSE_FAILURE`
- `UNMAPPED_PATH`
- `NEW_OR_DELETED_DEFINITION`
- `DYNAMIC_IMPORT`
- `REFLECTION_OR_EVAL`
- `MONKEY_PATCH_OR_REGISTRATION`
- `GLOBAL_OR_SHARED_STATE`
- `FIXTURE_OR_CONFIG_CHANGE`
- `PACKAGE_INIT_CHANGE`
- `COMMENT_ONLY_CHANGE`
- `GRAPH_METADATA_MISMATCH`
- `NO_CANDIDATES`

## MIT and third-party licensing

The buildathon's MIT release requirement is separate from licenses of imported code. Do not copy NameRTS or other repositories wholesale without inspecting copyright, license, dependencies and notices. Independently implementing a published algorithmic idea may reduce license friction but does not eliminate attribution or patent/legal questions. Keep research citations and a third-party inventory.

## Unresolved organizer questions

1. Are static AST/symbol/name indexes generated solely from the pinned baseline permitted as “maps” or general baseline analysis?
2. Are per-test dynamic coverage contexts (`pytest-cov --cov-context=test`) allowed as a coverage map?
3. Are baseline-only runtime accessed-name/bytecode summaries permissible when they do not contain patch-specific answer mappings?
4. Are dynamically observed import dependencies from a single baseline initialization run allowed?
5. Are compact precomputed dependency closures permitted, provided they are solely baseline-derived?

Until clarified, the safest explicit artifacts are coverage, import and fixture maps; advanced metadata is an opt-in layer with a compliance gate.
