# Layer B — Final Runtime Engine (Modules 1–10)

## Module 1 — Input & Environment Validator (`M1`)
- **Responsibilities:** Load `/data/tests.json`; discover and sort `/data/commits/*.patch`; verify `/app/meta/meta_manifest.json` SHA-256s; reconcile `tests.json` test IDs/paths with Layer A `test_index`; check `/tmp` free space (`<= 64 MB` budget).
- **Failure Behavior:** Missing/corrupt `tests.json` raises fatal `RuntimeEnvironmentError` (cannot produce valid test IDs). Corrupt/missing optional metadata (`name_graph.json` or `cov_bitsets.bin`) logs a `stderr` warning and degrades `M4`/`M7` to conservative Tier 3/4 fallback rather than crashing.

## Module 2 — Patch Parser (`M2`)
- **Responsibilities:** Stream-parse unified diffs (`--- a/...`, `+++ b/...`, `@@ -l,s +l,s @@`), extract added/removed line numbers, detect file adds/deletes/renames (`rename from`/`rename to`), and map modified line spans to `symbol_spans.json`.
- **Malformed/Unfamiliar Patches:** Binary diffs (`GIT binary patch`), missing hunk headers, or unparseable syntax trigger `ParseQuality.DEGRADED` on that file, forcing `M7` to treat the file as Tier 3/4 uncertain instead of dropping it.

## Module 3 — Change Intelligence Engine (`M3`)
- **Responsibilities:** Classify each changed file/hunk into `EditKind`: `TEST_FILE`, `CODE_SYMBOL`, `MODULE_TOP_LEVEL`, `IMPORT_CHANGE`, `CONFTEST_FIXTURE`, `COMMENT_DOCSTRING`, `CONFIG_OR_DATA`, `DYNAMIC_META` (`__init__.py`, `__getattr__`, metaclasses), or `UNKNOWN`.
- **Pure Comment/Docstring Check:** Compares normalized AST/token stream of old vs new hunk lines when possible; flags `COMMENT_DOCSTRING` only when executable tokens are provably unchanged.

## Module 4 — Dependency & Graph Engine (`M4`)
- **Responsibilities:** Maintains in-memory File, Module, Symbol, Name (`co_names`), Coverage (test-body + collection), and Fixture graphs using dense integer IDs, CSR lists, and Python `int` bitmasks.

## Module 5 — Impact Analysis Engine (`M5`)
- **Responsibilities:** Distinguishes **Direct Impact** (edited test file, or test-body coverage bitset hit on modified lines) from **Transitive Impact** (NameRTS `Visible[t]` reachability over `name_graph` + context pruning + import/fixture closure). Combines evidence via bitwise OR across permitted signals.

## Module 6 — Test Selection Engine (`M6`)
- **Responsibilities:** Converts final candidate bitset into a deterministic, sorted list of valid `test_id`s present in `tests.json`; deduplicates; attaches bitmask `SelectionReason` for auditability.

## Module 7 — Risk & Fallback Engine (`M7`)
- **Responsibilities:** Applies the **4-Tier Uncertainty Guard**:
  - **Tier 0:** Empty/no-op patch -> `[]` (`0` workers).
  - **Tier 1:** Provably pure comment/docstring edit -> `doc_reader_tests` only (or `[]` if none); if any ambiguity, escalate to Tier 2.
  - **Tier 2 (Normal):** Union of Direct Coverage hits + NameRTS pruned closure + direct test-file edits.
  - **Tier 3 (Elevated Uncertainty):** Unresolved symbol, dynamic import, or module top-level edit -> expand to full reverse-import closure + collection-time coverage.
  - **Tier 4 (Full-Suite Fallback):** Corrupt patch, `conftest.py`/core `__init__.py`/metaclass/pyproject edit, or missing metadata -> select all tests in `tests.json`.
- **Economic Justification:** One missed failing test adds `+300.0 s`, whereas running the entire baseline suite takes `~1614.1 s` across 3 workers (`VERIFIED`). Selecting `all` on rare ambiguous commits (`<5%`) is strictly dominant over risking a `+300.0 s` penalty.

## Module 8 — Worker Scheduler (`M8`)
- **Responsibilities:** For `len(selected_tests) == 0`, returns `[]`. Otherwise sweeps $k \in [1..\min(8, |T|)]$ using Graham LPT (`O(n log n)`) + bounded 1-Swap local search, minimizing $L_{\max}(k) + 2k + \hat{c}(k)$.

## Module 9 — Output Serializer (`M9`)
- **Responsibilities:** Emits exactly 1 UTF-8 JSON line per commit to `stdout`: `{"commit": "<id>", "workers": [[...], ...]}`. Strips empty workers, enforces `len(workers) <= 8`, verifies zero duplicate/unknown test IDs, enforces `stdout <= 2 MB`, and routes all logs to `stderr`.

## Module 10 — Internal Validation & Error Control (`M10`)
- **Responsibilities:** Validates inter-module DTO invariants (`CommitContext`, `SelectedTests`, `WorkerAssignments`). On any unexpected per-commit exception, logs traceback to `stderr` and falls back to Tier 4 (all tests scheduled via LPT) so a single edge-case commit never aborts the batch or emits invalid JSON.
