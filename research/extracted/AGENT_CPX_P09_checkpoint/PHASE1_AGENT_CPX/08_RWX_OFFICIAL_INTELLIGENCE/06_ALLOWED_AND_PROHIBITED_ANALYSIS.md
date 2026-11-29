# 06 — Allowed and Prohibited Analysis (compliance boundary)

Rule text (CROSS-VERIFIED, S-002 + S-004):
> "No answers worked out ahead of time and looked up by patch: no table from a patch, or from a kind of edit, to the tests it breaks. Maps built from the pinned commit (coverage, imports, fixtures) are allowed. Top entries are read."

Plus: "Running sqlglot's tests while you decide is allowed, and you pay for the time" (S-004); "you may be asked to explain yours" (S-002); "Any language, any libraries, and any amount of AI are allowed" (S-002).

## 6.1 Reading of the rule
The prohibition covers two lookup keys:
1. **A patch** (its hash, content, file name, commit id, or any fingerprint) → tests.
2. **A kind of edit** (a category of change, e.g. "comment", "fixture edit to X", "changes a generator TRANSFORMS entry") → tests.

The permission covers maps whose **domain is the pinned code base**: code location / import / fixture → tests, built from `eb11aec`.
**INFERENCE:** the test is the direction of knowledge. A map from *code at eb11aec* to tests is allowed. A map from *changes* to tests that someone worked out ahead of time is not, whether the answers came from labels, from the organisers' sample, or from our own mutation runs.

## 6.2 Classification table

| # | Technique | Verdict | Reason |
| --- | --- | --- | --- |
| A1 | Line/branch coverage map (line → tests) from running the suite at eb11aec | **ALLOWED** | named example "coverage" |
| A2 | Import graph (module → test files that import it, transitively) | **ALLOWED** | named example "imports" |
| A3 | Fixture-consumer map (fixture file → tests that read it) | **ALLOWED** | named example "fixtures" |
| A4 | Static analysis of the pinned code: call graph, class hierarchy, dialect registry, `TRANSFORMS` dict entries → tests | ALLOWED (INFERENCE) | a map built from the pinned commit; same nature as A1–A3 |
| A5 | Parsing the patch at run time and joining it against A1–A4 | **ALLOWED** | this is the intended solution shape |
| A6 | Running sqlglot's tests at run time (apply the patch in /tmp, run candidates) | **ALLOWED, charged CPU** | explicit sentence in S-004 |
| A7 | Ranking/priority features computed from the code map (distance, fan-in, test duration) with hand-set or globally tuned weights | ALLOWED (INFERENCE) | the keys are code locations, not patches or edit kinds; the global constants are not answers |
| P1 | Table keyed by patch hash/id/content → failing tests | **PROHIBITED** | literal rule |
| P2 | Memorising the 30 sample answers (or practice feedback) by commit | **PROHIBITED** | P1 for those patches; also useless on unseen commits |
| P3 | Table "kind of edit → tests", e.g. "comment edit → none", "fixture `optimizer/qualify_columns.sql` edit → test_qualify_columns" learned from labels | **PROHIBITED** | literal "from a kind of edit"; even if correct |
| P4 | Mutation-testing table built ahead of time: (mutation operator × location) → tests it breaks | **UNRESOLVED, treat as PROHIBITED** | it is "answers worked out ahead of time" keyed by a kind of edit at a location; the allowed list says coverage/imports/fixtures, not mutation results |
| P5 | ML model trained on labelled (patch → failing tests) pairs, shipped as weights | **UNRESOLVED, treat as PROHIBITED for the shipped product** | a learned model is a compressed table from edits to tests; "Top entries are read" means it would be judged by humans |
| G1 | Using the sample or practice data to choose global thresholds (e.g. "include a test if coverage distance ≤ k") and to evaluate | ALLOWED (INFERENCE), document it | thresholds are not tests; this is ordinary validation, but keep the number of free parameters small and auditable |
| G2 | Hand-written rules from reading sqlglot code (e.g. "a change to `Dialect` base class → all dialect tests") | ALLOWED (INFERENCE) | derived from the pinned code structure, not from labels; must be explainable by code reading |
| G3 | Special-casing the heavy tests by code structure (e.g. `test_max_nodes` exercises the parser's node limits) | ALLOWED (INFERENCE) | code-map knowledge |

## 6.3 Auditability requirements (INFERENCE from "Top entries are read" and "you may be asked to explain yours")
1. Every map file in the repo states how it was built (command, sqlglot commit, tool versions) and can be rebuilt by a script in the repo.
2. No file contains commit ids, patch hashes or literal sample-patch contents.
3. A `COMPLIANCE.md` lists the techniques used against this table.
4. The README names reused code (homepage rule RQ-36) and has an MIT LICENSE.
5. The selector's decision for any commit can be reproduced from (patch, tests.json, maps) alone. That is enough to explain any single selection to a reviewer.

## 6.4 Correction to my own pre-P01 blueprint (independence check)
The pre-P01 blueprint (`blast-radius-blueprint/BLUEPRINT.md`, line 246) says: "Fit priors p_i from corpus outcomes per (edit kind, coverage distance), not per patch." Line 125 adds priors "from coverage distance, test file, edit type". Under 6.2-P3/P4 that is at least UNRESOLVED and plausibly prohibited. **Decision D-08:** the corpus is used only for evaluation and for tuning a handful of global numeric thresholds (G1). No edit-kind-keyed table or trained model ships. Recorded as **REJECTED** for the shipped product.
