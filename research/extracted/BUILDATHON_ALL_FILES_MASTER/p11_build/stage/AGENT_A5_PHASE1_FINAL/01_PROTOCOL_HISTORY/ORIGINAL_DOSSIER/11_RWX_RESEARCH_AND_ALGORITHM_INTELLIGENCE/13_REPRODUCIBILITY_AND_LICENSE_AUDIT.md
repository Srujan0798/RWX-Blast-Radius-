# 13 — REPRODUCIBILITY AND LICENSE AUDIT (P05 §16 COMPLIANCE AND IP AUDIT)

P05 FILE 13 | AGENT A1 | 2026-11-21 | Evidence: direct repo/LICENSE fetches by investigations R2/R3/R4 (access table per file 01). Buildathon rule anchor: MIT licensing of competition work; public repo with submitted commits preserved (S001/S002); top entries audited (S002 L47).

## 1. Implementation-repository audit

| Repo | Verified license | Copyright state | Third-party dependencies visible | Attribution requirements | Distribution implications for an MIT-released RWX submission |
| --- | --- | --- | --- | --- | --- |
| ZJU-CTAG/NameRTS | **Apache-2.0 text** | **Copyright line UNFILLED** ("[yyyy] [name of copyright owner]") — no licensor named anywhere [REPO grep] | tree-sitter-python (MIT-style per upstream), xxhash, pytest ecosystem; nested pytest-xdist fork = MIT (© 2010 Holger Krekel and contributors); instrumentor subpackage has NO license | Apache-2.0 §4: retain license, state changes, carry attribution (no NOTICE file present to propagate); patent grant | Copying code imports Apache obligations with an INDEFINITE attribution target — incompatible with clean MIT release. DECISION (D-028): **re-implement from the paper; zero code reuse** |
| gliga/ekstazi | Apache-2.0 | present | Java agent stack (ASM et al.) | same as above | Java-only; no reuse path to a Python container anyway; ideas only |
| TestingResearchIllinois/starts | **NCSA** (University of Illinois Open Source) | present | Maven plugin stack | NCSA attribution clauses | NCSA ≠ MIT; not compatible for direct vendoring; ideas only |
| vitsalis/PyCG | **NO LICENSE FILE** (542-file listing checked; PyPI license field empty) | none declared | none critical | none possible | All-rights-reserved by default — **no reuse of any kind**; conceptual use only |
| SMAT-Lab/Scalpel | Apache-2.0 | present | PyCG dependency (license gap propagates if call-graph path used!) | Apache §4 | Usable as a BUILD-TIME tool, but only via components that do NOT pull PyCG code; or use its FQN/SSA ideas directly |
| sola-st/DynaPyt | MIT | present | libcst (MIT) | MIT attribution | Legally clean; usable as build-time calibration instrument |
| tarpas/pytest-testmon | MIT | present | coverage.py, pytest | MIT attribution | Pattern donor; no code reuse needed |
| anapaulagomes/pytest-picked | MIT; ARCHIVED | present | pytest | MIT | Rejected pattern; archived = unmaintained |
| coverage.py | Apache-2.0 style per PyPI metadata (verify exact text at integration — UNVERIFIED this cycle, UQ-11) | present | none | standard Apache | Build-time tool; the artifact it produces is ours |
| gmu-swe/deflaker | per repo README (verify at integration — not fetched) | present | Java stack | — | Java-only; ideas only |

## 2. Data-license audit

- NameRTS `dataset/` (10 × commit_pairs JSON) + `ground_truth/` + `results/`: shipped under the repo's Apache-2.0 umbrella; **usable for understanding/verification; do NOT redistribute inside our MIT repo**; derived statistics in our docs should cite the paper (standard scholarly use).
- NameRTS paper text: arXiv perpetual non-exclusive license — quotable with attribution.
- LRTS (ISSTA 2024): availability not located; paper is CC-BY OA per S2 flag — no redistribution risk for quoting.
- Kit files (SCORING.md, tests.json schema, sample answers): competition-provided; usable inside our submission as inputs; the sample ANSWERS must never be mounted at runtime (kit README) — our build-time calibration may use them ONLY for development validation, consistent with rules as recorded in P02 (08_/06_ALLOWED_AND_PROHIBITED_ANALYSIS.md).

## 3. The banned-pattern cross-audit (research vs rules)

| Research pattern | Where it appears | RWX rule status | Audit verdict |
| --- | --- | --- | --- |
| Historical failure→test lookup | Ekstazi `forcefailing`; pytest `--lf` lastfailed; Machalica predictive selection; Elbaum 2014 post-submit TCP | BANNED (patch→failure-test tables explicitly banned; no failure feedback at runtime) | EXCLUDED from design; documented in files 05/09/11 |
| Patch→tests precomputed table | Any technique that memorizes "this diff shape → those tests" from PAST patches | BANNED table [S002 L47] | Our maps are derived from the PIN (coverage/import/name structure), not from past patches — compliant by construction; calibration harness uses synthetic patches for VALIDATION only, not as runtime lookup |
| Runtime instrumentation | NameRTS probes/conftest injection; DynaPyt; DeFlaker | Not banned per se, but runtime CPU is charged and 3-min wall applies | Moved to build time; runtime stays read-patches+maps [H-design] |
| Baseline test-suite execution at build | Ekstazi capture; NameRTS init; coverage maps | EXPLICITLY PERMITTED (build "may run sqlglot tests for maps" [S002 L30]) | Core of H-01/H-02 |
| MIT relicense of external code | any vendoring | MIT release requirement | Re-implementation posture (D-028); zero vendoring of Apache/NCSA/no-license code |

## 4. Reproducibility status of the evidence base

- FULL TEXT reproducible now: Ekstazi, STARTS, DeFlaker, NameRTS (paper+repo), PyCG (arXiv), DynaPyt (preprint), W&S theorems. [file 01]
- Abstract/metadata only (closed or blocked): R&H 1997/1996, R&H 1998, Yoo&Harman 2012, Engström 2010, HyRTS, Legunsen FSE 2016, Elbaum 2014, ISSTA 2024. Claims from these are confined to verified abstract content; anything beyond is tagged UNVERIFIED and queued (UQ-01..04).
- Negative results verified (do not chase again): "A Comparison of Static, Dynamic, and Hybrid RTS" (FSE 2018) does not exist; "FSE 2019 extensive study" does not exist; TravisEze13/Ekstazi does not exist; PyCG "Callsign" benchmark name does not appear in the paper.

## 5. Phase-2 license workflow

1. Any candidate external dependency enters only if license is MIT/BSD/Apache-2.0 AND its transitive tree checks clean AND attribution is satisfiable inside an MIT repo.
2. Third-party code never enters the runtime selector (it must be tiny and self-contained; every import costs CPU and audit surface).
3. Build-time tools (coverage.py, optional DynaPyt) may be used freely in the build image; their OUTPUT artifacts (maps) are ours.
4. Provenance ledger: every shipped rule carries paper citation + experiment id (P04 pipeline [10_/08 §3]) — extended this cycle with the audit rows above.
