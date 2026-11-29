# P04 — CAPABILITY, RESOURCE AND SKILL MAPPING

**P11 audit status: COMPLETED (original artifacts preserved; 30-repo catalogue recovered).**
Original outputs preserved at `01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/10_RWX_CAPABILITY_AND_RESOURCE_MAPPING/`
(executive summary, nine-part architecture mapping, **02_THIRTY_SKILL_AUDIT.csv** — the complete
30-entry nine-field audit, model allocation matrix, agent responsibility matrix, plugin/tool
inventory) and `02_CAPABILITY_CONTEXT/` (hardware context, relevant skills) plus the activation
matrix at `12_AGENTIC_HARNESS_AND_ORCHESTRATION/05_THIRTY_SKILL_ACTIVATION_MATRIX.csv`.
The earlier "catalogue text missing" gap is CLOSED (recovered at P11).

## Consolidated findings

1. **Audit framework.** Nine fields per entry (source URL; purpose; availability; compatibility;
   environment; license; intended use; responsibility; recommended/deferred/rejected) — applied
   to all 30 catalogue entries in the recovered CSV.
2. **Runtime dependency policy (ADR-007).** Runtime = stdlib + `unidiff` only; heavy tools
   (pytest, coverage.py) build-time only; LLM/agent frameworks dev-time only; rejections
   recorded with reasons.
3. **Model allocation matrix** (original 03_) routes premium models to judgment work only
   (P10 COR-11 reaffirms).
4. **Hardware map.** Development on MacBook Pro M4 Pro; evaluation container is linux/amd64 —
   `--platform linux/amd64` required locally (kit Makefile documents this).
5. **Legality scoping** added at P11: kinds/policies may not become patch→tests or
   edit-kind→tests tables (constraint C15).

## Status basis

Deliverables exist in-archive; the P11 layer cross-references rather than duplicates them.
No remaining uncertainty about the catalogue's existence or classification.
