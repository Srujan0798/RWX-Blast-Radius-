# SKILL CATALOGUE STATUS (RECOVERED) AND CLASSIFICATION FRAMEWORK

**Update (P11): the 30-repository catalogue is RECOVERED.** The original Phase 1 mapping
produced a complete audit — `01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/10_RWX_CAPABILITY_AND_RESOURCE_MAPPING/02_THIRTY_SKILL_AUDIT.csv`
(30 entries, nine-field audit) and `12_AGENTIC_HARNESS_AND_ORCHESTRATION/05_THIRTY_SKILL_ACTIVATION_MATRIX.csv`
(activation matrix). The earlier "catalogue text missing" gap is closed; this file keeps the
framework and the activation policy.

## Classification framework (P11 §7 — nine fields per entry)

Every catalogue entry is recorded with: source URL; actual purpose; verified availability
status; compatibility; required environment; license; intended use (which component it serves);
engineering responsibility; recommendation (**recommended / deferred / rejected**).

## Classification policy

- **Runtime (charged CPU, offline, read-only disk, /tmp-only writes):** stdlib + `unidiff`
  only (P10 simplification set, reaffirmed). Any third-party runtime dependency must justify
  its CPU and pass the legality review. Default: rejected for runtime.
- **Build-time (uncharged, networked, 10-min budget):** free to use heavier tools (pytest,
  coverage.py, sqlglot itself) within the registry whitelist (PyPI/npm/Docker Hub/GitHub
  release tags/sqlglot pinned repo).
- **Development-time (never ships):** the full agentic stack per the nine-part architecture;
  activation governed by the original matrix (`05_THIRTY_SKILL_ACTIVATION_MATRIX.csv`) and
  the P10 agentic minimum (COR-10/11: ≤2 council sessions, premium models only for judgment
  work).
- Irrelevant tools are not embedded "to show the catalogue was used" (P11 §7) — rejections are
  recorded with reasons in the audit CSV.

## Phase 2 activation

The authoritative activation list is the original matrix (above). The P11 capability layer in
`PHASE2_SKILL_ACTIVATION.md` remains valid as the runtime-vs-build-vs-dev scoping rule and
cross-references the matrix rows.
