# Architecture G — Incremental Conservative Hybrid (Preferred Hypothesis)

## Layer 0 — Immutable build-time baseline index

Create only artifacts allowed by the official rules: test inventory indexes; permitted coverage map; import map; fixture map; source-file and Python AST element index; static name definition/use graph if judged compliant. Store integer IDs, sorted postings, compact adjacency arrays and versioned metadata. Keep a manifest of pinned source commit, interpreter/parser versions and artifact checksums.

Do not include patch-to-failing-test mappings, edit-kind answer tables, or hidden sample answers. The permission of per-test accessed-name / critical-function invocation metadata remains unresolved; leave it out unless organizers expressly approve.

## Layer 1 — Patch normalizer

Parse unified diff deterministically. Extract path changes, old/new ranges, additions/deletions, mode/rename metadata and hunk parse status. Any unsupported syntax yields uncertainty, not an empty change set.

## Layer 2 — Change-to-element mapping

Map old and new hunk spans to baseline module/class/function elements. A new element is associated with its enclosing module/class; a removed/renamed element maps through old span and path metadata. Multiple possible mappings are all retained. Failure to map triggers widening.

## Layer 3 — Evidence expansion

Compute:
- `S_cov`: tests whose permitted baseline coverage intersects changed old lines/elements.
- `S_name`: tests that can reach modified elements through conservative name graph.
- `S_import`: tests/files reachable through explicit baseline import relationships.
- `S_fixture`: tests related to touched fixtures/conftest/config.
- `S_file`: coarse affected-file mapping.

`S0 = S_cov ∪ S_name ∪ S_import ∪ S_fixture ∪ S_file`.

## Layer 4 — Uncertainty controller

Apply E's T1–T4 rules. For T3, widen to the package/module or other documented bound; for T4, select full suite. Never allow a lower-confidence graph channel to subtract a test from S0.

## Layer 5 — Test set validator

Resolve all selected tests to actual `tests.json` integer IDs; deduplicate; reject unknown IDs; preserve deterministic sorted order. The sample failure labels are only used by the evaluator to measure misses; never feed them into lookup tables shipped in the image.

## Layer 6 — Scheduler

Apply F's deterministic LPT/sweep policy to the fixed selected set. These are virtual worker lists only; do not spawn test runners. Choose k based on exact simulated objective and measured selector CPU, respecting eight workers.

## Layer 7 — Output validator

One JSON object per commit; exactly `commit` and `workers`; UTF-8; valid test numbers; no duplicates across workers; max eight nonempty workers; every commit emitted exactly once; no diagnostics on stdout.

## Activation strategy

Build G incrementally. First establish A. Then add D's evidence union. Then E's fallback. Then F. Add C's name graph only if its ablation improves the score without sample misses and with acceptable resource use. If a component fails to help, remove it. The architecture should become smaller, not larger, when evidence says so.
