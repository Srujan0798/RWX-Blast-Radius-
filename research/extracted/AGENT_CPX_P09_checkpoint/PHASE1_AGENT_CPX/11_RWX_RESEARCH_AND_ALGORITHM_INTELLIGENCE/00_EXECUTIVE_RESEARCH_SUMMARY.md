# RWX Blast Radius — P05 Executive Research Summary (v1.0)

- Agent: CPX (Perplexity Computer).
- Protocol: P05 Research Paper Intelligence, Algorithm Discovery & Scientific Integration.
- Written: 2026-11-21, 11:05–11:26Z.
- Track: RWX Blast Radius only (final per P02).
- Nothing in this folder builds the product.

## Coverage disclosure
- **Full texts read (13):** Rothermel & Harrold 1996 and 1997, Yoo & Harman survey (preprint), Engström et al. review, Ekstazi, Legunsen et al. 2016, Shi et al. 2019, NameRTS (complete), pytest-rts, the testmon documentation, PyCG, DynaPyt, and Graham 1969 (Theorem 2).
- **Abstract + references only (1):** the ISSTA 2024 LRTS paper.
- **Metadata only (13):** checked through Crossref. No claims beyond scope are taken from these.
- **Not read (1):** DyPyBench. Its figures are held as unverified and are not used.
- All 28 records are in `01_RESEARCH_BIBLIOGRAPHY.csv`, with DOI/arXiv id, repository, artefact, licence, reproducibility status and read depth.
- The search was targeted, not systematic (U-P5-01).

## Ten findings (evidence class in brackets)
1. **The selection problem is a safety problem with a 300 s cliff** (formal, from the scoring rules).
   - One miss costs about as much as 8 run-all commits.
   - Dropping a set D of tests pays only if Pr[miss caused by D] < Δ(D)/300.
   - Certifying 3.33% needs at least 89 consecutive zero-miss blind validation commits (exact Clopper–Pearson bound). File 09.
2. **NameRTS is the strongest Python evidence** (PAPER-REPORTED; aggregation REPRODUCED).
   - Paper figures: 69.90% test-file reduction, 99.6% safe commits, 45.59% time reduction on 10 projects / 500 commits.
   - Re-aggregating the authors' released result files against their released ground truth gives 69.91% and 498/500. The BabelRTS (28.36%, 383/500) and EkstaP (7.42%, 500/500) baselines match too.
   - These are not RWX results. The tool was not executed. File 04.
3. **sqlglot differs from NameRTS's projects** (MEASURED).
   - Per test file, the import-time closure covers a mean of 27.7% of the 184 source modules, and no module is imported by every test file.
   - NameRTS reports 83.27% and 80.92% for its projects.
   - Import inflation is therefore not sqlglot's main problem. File 03.
4. **A static import map is unsafe on sqlglot** (MEASURED). In 38 of 60 test files, modules loaded at import time are missing from the static closure. The cause is lazy dialect loading through module `__getattr__` and `importlib.import_module`. The dialect registry must be modelled explicitly. Files 03 and 06.
5. **Line coverage is selective but under-attributes** (MEASURED).
   - A random covered line selects 2.89% of tests on average.
   - However, 28.7% of covered source lines (class bodies, tables such as `TRANSFORMS`/`FUNCTIONS`) run only at import time and belong to no test.
   - A raw coverage selector would select nothing for edits there. File 08.
6. **Unpruned name propagation saturates** (MEASURED). On average it reaches about 68% of source elements from any single test function, a 1.00 ratio to file level. Finer granularity alone does not help; dynamic gating does. This is consistent with NameRTS's ablation, where removing its critical-function pruning cost 30.67% reduction (paper-reported). Files 04 and 07.
7. **Eight workers is not always optimal** (formal + MEASURED).
   - The score uses recorded durations, so assignment is an exact offline problem.
   - Run-all is cheapest at k = 4 (36.817 s vs 44.817 s at k = 8), and LPT equals the lower bound at every k.
   - k = 8 was optimal in 0 of 2,400 random selections. Small selections favour k = 1–2.
   - Under perfect balance, 7 → 8 pays only if T > 112 s; the whole suite is 103.047 s. File 10.
8. **Prioritisation in the classic sense has no value for the RWX score.** Order inside a worker is irrelevant, and the history-based techniques that win in the literature are unavailable or prohibited here. A ranking matters only for filling idle worker capacity for free, or for certified dropping. File 11.
9. **Licences** (VERIFIED, GitHub API 11:09Z).
   - NameRTS: Apache-2.0 (with a template copyright line).
   - BabelRTS: GPL-3.0. PyCG: Apache-2.0. DynaPyt and testmon: MIT. pytest-rts: Apache-2.0.
   - Decision: no third-party code in the product. We re-implement the ideas independently with the stdlib and cite them (D-26). File 13.
10. **Candidate design (HYPOTHESIS, not a result):** "C3" combines:
    - per-test baseline function coverage as the backbone;
    - bytecode checksums;
    - shared-variable/table name rules for import-time code;
    - explicit dialect-registry edges;
    - an added/removed-definition rule;
    - a fixture map;
    - a conservative fallback;
    - plus per-commit LPT/k.

    NameRTS's critical-function probes are replaced by baseline per-test coverage, which carries the same safety argument at test-ID granularity. It must pass blind held-out experiments E-P5-Q1/Q2 with 0 misses before adoption (files 14–16).

## What P05 does not claim
- No first-place probability, no RWX score for any technique, and no claim that NameRTS (or C3) is our final algorithm.
- All sqlglot measurements come from the sandbox (Python 3.14.8, x86_64), not from python:3.13-slim. Their 3.13 drift is experiment E-P5-Q4.

## Files
| File | Content |
| --- | --- |
| 01 | bibliography (28 records, all required fields) |
| 02 | definitions, framework, safety theorem, RWX objective |
| 03 | Python RTS (Tier 1) |
| 04 | NameRTS deep analysis |
| 05 | dynamic dependencies |
| 06 | static analysis |
| 07 | graphs and slicing |
| 08 | coverage-based selection |
| 09 | risk and safety models (formal vs statistical) |
| 10 | scheduling |
| 11 | prioritisation vs selection |
| 12 | evidence matrix and comparison framework |
| 13 | reproducibility and licence audit |
| 14 | transfer matrix |
| 15 | hypotheses |
| 16 | Phase 2 queue |
| 17 | unresolved questions |

`tools/` and `evidence/` reproduce E-P5-0..6.
