# 07 — Module Interface Contracts
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

These contracts are frozen at DAG node **K03** (17), and `contracts/SCHEMA.sha256` records their hash. A change after K03 needs an A1 ticket and a re-run of every dependent task's acceptance test. The signatures are **proposed interfaces [AD]**, not implemented code.

## 0. Shared types (`model.py`, layer L0, no logic)
```python
from dataclasses import dataclass
from enum import Enum
from typing import Literal

Bits = int  # Python int used as a bitset over the map-internal test index (0..N_map-1)

@dataclass(frozen=True, slots=True)
class TestRec:            # one entry of /data/tests.json
    number: int           # the only identifier allowed in output (SCORING.md unknown_test)
    id: str               # "tests/x.py::Cls::test_y"; maps are keyed by id (D-09)
    ms: int               # round(seconds*1000), the scorer's unit (SCORING.md)
    file: str

@dataclass(frozen=True, slots=True)
class TestCatalog:
    tests: tuple[TestRec, ...]            # sorted by number
    by_id: dict[str, int]                 # id -> number
    ms_of: dict[int, int]                 # number -> ms
    skipped_ids: frozenset[str]           # optional "skipped" key; never emitted
    zero_ms: tuple[int, ...]              # numbers with ms == 0 (94 on the sample, E-P8-3)
    all_numbers: tuple[int, ...]

@dataclass(frozen=True, slots=True)
class CommitRef:
    commit_id: str        # Path.stem of /data/commits/<id>.patch
    path: str

class FileStatus(Enum): MODIFIED="M"; ADDED="A"; DELETED="D"; RENAMED="R"; COPIED="C"; BINARY="B"; MODE_ONLY="T"

@dataclass(frozen=True, slots=True)
class Hunk:
    old_start: int; old_len: int; new_start: int; new_len: int
    lines: tuple[tuple[str, bytes], ...]  # (" ", "-", "+", "\\") with raw bytes (no decoding)

@dataclass(frozen=True, slots=True)
class FileChange:
    old_path: str | None; new_path: str | None; status: FileStatus
    hunks: tuple[Hunk, ...]; similarity: int | None; mode_change: tuple[str, str] | None

@dataclass(frozen=True, slots=True)
class Issue:              # parse/analysis problem, not an exception
    code: str             # e.g. "P-MALFORMED-HUNK", "A-APPLY-FAIL", "A-SYNTAX-POST"
    path: str | None; detail: str

@dataclass(frozen=True, slots=True)
class ChangeSet:
    commit_id: str; files: tuple[FileChange, ...]; issues: tuple[Issue, ...]; raw_bytes: int

class FileKind(Enum):
    SRC_PY="src_py"; TEST_PY="test_py"; TEST_SUPPORT_PY="test_support_py"; FIXTURE="fixture"
    RUNNER_CONFIG="runner_config"   # pyproject.toml, setup.cfg, pytest.ini, tox.ini, conftest.py
    BUILD_FILE="build_file"         # setup.py, sqlglotrs/**, Makefile
    OTHER="other"                   # docs, *.md, CI files, anything else

class RegionKind(Enum):
    FUNC_BODY="func_body"; DEF_TIME="def_time"; CLASS_STMT="class_stmt"; MODULE_STMT="module_stmt"
    IMPORT_STMT="import_stmt"; ADDED_DEF="added_def"; REMOVED_DEF="removed_def"; ADDED_CLASS="added_class"
    TEST_FUNC="test_func"; TEST_MODULE_LEVEL="test_module_level"; FILE_LEVEL="file_level"

@dataclass(frozen=True, slots=True)
class RegionChange:
    path: str; file_kind: FileKind; kind: RegionKind
    container: str        # qualname of the enclosing scope ("" = module)
    name: str | None      # def/class/attribute name when known
    names_defined: frozenset[str]   # assignment targets changed in CLASS_STMT/MODULE_STMT/DEF_TIME
    old_lines: tuple[int, ...]; new_lines: tuple[int, ...]
    dynamic_flags: frozenset[str]   # {"exec","eval","setattr_dyn","getattr_dyn","globals","importlib",
                                    #  "sys_modules","metaclass","init_subclass","module_getattr"}

@dataclass(frozen=True, slots=True)
class NoopProof:          # T1 evidence (D-45)
    files: tuple[str, ...]; ast_equal: bool; bytecode_equal: bool; source_read_by_tests: bool

@dataclass(frozen=True, slots=True)
class ChangeAnalysis:
    commit_id: str; regions: tuple[RegionChange, ...]; file_kinds: dict[str, FileKind]
    noop: NoopProof | None; issues: tuple[Issue, ...]

@dataclass(frozen=True, slots=True)
class Reason:
    rule: str             # "R1".."R8", "ZERO", "UNMAPPED", "SLACK", "WIDEN_L1", ...
    tier: Literal["T2", "T3"]; key: str   # e.g. "sqlglot/parser.py::Parser._parse_x"

@dataclass(frozen=True, slots=True)
class WidenRequest:
    level: Literal["L1", "L2", "L3"]; cause: str; path: str | None

@dataclass(frozen=True, slots=True)
class ImpactEvidence:
    commit_id: str
    direct: dict[str, Bits]       # reason key -> tests (map index) — T2
    transitive: dict[str, Bits]   # reason key -> tests (map index) — T3
    widen: tuple[WidenRequest, ...]; issues: tuple[Issue, ...]

class Decision(Enum): EMPTY="empty"; SELECT="select"; WIDEN_L1="widen_l1"; WIDEN_L2="widen_l2"; RUN_ALL="run_all"

@dataclass(frozen=True, slots=True)
class Candidate:
    commit_id: str; numbers: frozenset[int]; reasons: dict[int, tuple[Reason, ...]]
    tier_max: Literal["T1", "T2", "T3", "T4"]; issues: tuple[Issue, ...]

@dataclass(frozen=True, slots=True)
class Selection:
    commit_id: str; decision: Decision; numbers: frozenset[int]
    fill_pool: tuple[int, ...]    # ordered optional extras for slack fill (never required)
    cause_codes: tuple[str, ...]

@dataclass(frozen=True, slots=True)
class Assignment:
    commit_id: str; workers: tuple[tuple[int, ...], ...]  # non-empty inner tuples only
    cost_ms: int; k: int; method: Literal["empty", "exact", "lpt", "runall_guard"]

@dataclass(frozen=True, slots=True)
class Diagnostic:
    code: str; commit_id: str | None; module: str; detail: str   # stderr only
```

## 1. Per-module contracts
Each block lists: responsibility · input · output · required data · dependencies · error behaviour · performance · acceptance.

### M1 — Input and environment validator (`env.py`)
```python
class FatalEnvError(Exception): code: str
@dataclass(frozen=True)
class Environment:
    catalog: TestCatalog; commits: tuple[CommitRef, ...]; mode: Literal["FULL", "DEGRADED_NO_MAPS", "DEGRADED_NO_SOURCE"]
    maps_dir: str; src_root: str; diagnostics: tuple[Diagnostic, ...]
def load_environment(data_dir: str = "/data", app_dir: str = "/app") -> Environment
def load_catalog(raw: bytes) -> TestCatalog            # raises FatalEnvError("E-ENV-TESTS")
def list_commits(commits_dir: str) -> tuple[CommitRef, ...]   # *.patch only, sorted by commit_id
def check_artifacts(maps_dir: str, src_root: str, catalog: TestCatalog) -> tuple[str, tuple[Diagnostic, ...]]
```
- **Input:** `/data/tests.json` (bytes), the `/data/commits/` listing, `/app/maps/MANIFEST.json` + files, `/app/sqlglot/`.
- **Output:** `Environment`. **Required data:** the SCORING.md input contract (08/03).
- **Dependencies:** `model`.
- **Errors:**
  - `tests.json` missing, unparseable, or without a `tests` list → `FatalEnvError`. M0 then exits 2 with nothing on stdout, because no valid line can name tests without the catalog.
  - A single malformed entry is excluded from the catalog and logged (`E-ENV-ENTRY`). It is never emitted.
  - A missing/corrupt map (sha256 ≠ MANIFEST) → mode `DEGRADED_NO_MAPS`.
  - A missing or altered source tree → mode `DEGRADED_NO_SOURCE`.
  - A share of catalog ids absent from the map index above the staleness threshold (UE-07) → `DEGRADED_NO_MAPS`.
- **Performance:** ≤ 20 ms for a 1,620-entry catalog. Map files are hashed, not decoded (≈1.7 MB raw).
- **Acceptance:** golden fixtures for each failure type; `skipped` ids never appear in `all_numbers`; duplicate `number` → fatal.

### M2 — Patch parser (`patchparse.py`)
```python
def parse(commit_id: str, data: bytes) -> ChangeSet          # never raises
def apply(pre: bytes, fc: FileChange) -> bytes                # raises ApplyError (caught by M3)
```
- **Input:** raw patch bytes (one unified diff against the pinned commit, SCORING.md).
- **Output:** `ChangeSet`. It handles:
  - `diff --git` headers, `---/+++`, `/dev/null`;
  - `rename from/to`, `similarity index`;
  - `new/deleted file mode`, `old/new mode`;
  - `GIT binary patch` / `Binary files … differ`;
  - `\ No newline at end of file`;
  - CRLF kept as bytes.
- **Errors:**
  - Unknown header lines become `Issue("P-UNKNOWN-HEADER")`.
  - Hunk counts that do not match the body become `Issue("P-MALFORMED-HUNK")`.
  - Empty patch → `ChangeSet(files=())` with `Issue("P-EMPTY")`; M7 treats this as T4.
  - Non-UTF-8 paths are kept as `surrogateescape` strings.
- **Apply rules:**
  - `apply` is strict: no fuzz.
  - Context lines must match the pre-image exactly, or `ApplyError` is raised.
  - Offsets are allowed only if every context line matches at the shifted position, and the shift is recorded.
- **Performance:** linear in the patch size; < 1 ms per typical patch (E-P8-2: read+split of all 30 samples ≈ 0 ms at 10 ms clock resolution).
- **Acceptance (X-13):** `apply` output is byte-equal to `git apply` on 100% of sample + corpus patches, and all synthetic edge cases are covered.

### M3 — Change intelligence (`change.py`)
```python
class SourceStore:                         # read-only pinned tree at /app/sqlglot
    def read_pre(self, path: str) -> bytes | None
def analyze(cs: ChangeSet, src: SourceStore, maps: "MapStore") -> ChangeAnalysis   # never raises
def noop_proof(pre: bytes, post: bytes, path: str, maps: "MapStore") -> NoopProof
```
- **Input:** `ChangeSet`, the pre-images, and span indexes (M4, for qualnames).
- **Output:** `ChangeAnalysis`, with regions per the 09 §2 mapping. Each hunk line maps to exactly one region. Pre and post coordinates are both mapped, so additions are located in the post tree.
- **Errors (each recorded as an `Issue`):**
  - Apply failure → `A-APPLY-FAIL`.
  - Syntax error in the post-image → `A-SYNTAX-POST`.
  - Syntax error in the pre-image → `A-SYNTAX-PRE` (impossible at eb11aec; it would indicate tree corruption).
  - A line outside any span → `A-UNRESOLVED-SPAN`. This should not happen, since every line belongs at least to the module.
  - Escalation to T4 or widening is decided by M7, not M3.
- **Performance:** ≤ 20 ms per commit on average. E-P8-2 measured 0.44 s CPU for all 30 sample commits, including two full parses, an `ast.dump` comparison and `compile` of every touched `.py`. M3 compiles only when the ASTs are equal.
- **Acceptance:** X-06 (0 false `[]` on the no-op stratum); region-classification unit tests per `RegionKind`; the E-P8-2 addendum case (AST-equal `.py` plus a fixture edit) must not yield T1.

### M4 — Dependency and graph store (`maps.py`)
```python
class MapStore:
    @staticmethod
    def open(maps_dir: str, catalog: TestCatalog) -> "MapStore"   # lazy; raises MapError
    def to_numbers(self, bits: Bits) -> frozenset[int]             # map index -> catalog number (D-09)
    def unmapped_numbers(self) -> frozenset[int]                   # catalog tests absent from the map
    # coverage graph
    def span_at(self, path: str, line: int, post: bool = False) -> "Span | None"
    def spans_in(self, path: str) -> tuple["Span", ...]
    def tests_for_span(self, span_id: int) -> Bits                # function-body lines only
    def tests_for_lines(self, path: str, lines: tuple[int, ...]) -> Bits
    def class_users(self, path: str, qualname: str, with_subclasses: bool = True) -> Bits
    def file_users(self, path: str) -> Bits                        # L1 level
    def package_users(self, prefix: str) -> Bits                   # L2 level
    def span_flags(self, span_id: int) -> frozenset[str]           # {"import_time_only","memoized","order_dependent"}
    # name / definition graph
    def readers_of(self, name: str) -> tuple[int, ...]             # span ids; empty if unknown name
    def is_hub(self, name: str) -> bool
    def def_successors(self, node: "DefKey") -> tuple["DefKey", ...]
    def subclasses(self, path: str, qualname: str) -> tuple[tuple[str, str], ...]
    def mro_bases_defining(self, path: str, cls: str, name: str) -> tuple[int, ...]   # span ids
    def registering_classes(self) -> frozenset[tuple[str, str]]    # classes whose metaclass registers subclasses
    # import graph
    def static_importers(self, module: str) -> tuple[str, ...]     # reverse edges, 1 hop
    def eager_closure(self) -> frozenset[str]                      # modules imported by `import sqlglot`
    def registry_paths(self) -> frozenset[str]
    # fixtures / tests
    def fixture_users(self, path: str) -> Bits
    def dir_listers(self, directory: str) -> Bits
    def source_readers(self, path: str) -> Bits                    # tests that open the .py as data
    def test_spans(self, test_path: str) -> tuple["TestSpan", ...]
    def test_subclass_users(self, test_path: str, cls: str) -> Bits
    def conftest_scope(self, directory: str) -> Bits
    # flags
    def flaky(self) -> Bits; def blind(self) -> Bits
```
- **Input:** the artifacts of 04 (schema v1).
- **Output:** query results as `Bits` or span ids. Translation to catalog numbers happens only in `to_numbers`, using a lookup table built once per batch.
- **Errors:**
  - A load failure raises `MapError` once at open; M1 has already chosen DEGRADED mode.
  - Queries on unknown keys return an empty result **plus** a `known(path) -> bool` predicate, so callers can tell "no tests" from "unknown". `readers_of` returns `()` for unknown names, and M5 treats an unknown changed file as T4.
- **Performance:**
  - Coverage table decode ≈ 0.01 s CPU (E-P8-1, sandbox).
  - Other artifacts decoded lazily per file on first access.
  - Queries are O(result) with dict lookups and int OR.
- **Acceptance:** query parity with the builder's in-memory structures on 1,000 random keys; `known()` is false for paths outside the pinned tree.

### M5 — Impact analysis (`impact.py`)
```python
def propagate(ca: ChangeAnalysis, maps: MapStore, limits: "ImpactLimits") -> ImpactEvidence   # never raises
@dataclass(frozen=True)
class ImpactLimits:
    max_def_nodes: int = 2000        # BFS node budget over the def-graph
    hub_reader_spans: int = 200      # names read by more spans are "hubs" (UE-03)
```
- **Input:** `ChangeAnalysis`, `MapStore`.
- **Output:** `ImpactEvidence`. `direct` holds the rules evaluated on the changed span itself (R1, R3, R4). `transitive` holds the rules that reach tests through other spans (R1b memoized, R2, R5, R6-lite). `widen` holds the R8 triggers and budget exhaustion.
- **Errors:**
  - BFS budget exceeded → `WidenRequest("L1", "I-BFS-BUDGET")`.
  - Unknown path → `WidenRequest("L3", "I-UNKNOWN-FILE")`.
  - Dynamic flags in a changed region → `WidenRequest("L1", "I-DYNAMIC")`, or `"L2"` if the region is module-level.
- **Performance:** ≤ 5 ms per commit at the default limits [HY, X-04].
- **Acceptance:** X-02 (0 held-out misses per rule stratum); every key in `direct`/`transitive` names a rule code.

### M6 — Test selection (`select.py`)
```python
def select(ie: ImpactEvidence, ca: ChangeAnalysis, catalog: TestCatalog, maps: MapStore) -> Candidate   # never raises
```
- **Operation:**
  1. OR all `Bits`.
  2. Translate to catalog numbers.
  3. Attach reasons (each test keeps the sorted tuple of every reason that selected it).
  4. Drop numbers not in the catalog (impossible by construction; guarded).
  5. Add `unmapped_numbers()` when the set is non-empty (D-60).
- `tier_max` = T2 if every reason is T2, else T3. It is T4 if `ca.issues` or `ie.widen` contains an L3 request, and T1 if `ca.noop` proves a no-op.
- **Deterministic:** the output depends only on its inputs. Iteration is over sorted keys; no `set` order reaches the output.
- **Acceptance:** an audit dump (`--explain` on stderr in dev builds only) reproduces the reason for every selected number; snapshot tests on the 30 samples.

### M7 — Risk and fallback (`risk.py`)
```python
@dataclass(frozen=True)
class Policy:
    widen_l1_dynamic: bool = True; zero_ms_fill: bool = True; slack_fill: bool = True
    xc_enabled: bool = False          # K22 only; D-43
def decide(c: Candidate, ca: ChangeAnalysis, ie: ImpactEvidence, catalog: TestCatalog,
           maps: MapStore, runall_cost_ms: int, policy: Policy) -> Selection   # never raises
```
- **Input:** `Candidate`, widen requests, issues, and the run-all cost (computed once by M8).
- **Output:** a `Selection` with a `Decision` and `cause_codes`.
- **Rules (13 §2):**
  - T1 → EMPTY.
  - T4 → RUN_ALL.
  - L1/L2 requests → widen.
  - If the widened set's packed cost ≥ the run-all cost → RUN_ALL (superset at ≤ cost).
  - `fill_pool` = the next widening level minus the selection, ordered by (level, reason proximity, number).
- **Acceptance:** the decision table in 13 §2 is implemented row by row, with one unit test per row; X-09 reports the T4 share per stratum.

### M8 — Worker scheduler (`pack.py`)
```python
def cost_ms(workers: tuple[tuple[int, ...], ...], ms_of: dict[int, int]) -> int
def schedule(numbers: frozenset[int], catalog: TestCatalog, fill_pool: tuple[int, ...] = (),
             zero_fill: bool = True, runall: "Assignment | None" = None) -> Assignment   # never raises on valid input
def runall_assignment(catalog: TestCatalog) -> Assignment
```
- **Algorithm (11):** k-sweep over 1..min(8, n) with lower-bound pruning. Exact branch-and-bound for n ≤ 12, LPT otherwise. Then zero-ms fill and slack fill. Finally the superset guard against `runall`.
- **Errors:** an empty `numbers` set → `Assignment(workers=(), cost_ms=0, method="empty")`. A number missing from `ms_of` is a programming error → `AssertionError`, caught by M0 → RUN_ALL line.
- **Performance:** O(8·n log n) per commit; the run-all packing is computed once per batch.
- **Acceptance (X-08):** equals brute force for n ≤ 10; cost(S) ≤ cost(ALL) always; byte-identical output across 5 runs.

### M9 — Output serializer (`emit.py`)
```python
def serialize(a: Assignment) -> bytes
# json.dumps({"commit": a.commit_id, "workers": [sorted(w) for w in a.workers]},
#            separators=(",", ":"), ensure_ascii=True, allow_nan=False).encode("ascii") + b"\n"
```
- **Rules:**
  - Exactly the keys `commit` and `workers`.
  - Python `int` only, never `bool`.
  - No empty inner lists and at most 8 workers.
  - Workers ordered by descending load, and numbers ascending within each worker.
  - No BOM.
- **Acceptance:** every reject code in SCORING.md (not_json, wrong_shape, unknown_commit, repeated_commit, unknown_test, repeated_test, too_many_workers, missing_commit, not_utf8) has a negative test, and `guard.check_line` rejects the corresponding malformed line.

### M10 — Internal validation and error control (`guard.py`)
```python
class GuardError(Exception): code: str
def check_line(line: bytes, catalog: TestCatalog, commit_ids: frozenset[str], seen: set[str]) -> None   # raises GuardError
def check_superset(sel: Selection, a: Assignment) -> None          # every required number placed exactly once
def fallback_line(commit_id: str, runall: Assignment) -> bytes      # precomputed packing, re-serialized
def diag(d: Diagnostic) -> None                                     # one line to stderr, never stdout
```
- **Errors:** if `check_line` fails for a computed line, M0 replaces it with `fallback_line`. If the fallback line itself fails (impossible unless the catalog is corrupt), M0 exits 3 with a diagnostic; it never prints an invalid line (13 §4).
- **Acceptance:** fault injection, where each stage is forced to raise or return garbage, yields a valid RUN_ALL line and a stderr code.

### M0 — Driver (`main.py`)
```python
def run(data_dir: str = "/data", app_dir: str = "/app") -> int:
    # env = load_environment(); runall = pack.runall_assignment(env.catalog)
    # for ref in env.commits:                      # sorted, each exactly once
    #     try: line = pipeline(ref, env, runall)   # M2..M9 + check_line
    #     except Exception as e: diag(...); line = fallback_line(ref.commit_id, runall)
    #     out.write(line)
    # out.flush(); return 0
```
- **Owns:** stdout (binary, with a single flush at the end plus a bounded buffer) and the per-commit error boundary.
- **Never** reads the clock to change a decision. The only exception is the wall-time safety valve in 13 §5 (UE-09).

## 2. Dependency check
| Module | Imports | Layer |
| --- | --- | --- |
| model | stdlib (`dataclasses`, `enum`, `typing`) | L0 |
| env, patchparse, maps, pack, emit | model + stdlib (`json`, `zlib`, `hashlib`, `struct`, `os`) | L1 |
| change, impact, select | model, patchparse/maps (+ `ast`) | L2 |
| risk | model, maps, pack | L3 |
| guard | model, pack, emit | L4 |
| main | all | L5 |

No module imports `main`, and nothing imports upward. Mechanical check: X-14 (CI).
