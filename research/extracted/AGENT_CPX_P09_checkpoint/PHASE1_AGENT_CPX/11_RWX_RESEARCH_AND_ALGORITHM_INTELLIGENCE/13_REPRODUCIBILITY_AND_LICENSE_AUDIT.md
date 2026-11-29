# 13 — Reproducibility and License Audit (P05 v1.0)

Licenses retrieved from the GitHub API and PyPI JSON on 2026-11-21 at 11:09Z. They are not legal advice. Unresolved items are listed in 17.

## 1. Code and artefact licences
| Artefact | Licence (evidence) | Copyright / notice issues | Reuse decision |
| --- | --- | --- | --- |
| NameRTS repo `ZJU-CTAG/NameRTS` @ f1acdae | Apache-2.0 (LICENSE file + GitHub API) | appendix copyright line left as the template "Copyright [yyyy] [name of copyright owner]"; no NOTICE file | **no code reuse**; independent stdlib re-implementation of published ideas; cite the paper (D-26) |
| NameRTS vendored `src/pytest-xdist-isolation` | MIT ("Copyright (c) 2010 Holger Krekel and contributors") | upstream pytest-xdist derivative | not used |
| NameRTS dataset / ground truth / results JSON | no separate data licence stated → treated as covered by the repo Apache-2.0, **UNRESOLVED** | — | used only to re-aggregate published numbers (E-P5-6), never shipped |
| NameRTS dependencies | tree-sitter 0.24, xxhash, networkx 3.5, pandas, numpy, jedi-language-server, gitpython, pydantic (environment files) | various | incompatible with D-19 (stdlib-only product) |
| BabelRTS `gabrielemaurina/BabelRTS` | **GPL-3.0** (GitHub API) | copyleft | **must not** be copied or linked into the MIT product |
| PyCG `vitsalis/PyCG` | Apache-2.0 | — | not used in product |
| DynaPyt `sola-st/DynaPyt` | MIT | — | dev-time only, if at all |
| pytest-testmon | MIT (LICENSE "Copyright (c) 2015 Tibor Arpas"; PyPI 2.3.1) | — | ideas only; not a product dependency (the product does not run pytest plugins) |
| pytest-rts (F-Secure) | Apache-2.0 (PyPI metadata, v2.5.0) | — | ideas only |
| STARTS | GitHub reports NOASSERTION | unclear | not used (Java) |
| sqlglot (target) | MIT (repo LICENSE; read in P02) | — | baseline maps are derived data of the target |
| Paper texts | publisher copyright; arXiv PyCG text CC BY-SA 4.0 | — | quoted briefly with citation; full texts are not redistributed in the ZIP (only hashes, E-P5-0) |

**MIT-release consideration (P05 rule):**
- Our product code is written from scratch, so it can be released under MIT.
- Apache-2.0 code could be included only with its licence text and attribution kept. The combined distribution would then not be "plain MIT", so we avoid that.
- GPL-3.0 code cannot be included at all without making the combination GPL.
- None of these is copied. Algorithms and ideas are not copyrightable as such; we attribute them in the README anyway (good practice, D-26). Patent status was not checked (U-P5-09).

## 2. Reproducibility status
| Work | Package available | What I reproduced | Status |
| --- | --- | --- | --- |
| NameRTS (B12) | yes | RQ1 aggregates from released per-commit selections vs released GT (E-P5-6): 69.91% / 498 of 500; EkstaP 7.42% / 500; BabelRTS 28.36% / 383 | **aggregation reproduced; tool execution not reproduced** (it needs per-project environments and conda; out of P05 scope) |
| Ekstazi (B05) | tool | nothing | paper-reported |
| Legunsen 2016 / Shi 2019 (B06/B08) | not checked | nothing | paper-reported |
| pytest-rts (B14) | tool | nothing | paper-reported |
| PyCG (B16) | tool + benchmark | nothing | paper-reported |
| LRTS (B22) | Zenodo artefact 10.5281/zenodo.12662090 | nothing | paper-reported (abstract) |
| Graham (B24) | n/a | small-instance LPT vs brute force (E-P5-5) | consistent with theorem |

## 3. Our own experiments (all reproducible, stdlib only)
| ID | Script | Output | Inputs | Runtime (sandbox) |
| --- | --- | --- | --- | --- |
| E-P5-0 | (shell, see 07_PROTOCOL_LOG) | `evidence/E-P5-0_*` | paper texts, NameRTS clone, Crossref | — |
| E-P5-1 | `tools/e_p5_1_dynamic_census.py` | `evidence/E-P5-1_dynamic_census.json` | /tmp/br/sq @ eb11aec | not timed |
| E-P5-2 | `tools/e_p5_2_eager_import.py` | `evidence/E-P5-2_eager_import.json` | same | 19.2 s wall (timed) |
| E-P5-2b | `tools/e_p5_2b_static_vs_dynamic_diff.py` | `evidence/E-P5-2b_static_vs_dynamic.json` | same | not timed |
| E-P5-3 | `tools/e_p5_3_name_fanout.py` | `evidence/E-P5-3_name_fanout.json` | same | graph build 2.66 s (timed in script) |
| E-P5-3b | `tools/e_p5_3b_granularity.py` | `evidence/E-P5-3b_granularity.json` | same | not timed |
| E-P5-4 | `tools/e_p5_4_coverage_inflation.py` | `evidence/E-P5-4_coverage_inflation.json` | /tmp/br/cov.db (read-only) | not timed |
| E-P5-5 | `tools/e_p5_5_scheduling.py` | `evidence/E-P5-5_scheduling.json` | kit `sample/tests.json` read as data; no kit code executed | 10.8 s wall (timed) |
| E-P5-6 | `tools/e_p5_6_namerts_artifact_reaggregation.py` | `evidence/E-P5-6_namerts_artifact_reaggregation.json` | NameRTS clone (JSON only) | not timed |

Validity limits: the sandbox runs Python 3.14.8 on x86-64 Linux, not python:3.13-slim. Import-time sets and bytecode can differ on 3.13 (R-32). E-P5-2/2b import sqlglot **test modules** (public sqlglot code, top-level only). No kit code and no tests were executed.
