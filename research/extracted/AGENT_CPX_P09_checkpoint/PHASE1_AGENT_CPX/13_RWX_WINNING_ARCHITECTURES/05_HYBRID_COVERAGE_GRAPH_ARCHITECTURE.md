# 05 — Architecture D: Hybrid Coverage + Static Rules (P05 "C3", refined in P07) (P07 v1.0)

## 1. Idea (AH)
The dynamic backbone is a per-test baseline coverage map (which lines each test executed on the pinned revision). Static rules close each documented blind spot of coverage. A changed line selects every test that executed it. Changes the map cannot see go through rules R1–R8. Anything unclassifiable goes to fallback.

## 2. Precomputed artefacts (built in the build stage: 4 cores, 8 GB, 10 min; or committed, reproducible, A1)
| Artefact | How produced | Keyed by | Compliance |
| --- | --- | --- | --- |
| M_line | coverage per test ID with `dynamic_context = test_function`; subprocess + ProcessPool coverage enabled | (file, line) → test bitset | A1: code location, not patch |
| M_once | **two passes** (normal order + one shuffled order), council economics idea. Lines executed only by the first test that triggers a lazy import/cache fill, called "once-lines", are attributed to *all tests that need that module*, not to whoever ran first | (file, line) → flag | A1 |
| M_module_users | tests whose run imported module X (import hook) | module → bitset | A1 |
| M_open | tests that opened / listed a path (`open`, `os.listdir`, `Path.read_text` audited via `sys.addaudithook` "open" event) | path → bitset | A1 |
| M_dialect | dialect name → module, plus the class hierarchy (from `MODULE_BY_ATTRIBUTE` and the metaclass registry) | dialect → module | A4 |
| Span index | AST spans of every def/class/class-body statement in the base revision | (file, line range) → element | A4 |
| Durations | from `/data/tests.json` at runtime (authoritative); the build copy is only for validation | test number → s | — |

Measured precedent (VF, P05 E-P5-4): 53,579 covered source lines × 1,615 contexts. cov.db was 7.4 MB. A coverage run took 219 s in the sandbox (≈103 s plain). A random covered line selects 2.89% of tests on average, and 28.7% of covered lines are attributed to no test.

## 3. Runtime selection rules
For each changed hunk on the base side, map old line ranges to elements via the span index.
- **R1 — function/method body line changed.** Select M_line[file, lines] ∪ M_line over the *whole* enclosing function. Whole-function is used because a changed line may be newly reachable, so tests reaching the function entry are included.
- **R2 — class-body or module-level statement changed** (tables, constants, decorators, base lists). These lines run at import and are attributed to no test (E-P5-4). Select M_module_users[module] **intersected with** tests that executed any function reading that name. The read set comes from bytecode `co_names` of covered functions (the SharedVariable idea from B12). If the name is accessed dynamically, use M_module_users[module] alone.
  - Samples: 5/30 commits touch class bodies, and 2 of those break (E-P7-2).
- **R3 — fixture or non-Python data file changed.** Select M_open[path] (exact path or its directory listing). On the samples, all 10 non-Python-only commits break (E-P7-2), so this rule's recall is safety-critical.
- **R4 — tests/ file changed.** A test file's own tests: select the edited test functions (span index over tests/). `conftest.py`/helpers: users via M_module_users.
- **R5 — added def/class or override (NameRTS-derived).** Select the tests that executed the overridden base method (MRO lookup in the span index) and the tests of the enclosing class/module.
- **R6 — import/registry edit** (`dialects/__init__.py`, `MODULE_BY_ATTRIBUTE`). Select M_module_users of affected modules; if the registry itself changed → RUN_ALL.
- **R7 — no-op check (T1).** If every changed Python file is AST-identical (and, in the target image, bytecode-identical including `co_consts`), and no other file changed, and no test opens that `.py` as data (M_open; `tests/test_typing.py` reads `sqlglot/typing/*.py` source, VF), emit `[]`. The track page states that comment-only changes are "not promised to be harmless" (VF).
- **R8 — anything else** (new file, delete, rename, binary, `setup.py`/`pyproject`, patch apply failure, syntax error) → FALLBACK.

## 4. Data structures and complexity
- Bitsets of 1620 bits = 203 bytes each. A lookup is O(changed lines) bitset ORs. The union is O(1620/64) words per line.
- Map storage (TI, to measure in X-04): the unique line bitsets were 25,988 rows in E-P5-4; ≈ 5 MB raw, much less once deduplicated and compressed.
- Selector CPU target: < 50 ms per commit including the map load. Avoid importing sqlglot at runtime (the import costs 0.121 s CPU, E-P7-3).

## 5. Training / calibration / precomputed / runtime
- Training: none.
- Calibration: none in D itself (E adds global thresholds).
- Runtime info: patch, `tests.json`, shipped maps.

## 6. Correctness assumptions (relative-safety argument, TI derived from B02 RR)
If (a) tests are deterministic, (b) the maps record every line each test executes, including subprocesses, and (c) every changed element is either covered or handled by R2–R8, then any test whose behaviour can change executes a changed element and is selected.
- (a) is false for R-38 (`test_generator_memory`, tracemalloc).
- (b) needs coverage in ProcessPool workers (`test_executor.py:176`, `test_optimizer.py:111`) and in `subprocess.run(["python", "-c", …])` (`tests/dialects/test_dialect.py:237`) (VF).
- (c) is a design claim to be tested (X-02).

## 7. Failure modes
| Failure | Effect | Mitigation |
| --- | --- | --- |
| Once-line misattribution (cache filled by the first test) | miss | two-pass shuffled coverage → M_once |
| New code path enabled by the edit, not in the baseline | R1 whole-function rule covers callers; truly new branches in uncovered functions → tests of callers (R5) | X-02 synthetic mutations |
| Heavy test covers a hot line (`test_max_nodes` 28.8 s; parse paths) | precision loss up to +28.8 s on that commit | E tier pricing + arc-level map for heavy tests only (file 14 N-2) |
| Interpreter mismatch | wrong lines | build inside the target image |
| Flaky test labelled failing | unavoidable miss | measure flakiness rates at build (repeat runs) and emit known-flaky cheap tests when their module is touched (R-38) |

## 8. Relevance to the score
- D answers breaking commits close to the oracle when no heavy test covers the changed lines. It still pays 2 s + load on harmless code edits (9/16 code samples were harmless, E-P7-2) because coverage cannot see harmlessness.
- That gap is what H targets.

## 9. Generalization risk
Moderate and *measurable*. Coverage is behaviour of the base revision, so it is change-kind agnostic for edits inside covered code. The risk concentrates in R2/R3/R5/R8, which X-02 stratifies.

## 10. Fallback behaviour
FALLBACK = A's file-level closure if the changed paths are all known modules; otherwise RUN_ALL (36.817 s at k = 4). Fallback when *uncertain* costs ≤ 36.8 s and is preferred to a 300 s risk whenever P(miss) > (36.8 − c)/300 ≈ 5.6–11.6% (E-P7-4, exact).
