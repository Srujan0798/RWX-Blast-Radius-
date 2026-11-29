# 10 — Unresolved Questions (no permissive interpretation assumed)

| ID | Question | Why it matters | Conservative working assumption | How to resolve |
| --- | --- | --- | --- | --- |
| U-01 | Are the practice/final `tests.json` identical to the sample one? | maps are keyed by test id; numbering may differ | always read the mounted file; key maps by test **id**, translate to numbers at run time | compare ids at run time; log mismatches to stderr |
| U-02 | Timeout value and method used for labelling | slowdowns can be failures | treat performance-sensitive edits (loops, recursion, `max_nodes`, tokenizer) as able to break heavy tests | ask organisers; or infer from the sample if any test is labelled failing without an assertion change (P09) |
| U-03 | Duplicate JSON keys in a line | rule 2 "exactly two keys" | never emit them | not needed |
| U-04 | Does a mypy/mypyc run happen in any labelled test (test_sqlglotc)? | type-comment or annotation edits could fail them | treat edits to annotations as code edits | read test_sqlglotc.py in P09 |
| U-05 | Are pre-computed mutation-result tables ("operator × location → tests") a "table from a kind of edit"? | determines whether a large class of techniques is legal | **treat as prohibited** (06 P4) | ask organisers in writing before using; otherwise never ship |
| U-06 | Is a shipped ML model trained on (patch, failing) pairs allowed? | same | **treat as prohibited** (06 P5) | same |
| U-07 | Practice batch size | the 40-commit figure is derived from the baseline (40 × 40.349 ≈ 1614), not stated | ≈ 40 (INFERENCE) | the status of one practice run shows simulated seconds; the starter's total confirms it |
| U-08 | Practice/final change-kind mix and share of break-nothing commits | the payoff of "empty" answers | sample: 12/30 break nothing; do not assume it carries over | — |
| U-09 | Are edits to `tests/*.py`, `conftest`, `setup.py`, `pyproject.toml` possible in the final? | import/collection failures across files | yes, possible ("kinds of change not in practice") | — |
| U-10 | How CPU is measured for very short runs (cgroup accounting granularity) | sub-second CPU differences inside the 1 s tie band | keep CPU minimal anyway | — |
| U-11 | Is the 1 s final tie band applied before or after the top-5 rescoring? | timing strategy | the text implies after ("that middle total replaces their first score", then ties) | ask organisers |
| U-12 | Does the submission limit change? "We raise the limit if the queue stays short." | iteration budget | assume 1/hour | watch the track page |
| U-13 | Team eligibility (current student, school email, ≤ 2 members) | fatal if unmet | the user must confirm | user |

## Technical questions for Phase 2 (P03 onwards)
1. What is the exact recall of each map type (line coverage, import graph, fixture map, class/module-level expansion) per change kind, on a synthetic corpus labelled in the official environment?
2. What is the cheapest sound handling of import-breaking edits (deletions, renames, syntax errors)? Is a test-file → imported-module closure enough?
3. Can a static "dialect inheritance + TRANSFORMS/Generator dispatch" map close the attribute-read blind spot that line coverage has (IR-010 root cause: dict/attribute reads produce no line events)?
4. How should `ProcessPoolExecutor(spawn)` code paths (test_optimizer) be covered: in-process coverage at build time vs `coverage` subprocess support (`COVERAGE_PROCESS_START`)?
5. Which tests are timing-sensitive (test_max_nodes, test_generator_memory, test_execute_tpcds) and what edits can make them time out?
6. What is the best planner for "fill to max load": exact DP/ILP for small sets vs LPT plus greedy insurance fill, given CPU cost?
7. What is the measured CPU of the whole selector in the official image (python:3.13-slim, amd64) over 40 and 60 commits?
8. When is a runtime dynamic check (apply the patch in /tmp, import the module, run a few cheap tests) worth its CPU, and how does it interact with the 3-min / 4.5-min limits?
9. Is there any test whose outcome depends on run order, on xdist or on the environment (flaky), such that labels could be noisy?
