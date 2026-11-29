# 10 — LICENSE AND SOURCE AUDIT (ADVERSARIAL ATTACK I)

P10 FILE 10 | RED-TEAM LANE RT-AG3 (second charter) | 2026-11-21
Protocol P10 §12. Objective: audit every proposed external implementation for license
compatibility with the MIT release requirement, distinguish a paper's algorithm description
from its repository's source code, and verify that nothing incompatible or unclear enters the
submission. Base evidence: P05 file 13 (direct repo/LICENSE fetches, R2/R3/R4 investigations),
S048 re-verification, official rules S001/S002 (MIT release, public repo, reproducible rebuild).

---

## 1. Implementation-repository audit (re-verified against P05 records; no new fetches this cycle)

| External source | License (verified P05) | Reuse pathway in our design | Audit verdict |
| --- | --- | --- | --- |
| ZJU-CTAG/NameRTS (code) | Apache-2.0, copyright line UNFILLED, instrumentor subpackage NO license | NONE — zero code reuse (D-028) | BLOCKED for vendoring; algorithm-only pathway |
| NameRTS (paper, arXiv 2605.25356) | arXiv perpetual non-exclusive (quotable w/ attribution) | algorithm DESCRIPTION → independent re-implementation (L2 static core) | CLEAN; cite in RULE_PROVENANCE |
| NameRTS dataset/ground_truth | Apache-2.0 umbrella | understanding/verification only; NEVER redistributed in our MIT repo | CLEAN with non-redistribution rule |
| gliga/ekstazi | Apache-2.0, Java-only | ideas only | CLEAN (no pathway) |
| TestingResearchIllinois/starts | NCSA | ideas only; NOT vendored | CLEAN (no pathway) |
| vitsalis/PyCG | NO LICENSE (all rights reserved) | conceptual use only | BLOCKED for ANY reuse |
| SMAT-Lab/Scalpel | Apache-2.0 | build-time ideas (FQN/SSA) without PyCG-pulling components | CLEAN with component caution (PyCG license gap propagates through its call-graph path) |
| sola-st/DynaPyt | MIT (+libcst MIT) | build-time calibration instrument only | CLEAN |
| tarpas/pytest-testmon | MIT | pattern donor | CLEAN |
| anapaulagomes/pytest-picked | MIT, ARCHIVED | rejected pattern | CLEAN (rejected on merit) |
| coverage.py | Apache-2.0-style per PyPI metadata; exact text check remains UQ-11 | BUILD-TIME tool; its output (maps) is ours | CLEAN as build tool; verify exact license text at integration |
| gmu-swe/deflaker | license not fetched (P05 record) | ideas only (Java-only) | do not fetch into repo; no pathway |

## 2. Third-party runtime/build dependency licenses (the actual dependency tree)

| Dependency | Where | License | Audit |
| --- | --- | --- | --- |
| unidiff | runtime patch parsing (D-020) | MIT | CLEAN; attribution in NOTICE/README |
| Python stdlib | runtime | PSF | CLEAN |
| sqlglot | build-time clone at pin + test-subject | MIT (upstream) | CLEAN; our artifacts derived from running it are ours |
| pytest / coverage.py / optional DynaPyt | build image only, never shipped | MIT / Apache-2.0-style / MIT | CLEAN as build tools; no redistribution needed since images rebuild from registries |

Rule applied: a build-time tool's license constrains the BUILD, not our artifacts — the maps
we generate and commit are our own work product; no external code enters the runtime selector
(its import surface is stdlib + unidiff only).

## 3. Copied source code — audit protocol (P10 §12 required)

- Zero-vendoring invariant (D-028) re-affirmed: no research-repo file may be copied, trimmed,
  translated line-by-line, or structurally duplicated into our repo.
- The auditable line between algorithm and code: re-implementation is legal when it starts
  from the paper's ALGORITHMIC DESCRIPTION (graph definition, edge semantics, traversal
  order) and produces its own data structures, names, and code; it is vendoring when any
  function body, file organization, or identifier layout is traceable to the source repo.
  Evidence in our repo: RULE_PROVENANCE rows citing the PAPER (not the repo) + our own
  design docs (13_/05) + distinct implementation (no repo-derived identifiers).
- Grep discipline at packaging: repo must not contain path fragments, function names, or
  comment strings traceable to audited third-party repos (E-91 extension; COR-12).

## 4. MIT release requirements — conformance checklist

| Requirement (S001/S002) | Conformance mechanism | Status |
| --- | --- | --- |
| MIT license on our competition work | LICENSE file + README statement | PROCESS (final build) |
| Repository public with every submitted commit preserved until results published | governance rule; no history rewrite | PROCESS |
| No sharing code between teams; explainable top entries | derivation chains + audit posture (01_ §5) | PROCESS |
| Reproducible builds (final rebuilds every image) | requirements.lock exact pins; registries + fixed-tag GitHub + sqlglot@pin only; no team-controlled URLs | VERIFIED design |
| Attribution carried for MIT dependencies (unidiff) | NOTICE/README section | PROCESS |
| No Apache/NCSA/no-license code shipped | zero-vendoring + grep discipline | VERIFIED design posture |

## 5. Findings

1. No incompatible license enters the submission under the current design; the only
   BLOCKED items (NameRTS code, PyCG) are blocked by design already.
2. The single weakest point is documentation hygiene, not legality: attribution (unidiff),
   license text verification (coverage.py, UQ-11), and the packaging grep (COR-12) are
   process gates that must actually run at final build.
3. The paper-vs-repo distinction is documented and enforceable; P05's transfer matrix
   (11_/14) already routes every research claim through paper citations.

STATUS: RT-AG3 (second charter) independent review COMPLETE.
