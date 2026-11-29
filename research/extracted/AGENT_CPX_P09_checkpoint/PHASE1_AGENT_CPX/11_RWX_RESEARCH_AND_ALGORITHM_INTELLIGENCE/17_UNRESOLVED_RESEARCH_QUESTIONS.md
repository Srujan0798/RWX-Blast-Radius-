# 17 — Unresolved Research Questions (P05 v1.0)

| ID | Question | Why unresolved | How to resolve | Blocking? |
| --- | --- | --- | --- | --- |
| U-P5-01 | Is there peer-reviewed Python RTS evidence beyond B12 (500 commits) and B14? | my search covered arXiv, ACM/IEEE metadata, GitHub and PyPI; a systematic search was not run | targeted DBLP/Scholar search in Phase 2 if time allows | no |
| U-P5-02 | Final ISSTA 2026 proceedings DOI and camera-ready differences for NameRTS | only arXiv v1 and the author PDF were seen | check the ACM DL after publication | no |
| U-P5-03 | Do NameRTS's results transfer to sqlglot? | different projects; sqlglot import inflation 27.7% vs 83.27% | E-P5-Q1/Q2 | no (C3 does not depend on it) |
| U-P5-04 | Exact cost of build-time attribute-read tracing (TX-04) | not measured | E-P5-Q4 | yes for TX-04 |
| U-P5-05 | Full content of B22 (LRTS) beyond the abstract | full text not retrieved | read the thesis/PDF if TCP is ever reconsidered | no (ordering is irrelevant to the score) |
| U-P5-06 | Data licence of the NameRTS dataset/GT | not stated in the repo | ask the authors, or treat it as Apache-2.0; we never ship it | no |
| U-P5-07 | Does the rule reviewer accept "checksum-equal ⇒ no tests" as A5 (computed), not P3 (edit kind → tests)? | 08/06 wording: P3 is "learned from labels"; our rule is derived from semantics, not labels | ask the organisers or the A2 reviewer; document the reasoning in the README | yes for TX-03 |
| U-P5-08 | May public sqlglot history after eb11aec be used to build the validation corpus? | rules forbid patch-keyed answers, not validation data; risk of overlap with hidden commits | dev-time only, never shipped; confirm with the organisers | no (synthetic edits suffice) |
| U-P5-09 | Patent status of the published RTS techniques | not checked | out of scope; note only | no |
| U-P5-10 | Are the sqlglot tests deterministic and isolated? | not measured | E-P5-Q6 | yes for the safety claims |
| U-P5-11 | Does test-ID-level coverage gating preserve B12's safety argument when tests share state within a file (setUpClass, module caches)? | argument proven per process; tests within a file share a process | E-P5-Q1 stratum + Q6 | yes for TX-06 |
| U-P5-12 | DyPyBench figures about PyCG seen only in secondary text | not read | ignore unless PyCG is reconsidered | no |
