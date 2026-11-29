# 09 — Requirements Traceability Matrix

Columns: requirement (01) → design obligation → verification method → owning protocol → status at P02.
Status values: SPECIFIED (obligation written), VERIFIED-TEXT (executable check against the official text exists), OPEN.

| RQ | Design obligation | Verification | Protocol | Status |
| --- | --- | --- | --- | --- |
| RQ-01/02 | read `/data/commits/*.patch`; id from file name; treat each patch against the pristine tree | unit test with sample ids | P09 | SPECIFIED |
| RQ-03/04 | load tests.json at run time; index by `number`; never output skipped ids | unit test | P09 | SPECIFIED |
| RQ-05–08 | emitter + in-process validator (04 §4.1) | `tools/test_ref_scorer.py` (17 format cases (14 reject, 3 accept)) | P02 → P09 | VERIFIED-TEXT |
| RQ-09/10 | cost model in the planner = official formula | `tools/test_ref_scorer.py` cost cases | P02 → P06 | VERIFIED-TEXT |
| RQ-11 | minimise CPU: no sqlglot import unless needed; no runtime test execution by default | CPU measurement in the official image | P09 | OPEN (sandbox floor measured) |
| RQ-12 | deterministic selection | run the image 3× and diff stdout | P10 | SPECIFIED |
| RQ-13/14 | failure model covers failure, error, timeout, import; subtests at parent level | label pipeline for the synthetic corpus uses junit-xml/`-rA` parent status | P05/P09 | SPECIFIED |
| RQ-15 | no blanket "comment → empty" rule | corpus contains comment edits in code, docstrings and SQL fixtures | P09 | SPECIFIED |
| RQ-16/17 | labelling env for maps and corpus = lockfile + `SKIP_INTEGRATION=0` + PYTHONPATH checkout, amd64 | env fingerprint file committed with the maps | P09 | SPECIFIED |
| RQ-18 | Dockerfile at repo top; public repo | checklist | P10 | SPECIFIED |
| RQ-19/20 | build fetches only PyPI, Docker Hub, sqlglot@eb11aec; base image by digest | Dockerfile review + `grep` for URLs | P10 | SPECIFIED |
| RQ-21 | committed maps ≤ 20 MB in total, plain files | `du` in CI | P09 | OPEN |
| RQ-22/23/24 | run under `--network none --cpus 2 --memory 4g --read-only --tmpfs /tmp:size=64m --user nobody --pids-limit 256` | kit `make sample` + own harness | P09/P10 | SPECIFIED |
| RQ-25 | compliance per 06 §6.2; `COMPLIANCE.md` in repo | review by a second agent | P07/P10 | SPECIFIED |
| RQ-26 | repo created by our team only; no shared code | — | Team | SPECIFIED |
| RQ-27 | never force-push or delete submitted commits | git policy | P10/P11 | SPECIFIED |
| RQ-28 | plan submissions around 1/hour; batch changes | submission log | P10 | SPECIFIED |
| RQ-29 | local validation before every submission | pre-submit script | P10 | SPECIFIED |
| RQ-30 | robust handling of unseen kinds (03 §3.2) | synthetic corpus of ≥ 12 change kinds, recall per kind | P05/P09 | SPECIFIED |
| RQ-31/32 | early final-candidate submission; explicit choice of the final commit | timeline gate | P08/P11 | SPECIFIED |
| RQ-35 | everything frozen before Sun 16:00 UTC | timeline | P08 | SPECIFIED |
| RQ-36 | MIT LICENSE; README credits; eligibility confirmed | checklist | Team/P10 | OPEN (eligibility is the user's to confirm) |
| RQ-37 | amd64 build on Mac with `--platform linux/amd64` | Makefile flag | P09 | SPECIFIED |
