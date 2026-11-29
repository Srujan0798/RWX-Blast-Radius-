# 02 — INPUT/OUTPUT CONTRACT TEST PLAN (VALIDATION STAGE B)

PROTOCOL: P09 | STAGE: B — Output and contract correctness | OWNER: AG-7 (validator M1)
STATUS: PLANNED. Goal: the program honors the EXACT official contract under every
stress we can construct, and never loses a run to a formatting artifact. One invalid
run voids all 3 official runs (SCORING.md), so contract correctness is a survival
property, not a nicety.

---

## 1. Contract sources (VERIFIED FACT)

- Input: /data/tests.json ({"tests": [...], "skipped": [...]}); /data/commits/<id>.patch.
- Output: stdout, one JSON object per line, UTF-8, ≤ 2 MB total, logs to stderr only.
- Rejection ladder: 8 per-line rules in fixed order + missing_commit + not_utf8
  (full spec in 01_ §4; E-30 enforces parity).

## 2. Input-validation battery (E-27)

| Case | Construct | Expected system behavior | Acceptance criterion | Fallback if analysis fails |
| --- | --- | --- | --- | --- |
| I-01 | Missing commit patch (dangling reference) | cannot occur in official data (commits ARE the patch files); validator ignores dangling refs | no crash; commit answered only if patch file exists | per-commit SUITE plan |
| I-02 | Empty patch (0 bytes) | treat as no-op change → minimal legal plan, audit reason logged | valid line emitted; plan is conservative-minimal per D-048 | L1 file set empty → risk-tier decision, never silence |
| I-03 | Malformed unified diff (truncated hunk, bad header, non-UTF8 bytes) | parser returns structured error → M7 uncertainty path | valid line; conservative plan; stderr reason; no stdout pollution | widen to file-level/module/SUITE ladder |
| I-04 | Unexpected file paths (absolute, ../, drive letters, weird unicode) | path normalization; unmatched paths → conservative handling | no crash; no test skipped on the basis of an unmatched path | treat unknown file as touching everything it could |
| I-05 | Multiple changed files in one patch | per-file analysis, union of impacts | plan covers union; audit lists files | union superset ladder |
| I-06 | File addition (new module + new tests) | new-test association via L2b reverse index; unknown module → conservative | any new test plausibly affected is included | include module-level candidates |
| I-07 | File deletion | deleted module's importers flagged | importers' tests included | importer closure via import graph |
| I-08 | Renames (git diffrename from/to) | parse rename headers; treat as delete+add | both sides analyzed | conservative union |
| I-09 | Binary/unsupported changes | no AST; risk-tier trigger fires | conservative plan with trigger reason | fixture/global tier or SUITE |

## 3. Test-metadata battery (E-28)

| Case | Construct | Expected behavior | Acceptance |
| --- | --- | --- | --- |
| M-01 | Valid identifiers (full pytest node ids) | used verbatim as numbers via tests.json mapping | number mapping is the ONLY identifier channel |
| M-02 | Duplicate test ids in metadata | first wins; warning to stderr | deterministic resolution; no stdout change across runs |
| M-03 | Missing duration value | treat as 0 ms for cost; do NOT treat as skippable | plan validity unaffected |
| M-04 | Invalid durations (negative, NaN string, > batch wall) | sanitize: negative→0; unparsable→0 + audit; huge→warn | scheduling never hangs on a single entry |
| M-05 | Large test lists (2,000+ entries; 20,000-entry stress) | linear-time ingestion; no quadratic blowup | ingest < 0.5 s at 20k synthetic entries |
| M-06 | Empty test suite ({"tests": []}) | every plan collapses to empty workers → cost 0 lines | valid output; zero-cost plan |
| M-07 | Missing metadata file | fail-safe: per-commit SUITE-equivalent numbers from any readable source; else empty-plan audit | stderr reason; run completes |
| M-08 | "skipped" semantics | skipped tests: no number, cannot fail, never emitted | skipped ids never appear in any workers list |

## 4. Output-validation battery (E-29)

| Rule | Check | Acceptance criterion |
| --- | --- | --- |
| O-01 | Exactly one line per commit (missing_commit avoided) | count(stdout lines) == count(patch files) on every battery run |
| O-02 | Correct JSON (strict; no NaN/Infinity) | json.loads strict per line; BOM absent |
| O-03 | Exact field names/shapes: {"commit": str, "workers": [[int,...],...]} | schema validator; keys exactly {commit, workers} |
| O-04 | Correct commit identifiers (file stem) | set equality with patch stems |
| O-05 | Valid test numbers (exist in tests.json; skipped ids absent) | all numbers ∈ numbered set |
| O-06 | ≤ 8 workers AFTER empty-worker drop | validator drops empties then counts ≤ 8 |
| O-07 | No empty workers counted; empties permitted but pointless | emitted plans contain no empty inner lists (self-imposed stricter than official) |
| O-08 | Duplicate prevention (within worker, across workers, across lines) | uniqueness checker on numbers per line; commits unique across lines |
| O-09 | Any order allowed — but we FIX one | commit lines sorted deterministically; tests sorted ascending within workers (feeds Stage J) |
| O-10 | stdout size ≤ 2 MB; no diagnostics on stdout | byte counter + stderr-only logging assertion; worst-case synthetic batch ≤ 0.5 MB (D-046 allocation) |
| O-11 | UTF-8 purity | decode check; no BOM; no surrogate escapes |

## 5. Execution-robustness battery (E-31)

| Case | Injection | Expected behavior | Acceptance |
| --- | --- | --- | --- |
| R-01 | SIGTERM / process termination mid-batch | nothing partial on stdout (buffered, flushed once) | killed run leaves no half-line |
| R-02 | Timeout approaching (wall budget) | deadline watchdog: emit remaining commits with safe plans before kill | batch always completes valid output within wall cap (E-83 timing) |
| R-03 | Missing artifact file (corrupt/truncated A1..A8) | defensive-mode fallback per DS register integrity checks | stderr reason; plan degrades along D-048 ladder; output still valid |
| R-04 | Memory pressure (4 GB cap; RSS watchdog) | streaming structures; no load-everything path | peak RSS ≤ 200 MB (budget D-046) on stress corpus |
| R-05 | Corrupt metadata (tests.json invalid JSON) | fail-safe plan from patch names alone or SUITE | run completes; audit reason |
| R-06 | Unexpected exception anywhere in M2..M9 | M10 guard catches → per-commit SUITE plan + stderr trace; internal-error counter (never silent) | chaos fixtures F1–F11 all produce valid output |
| R-07 | /tmp exhaustion (64 MB tmpfs) | no /tmp dependency in steady state; spills rejected at design level | run with /tmp filled to 63 MB still succeeds |
| R-08 | Read-only filesystem violations attempted | program never writes outside /tmp; none needed | strace-level check in CI (no write syscalls outside tmpfs) |
| R-09 | 256-process cap | single process design (D-043) | process count ≤ 2 at all times |

## 6. Batch-scale and edge-batch batteries (E-32/E-33)

- E-32: 60-commit synthetic batch (sample-shaped + stress kinds per E-17 corpus):
  every line valid; wall ≤ 4.5 min with ≥ 20% margin; stdout ≤ 0.5 MB; zero
  missing_commit. This is the P08 E-19 dry run absorbed into Stage B evidence.
- E-33: empty batch (no patches) → zero lines, exit 0, valid stdout ("" is legal:
  "Empty stdout has no lines"). Single-commit batch → one line. 1,000-commit stress
  (beyond official 1.5× scale) → no degradation beyond linear.

## 7. Rejection-rule parity (E-30) — the run-killer drill

Build the negative-output corpus: for EACH official rule, ≥ 10 violating outputs
(including order-sensitivity cases where a line breaks multiple rules — our validator
must name the SAME first rule as kit score.py). Acceptance: 100% code+line agreement
with kit score.py on the corpus. A single disagreement means our mental model of the
ladder is wrong somewhere — P0 BLOCKER.

## 8. Idempotence (E-34)

Same /data mount → byte-identical stdout across ≥ 3 invocations and across process
restarts (no RNG, no dict-order dependence, no time-based logic; hashes keyed only by
input bytes). Feeds Stage J directly.

## 9. Stage B ledger (all PLANNED)

| ID | Category | Hypothesis | Acceptance | Failure condition | Compliance check |
| --- | --- | --- | --- | --- | --- |
| E-27 | Input validation | all I-01..I-09 handled legally | 9/9 cases produce valid output + documented fallback | any invalid output or crash | no patch→failure mapping used anywhere |
| E-28 | Metadata | all M-01..M-08 handled | 8/8 valid; skipped never emitted | any skipped id emitted | metadata use mirrors official semantics only |
| E-29 | Output contract | O-01..O-11 hold on every battery run | 11/11 checks pass on all runs | any violation | stdout contains ONLY answer lines |
| E-30 | Rejection parity | validator == kit score.py | 100% agreement on ≥ 80-case negative corpus | any disagreement | parity corpus synthetic; no official answers |
| E-31 | Robustness | R-01..R-09 degrade legally | 9/9 valid output under injection | any voided run | fallback ladder D-048 exercised, not bypassed |
| E-32 | Batch scale | 60-commit batch fits limits | wall ≤ 3.6 min practice margin; stdout ≤ 0.5 MB | breach → budget review (D-046) | limits are the official 3/4.5-min and 2 MB caps |
| E-33 | Edge batches | empty/single/1000-commit batches valid | 3/3 valid | any invalid | empty stdout semantics per SCORING.md |
| E-34 | Idempotence | byte-identical reruns | 3/3 identical digests | any diff → determinism bug (links E-94) | no nondeterministic constructs permitted |

STATUS: Stage B PLANNED. These batteries are the GATE 2 evidence set (12_).
