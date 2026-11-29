# P08 — Module Interface Contracts

These are proposed interfaces, not existing implementation. Shared immutable types live in `contracts.py`; modules must not import one another cyclically.

## Shared types

```python
from dataclasses import dataclass
from typing import Mapping, Sequence, FrozenSet

@dataclass(frozen=True)
class TestMeta:
    number: int
    node_id: str
    file: str
    duration_ms: int

@dataclass(frozen=True)
class PatchHunk:
    old_start: int
    old_count: int
    new_start: int
    new_count: int
    added_lines: tuple[str, ...]
    removed_lines: tuple[str, ...]

@dataclass(frozen=True)
class ChangeSet:
    commit_id: str
    changed_old_paths: tuple[str, ...]
    changed_new_paths: tuple[str, ...]
    hunks_by_path: Mapping[str, tuple[PatchHunk, ...]]
    file_status: Mapping[str, str]  # add/delete/modify/rename/unknown
    parse_ok: bool
    unmapped_paths: tuple[str, ...] = ()

@dataclass(frozen=True)
class ChangeFacts:
    paths: FrozenSet[str]
    modules: FrozenSet[str]
    changed_elements: FrozenSet[int]
    risk_flags: FrozenSet[str]
    unsupported_constructs: FrozenSet[str]

@dataclass(frozen=True)
class ImpactEvidence:
    candidate_test_files: FrozenSet[str]
    reasons_by_file: Mapping[str, FrozenSet[str]]
    risk_flags: FrozenSet[str]
    evidence_complete: bool

@dataclass(frozen=True)
class FallbackDecision:
    scope: str  # none, files, modules, package, all
    reasons: tuple[str, ...]
    select_all: bool

@dataclass(frozen=True)
class WorkerAssignments:
    workers: tuple[tuple[int, ...], ...]
    objective_seconds: float
    max_load_ms: int
    active_workers: int
```

## Module contracts

### 1. Input/environment validator

`load_runtime_context(data_dir: Path, metadata_dir: Path) -> RuntimeContext`

- Reads `/data/tests.json`, enumerates `/data/commits/*.patch`, validates test numbers and converts `seconds` to integer milliseconds using the official rule `round(seconds × 1000)`.
- Validates metadata schema/hash/source commit.
- Metadata mismatch: mark all maps unusable; per-commit selector widens to all tests.
- If `tests.json` or commit enumeration is globally invalid, fail with stderr and nonzero exit. Valid test IDs cannot be fabricated.

### 2. Patch parser

`parse_unified_diff(commit_id: str, patch_bytes: bytes) -> ChangeSet`

- Parses unified diff file headers/hunks and normalizes paths.
- Detects add/delete/rename/binary/unmapped forms.
- Unknown syntax returns `parse_ok=False` with flags; never silently returns an empty valid changeset.

### 3. Change-intelligence engine

`classify_change(change: ChangeSet, optional_ast: ASTIndex | None) -> ChangeFacts`

- Maps old-side line spans to enclosing baseline AST elements only when optional static index is approved and artifact-valid.
- Detects high-risk generic path classes: `conftest.py`, pytest config, `__init__.py`, plugin/registry/config/global-state areas.
- New/deleted definitions or unresolved spans create risk flags.

### 4. Dependency/map engine

`lookup_positive_evidence(facts: ChangeFacts, indexes: BaselineIndexes, tests: RuntimeTestIndex) -> ImpactEvidence`

- Queries direct test paths, coverage postings, reverse imports, fixture consumers and optional approved AST/name edges.
- Returns candidate files with reason provenance.
- Never removes a candidate found by another allowed evidence source.

### 5. Impact analyzer

`analyze_impact(change: ChangeSet, facts: ChangeFacts, indexes: BaselineIndexes, tests: RuntimeTestIndex) -> ImpactEvidence`

- Unions direct and transitive positive evidence.
- Uses package/module scope only where map semantics justify it; if completeness is uncertain, widen.

### 6. Test-selection engine

`select_test_numbers(evidence: ImpactEvidence, fallback: FallbackDecision, tests: RuntimeTestIndex) -> tuple[int, ...]`

- Converts candidate test files to numbers using runtime `tests.json`.
- Deduplicates and validates IDs.
- If `select_all`, returns every valid test number.

### 7. Risk/fallback engine

`decide_fallback(change: ChangeSet, facts: ChangeFacts, evidence: ImpactEvidence, metadata_health: MetadataHealth) -> FallbackDecision`

- Monotone widening: none → files → modules/package → all.
- Unknown input cannot narrow the candidate set.
- Uses categorical reason flags, not uncalibrated probabilities.

### 8. Virtual-worker scheduler

`schedule_virtual_workers(test_numbers: Sequence[int], duration_ms: Mapping[int, int], max_workers: int = 8) -> WorkerAssignments`

- Computes deterministic LPT for each feasible `k` and chooses minimum `max_load_ms/1000 + 2*k`.
- Launches no OS workers and executes no tests.

### 9. Output serializer

`serialize_record(commit_id: str, assignments: WorkerAssignments) -> bytes`

- Emits standard UTF-8 JSON with exactly two top-level keys, `commit` and `workers`; no NaN/Infinity/BOM. The writer appends newline.

### 10. Internal validation/error control

`validate_record(record: OutputRecord, valid_commits: set[str], valid_tests: set[int]) -> None`  
`fallback_record(commit_id: str, tests: RuntimeTestIndex, reason: str) -> OutputRecord`

- Validates exact fields, one record per commit, valid test IDs, no duplicates and ≤8 nonempty workers.
- Per-patch exception: log to stderr and produce all-tests fallback if global inventory is valid.
- Global corruption preventing valid identifiers: abort instead of emitting invalid JSON.

## Interface invariants

- Build metadata is immutable at runtime.
- Functions are deterministic for the same inputs.
- Diagnostics never enter stdout.
- Runtime has no network/cloud dependency.
- Optional providers are injected behind a feature flag and disabled until approved.

## Aggregate context types (additional proposed contracts)

```python
@dataclass(frozen=True)
class RuntimeTestIndex:
    by_number: Mapping[int, TestMeta]
    numbers_by_file: Mapping[str, tuple[int, ...]]
    all_numbers: tuple[int, ...]
    inventory_hash: str

@dataclass(frozen=True)
class BaselineIndexes:
    coverage_tests_by_source: Mapping[str, tuple[str, ...]]
    importers_by_module: Mapping[str, tuple[str, ...]]
    fixture_consumers: Mapping[str, tuple[str, ...]]
    manifest_hash: str
    optional_ast: object | None = None
    optional_names: object | None = None

@dataclass(frozen=True)
class MetadataHealth:
    source_commit_matches: bool
    schema_matches: bool
    hashes_match: bool
    coverage_complete: bool
    optional_metadata_approved: bool

@dataclass(frozen=True)
class RuntimeContext:
    tests: RuntimeTestIndex
    commit_ids: tuple[str, ...]
    indexes: BaselineIndexes
    metadata_health: MetadataHealth

@dataclass(frozen=True)
class OutputRecord:
    commit: str
    workers: tuple[tuple[int, ...], ...]
```

## Module acceptance criteria

| Module | Minimum acceptance |
|---|---|
| 1 | Reject malformed global inventory; detect stale map/source hash; derive valid tests exactly |
| 2 | Parse standard unified diffs and explicitly flag unsupported/binary/unmapped cases |
| 3 | Preserve old/new path/hunk information; classify high-risk scope without patch-answer lookup |
| 4 | Deterministic map lookup; expose evidence provenance; no silent truncation |
| 5 | Union positive evidence; record incompleteness and risk flags |
| 6 | Return only valid, deduplicated test numbers or all-tests fallback |
| 7 | Risk widening is monotone; no arbitrary probability thresholds |
| 8 | Never change selected union; all tests appear exactly once; k≤8 |
| 9 | Exactly two JSON fields; valid UTF-8; one line per commit; no logs |
| 10 | Validate all records; catch per-commit failures; final commit coverage is exact |

## Input schema invariants to enforce in Module 1

- `/data/tests.json` is an object with a `tests` array; each entry has `number`, `id`, `file`, `seconds`.
- Test numbers begin at zero with no gaps and retain the listed order.
- A second `skipped` entry may name environment-skipped tests; these have no number and cannot fail, so do not add them to the schedulable inventory.
- Convert each `seconds` value to integer milliseconds as `round(seconds * 1000)` exactly once.
- Reject booleans or non-integer values where an integer test number is required; do not rely on Python's `bool` subclassing `int`.
- Normalize file paths consistently with patch and map paths; preserve original node IDs for diagnostics only.
- Build `numbers_by_file[file]` as an ordered tuple of test numbers; one file may correspond to multiple tests.

## Output record invariants to enforce in Module 10

- Top-level object contains exactly `commit` and `workers`.
- `commit` is a known string id and occurs exactly once across output lines.
- `workers` is a list of lists containing whole JSON numbers; JSON booleans, strings and fractional values are invalid.
- Every test number exists in `tests.json`; no number repeats within or across worker lists for one commit.
- Empty worker lists are dropped before counting; at most eight nonempty workers remain.
- One line must exist for every input commit. Lines may be in any order.
- UTF-8 only; no BOM; standard JSON (no NaN/Infinity); stdout ≤2 MB and contains no logs.
