# P10 — ADVERSARIAL COUNCIL AND RED-TEAM EVALUATION

**P11 audit status: COMPLETED (full 17-file dossier preserved; the "≥2 unrecovered lines" gap
is CLOSED).**
Original outputs preserved at `01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/16_RWX_ADVERSARIAL_AND_RED_TEAM/`
(executive red-team summary; ten attack files: compliance/contract, missed-test catalogue
FN-01..24, static analysis, graph engineering GF-01..13, coverage, scoring math, generalization
GS-01..16 + superset laws LG-1/2/3, runtime RC-01..15, agentic AF-01..12, license audit;
**11_FMEA_REGISTER.csv** (48 rows × 14 columns); 12_ADVERSARIAL_EXPERIMENTS.md (E-120..E-155);
13_PRIMARY_VS_BACKUP_CHALLENGE.md; **14_COUNCIL_DISAGREEMENT_REGISTER.md** (XD-01..12);
**15_ARCHITECTURE_CORRECTIONS.md** (COR-01..12); **16_FINAL_RED_TEAM_VERDICT.md**).

## Consolidated findings

1. **Two mathematical specification errors found and corrected by verified arithmetic:**
   LPT-exactness (COR-02) and the empty-plan gate θ0 (COR-03).
2. **Two contract hazards that void runs:** missing_commit (directory enumeration, COR-05) and
   unknown_test (number-keying vs renumbering, COR-06) — the highest-severity engineering
   findings.
3. **Safety wall identified precisely** (union + insurance + closures + config→SUITE + fail-safe
   emitter); precision layers earn in; empty-plan gate default-OFF.
4. **Governance:** Stage A (ten lanes) → Stage B (cross-challenge; no majority voting);
   XD-01..12 = 7 resolved / 4 unresolved with paths / 1 hardened.
5. **Outcome:** corrected INTEGRAL survives; SENTINEL+PIVOT shipping-first, last-green.
6. **Honesty framing:** ZERO verified failures — mechanism analysis and desk arithmetic only;
   lanes are investigation charters within the dossier operation (council sessions with
   independent model drafts remain the Phase 2 mechanism, D-030).

## Status basis

All deliverables exist in-archive; corrections integrated into the P11 layer
(`10_ADVERSARIAL_AUDIT/CORRECTIONS_REGISTER.md`); FMEA and disagreements cross-referenced.
