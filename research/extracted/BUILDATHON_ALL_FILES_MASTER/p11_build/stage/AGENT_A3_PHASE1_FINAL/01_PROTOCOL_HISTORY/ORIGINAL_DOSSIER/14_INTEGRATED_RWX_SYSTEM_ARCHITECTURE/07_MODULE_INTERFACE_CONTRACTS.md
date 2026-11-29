# 07 — MODULE INTERFACE CONTRACTS

P08 FILE 07 | AGENT A1 | 2026-11-21 | Protocol §4 (mandatory): per-module name, responsibility, input
schema, output schema, required data, dependencies, error behaviour, performance, acceptance criteria,
with proposed Python signatures. These are the frozen contracts AG-6 implements against; any change =
new DECISIONS entry + downstream re-validation (P04 rule 4). Types are descriptive (dataclasses), not
prescriptive of implementation internals.

---

## M1 — Input & Environment Validator (owner AG-7)

Responsibility: load tests.json, enumerate commits, load + integrity-check artifacts, expose
durations/ids; decide defensive mode.
```python
class InputValidator:
    def load(self, data_dir: Path = Path("/data"),
             maps_dir: Path = Path("/app/maps")) -> Environment: ...
# Environment:
#   tests: list[TestEntry]           # {number:int, id:str, file:str, seconds:float}
#   durations_ms: list[int]          # index == number; round(seconds*1000)
#   skipped_ids: set[str]            # cannot fail, no number
#   commit_ids: list[str]            # sorted stems of /data/commits/*.patch
#   artifacts: ArtifactStore         # A1..A8 or DEFENSIVE (integrity failure)
#   defensive_mode: bool
```
Required data: tests.json schema exactness (number 0-based no gaps; seconds 3 decimals); artifact
headers. Dependencies: artifacts loader only. Error behaviour: missing /data files → exception caught
by M10 batch-level fail-safe (full-suite plans, still valid); corrupt artifact → defensive_mode=True
(AD-12); NaN/Inf seconds → defensive row handling via round() semantics (assert finite, else defensive).
Performance: ≤ 1.5 s startup target. Acceptance: E-00 reproduces kit counts (1,620 + 1 skipped);
integrity check demonstrably flips defensive mode on a corrupted artifact (test fixture).

## M2 — Patch Parser (owner AG-6)

Responsibility: unified diff → ChangeSet; tolerate unfamiliar content predictably.
```python
class PatchParser:
    def parse(self, patch_bytes: bytes) -> ChangeSet: ...
# ChangeSet:
#   commit_id: str
#   files: list[FileChange]  # {path:str, old_path:str|None (rename),
#                            #  status: M|A|D|R, is_binary: bool,
#                            #  hunks: list[Hunk]}  # Hunk = (old_start, old_len, new_start, new_len)
#   parse_ok: bool
```
Required data: none beyond the patch. Dependencies: unidiff (or hand-rolled twin, A/B at T1, AD-06).
Error behaviour: malformed/binary/unrecognized diff → `parse_ok=False`, empty file list → M7 routes
to FULL SUITE (uncertainty ≠ failure; recorded in audit as R_RULE_UNPARSEABLE). Never raises to the
batch loop (M10 catches anyway). Performance: ~1–3 ms/patch. Acceptance: replays all 30 sample patches
with zero parse exceptions; synthetic malformed-diff fixture → full-suite plan (E-00/E-19 corpus).

## M3 — Change Intelligence Engine (owner AG-6)

Responsibility: classify changed files; compute changed elements (A6 checksums + AST re-parse of
changed .py only); structural/import-safety flags; conservative change classification for policy (NOT
kind→tests lookup — D-039).
```python
class ChangeAnalyzer:
    def classify(self, change_set: ChangeSet, env: Environment) -> FileClasses: ...
    def analyze(self, change_set: ChangeSet, artifacts: ArtifactStore) -> ChangeIntel: ...
# FileClasses: {path: SOURCE|TEST|FIXTURE|CONFTEST|CONFIG|DOCS|OTHER}
# ChangeIntel:
#   changed_source_files: list[FileRef]         # with per-file hunk ranges
#   changed_element_ids: list[int]              # A6 checksum diff (AST+bytecode)
#   structural_change: bool                     # top-level def/class/import/__all__ delta or parse failure
#   import_safe: bool                           # all changed .py parse AND no structural delta
#   changed_fixture_ids: list[int]
#   config_changed: bool                        # setup.py/pyproject/requirements/…
#   docs_only: bool
```
Dependencies: M2 output, A6. Error behaviour: unparseable .py → `structural_change=True`,
`import_safe=False` (insurance rule applies); binary files → OTHER + conservative. Performance:
checksum lookups O(changed files); ast.parse only changed files (~ms each). Acceptance: on sample
replay, changed-element set has ZERO false negatives vs known diffs (E-12 component, B8 check);
structural flag matches manual inspection on the structural synthetic corpus (E-17).

## M4 — Dependency & Graph Engine (owner AG-5 build / AG-6 runtime loader)

Responsibility: read-only query layer over A1..A5/A7; all graph traversals; no mutation.
```python
class GraphEngine:
    def coverage_hits(self, file_ids: list[int]) -> int: ...            # test bitset (L1)
    def symbol_hits(self, file_id: int, hunk_ranges: list[Hunk]) -> int: ...  # (L1b)
    def importers(self, module_ids: list[int], whole_file: bool) -> int: ...  # (L2b / insurance)
    def fixture_hits(self, fixture_ids: list[int]) -> int: ...          # (L1f)
    def reachable_names(self, elem_ids: list[int]) -> int: ...          # name bitset (reverse Def/Use BFS)
    def tests_for_names(self, name_mask: int) -> int: ...               # AN[t] ∩ reachable (L2)
    def trigger_targets(self, elem_ids_or_files: list[int]) -> list[tuple[int, int]]: ...  # (target, tier)
```
Required data: A1..A5, A7 loaded once (M1). Dependencies: artifacts loader. Error behaviour: unknown
id (e.g., file added by patch, absent at build) → treated as NO RECORD → orphan/conservative routing
in M5/M7 (uncertainty, not error); index violation detected at load (M1 defensive). Performance:
bitset ops + bounded BFS; hub-name fan-out monitored in E-12. Acceptance: index round-trip test
(every query answer reproducible from raw artifact dump); graph-check CI recipe (P06 g2).

## M5 — Impact Analysis Engine (owner AG-6)

Responsibility: accumulate per-layer evidence bitsets; direct vs transitive distinction; no selection
policy here.
```python
class ImpactEngine:
    def accumulate(self, intel: ChangeIntel, graphs: GraphEngine) -> Evidence: ...
# Evidence:
#   L1, L1b, L2, L2b, L1f, L3: int        # test bitsets per layer (transitive where named)
#   tiers: T1, T2, T3, T4: int            # AEGIS classification (computed membership)
#   direct: int                           # direct impact = coverage-of-changed-function ∪ changed test file ∪ direct import
#   transitive: int                       # graph/import/fixture closure minus direct
#   audit: dict[int, list[str]]           # test_id -> layer hits
```
Dependencies: M3, M4. Error behaviour: empty evidence for a changed element → recorded as orphan
(→ M7 orphan rule), never silently dropped. Performance: bitset ORs. Acceptance: E-18 per-layer
attribution matches ablation runs; direct/transitive split consistent with 09_ §2 definitions.

## M6 — Test Selection Engine (owner AG-6)

Responsibility: produce candidate set S deterministically; dedupe; validate identifiers; emit audit.
```python
class TestSelector:
    def select(self, evidence: Evidence, env: Environment) -> Selection: ...
# Selection:
#   S: int                       # union bitset (tier policy: T1|T2|T3 always; LANCE gate optional)
#   audit: dict[int, list[str]]  # provenance (06_ §3)
```
Dependencies: M5. Policy constants (AD-09/AD-10) injected, not hardcoded in module. Error behaviour:
S containing skipped/unknown numbers → M10 assertion failure (structural, never happens by
construction). Performance: microseconds. Acceptance: determinism test (identical bytes ×3 runs);
audit completeness (every S member has ≥1 layer hit or rule reason).

## M7 — Risk & Fallback Engine (owner AG-6; policy AG-1/AG-4)

Responsibility: R-rules, trigger expansion, empty-plan gate, defensive floor — the scoring-justified
conservatism.
```python
class RiskEngine:
    def apply_rules(self, selection: Selection, intel: ChangeIntel, graphs: GraphEngine) -> FinalPlan: ...
    def gate(self, plan: FinalPlan, calibration: Calibration) -> FinalPlan: ...
# FinalPlan:
#   mode: SELECTED | EMPTY | SUITE
#   S: int
#   reason: str                   # e.g. "config_changed", "gate_pass", "defensive_floor", "structural_import_risk"
```
Rules (ordered): config → SUITE; unparseable → SUITE; structural/import-risk → whole importing test
files; docs-only & no importers → EMPTY-candidate (analysis-derived); trigger hit → expand MODULE/DIR/
SUITE; all-empty + gate(E-08-passed, θ0=6.15%) → EMPTY else DEFENSIVE_FLOOR (importers, else SUITE).
Error behaviour: calibration unset → gate disabled (AD-09). Performance: negligible.
Acceptance: E-17 zero misses across stress kinds with BULWARK core; every FinalPlan.reason maps to a
rule id in this table (audit).

## M8 — Worker Scheduler (owner AG-6)

Responsibility: exact worker-count decision + deterministic assignment (AD-08).
```python
class WorkerScheduler:
    def schedule(self, selected: FinalPlan, durations_ms: list[int]) -> list[list[int]]: ...
```
Semantics: EMPTY → []; SUITE/SELECTED → for W in 1..8: LPT (desc duration, tie number asc, least-loaded
lowest-index) → cost = max_load + 2000·W; argmin, tie → fewer W; best-of-3 heuristics upgrade.
Error behaviour: none (pure arithmetic); M10 asserts ≤8 non-empty, no dups. Performance: ms.
Acceptance: E-07/E-15 — emitted cost ≤ LPT bound on adversarial synthetic loads; kit anchors
reproduced (full-suite W*=4; parser-file W*=1; optimizer-file W*=3).

## M9 — Output Serializer (owner AG-6)

Responsibility: exact official output contract.
```python
class OutputSerializer:
    def line(self, commit_id: str, workers: list[list[int]]) -> str: ...
    def flush(self) -> None: ...   # single buffered write at batch end
```
Contract: `{"commit": <str>, "workers": [[int,...],...]}`; exactly two keys; ints only (no 3.0/true);
empty lists never emitted (M8 guarantees; serializer asserts); UTF-8, `\n`-terminated, no BOM, no
logging on stdout. Error behaviour: assertion failure → M10 fail-safe plan for that commit.
Performance: single buffer write. Acceptance: kit `make check` clean; 2 MB bound asserted (E-19).

## M10 — Internal Validation & Error Control (owner AG-6/AG-7)

Responsibility: per-commit guard; batch fail-safe; internal-structure validation; separation of
INTERNAL ERROR (our bug → fail-safe full-suite plan + stderr trace) from ANALYTIC UNCERTAINTY
(routed through M7 rules, recorded in audit).
```python
class Guard:
    def run_commit(self, commit_id: str, patch_bytes: bytes, env: Environment) -> str: ...
    def run_batch(self, env: Environment) -> None: ...
```
Error behaviour: any exception in M2..M9 for a commit → SUITE plan for that commit + stderr log;
startup integrity failure → defensive batch (AD-12); final pre-write validation of every line
(number range, uniqueness, ≤8 workers, JSON-parseability). Acceptance: chaos tests (injected faults
per module) all produce valid batch output; E-19 passes.
