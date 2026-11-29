# ARCHITECTURE DECISION RECORD (CONSOLIDATED)

P11 layer. The authoritative original ledger is preserved at
`01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/05_DECISION_LEDGER/DECISIONS.md` (with D-016, D-030,
D-052, D-055..D-058 recording verdict adoption, math corrections, contract hardening and the
experiment-ID space). Each ADR: status, context, decision, consequences, evidence class.

## ADR-001 — Track lock: RWX — Blast Radius only

- Status: ACCEPTED (P11 §2 reaffirms P01 lock). Decision: no track reopening; Databricks and
  Mech Royale excluded as alternatives. Note: the original dossier's P02-era directory
  preserves other-track specs for provenance only (`08_OFFICIAL_COMPETITION_INTELLIGENCE/`);
  they are historical record, not alternatives. Evidence: directive [V].

## ADR-002 — PRIMARY = corrected INTEGRAL; BACKUP = SENTINEL+PIVOT, shipping-first

- Status: ACCEPTED (P10 final verdict; original D-016/D-052). Decision: SENTINEL+PIVOT ships
  first and stays the final submission under any gate failure (last-green); corrected INTEGRAL
  is promoted only when its gates (G3, E-12, E-14, CPU) are all green.
- Evidence: kit-verified arithmetic + red-team verdict; INFERENCE for score expectations.

## ADR-003 — Asymmetric-loss policy: recall before savings

- Status: ACCEPTED. One miss = 8.15× a full-suite commit [KIT]. Zero-miss is a hard gate (G3)
  at every tuning step. Evidence: VERIFIED arithmetic.

## ADR-004 — Two-stage split: build-time heavy, runtime light

- Status: ACCEPTED (official: build uncharged, 10 min/4 cores/8 GB/networked-with-whitelist;
  run 2 CPU/4 GB/3 min, offline, read-only). All heavy computation (coverage, AST, closures)
  at build; runtime = set operations + arithmetic. Evidence: VERIFIED rules.

## ADR-005 — Scheduling: per-commit fee-aware W sweep (COR-02)

- Status: ACCEPTED. "Always 8 workers" is arithmetically false (select-all: W=4 → 36.817 s vs
  W=8 → 44.817 s [KIT]); exact W≤2 via bitset subset-sum; LPT + pass-bounded local search W≥3;
  convergent search rejected (XD-07). Evidence: VERIFIED ARITHMETIC.

## ADR-006 — ML-first selection rejected

- Status: REJECTED (design). 30 labeled commits; unseen finals kinds; small suite (103 s)
  rewards surgical deterministic logic, not statistics. Evidence: RESEARCH-SUPPORTED (R7) +
  kit context.

## ADR-007 — Runtime dependency policy: stdlib + unidiff only

- Status: ACCEPTED (P10 simplification set reaffirmed). Single process, zero subprocesses,
  lazy imports, read-only metadata, /tmp-only writes, stdout ≤ 2 MB asserted. Evidence:
  VERIFIED constraints + CPU economics.

## ADR-008 — Kind-conditioned policy, compliance-scoped (amended)

- Status: ACCEPTED AS AMENDED. Original D12 allowed per-kind selection profiles; the kit's
  rules ban **patch→tests and edit-kind→tests lookup tables** ("Top entries are read"). Scope:
  kinds may condition POLICY parameters (gate thresholds, expansion rungs) computed from
  permitted evidence; never ship a kind→tests table; answer-informed tuning stays dev-time
  with documented methodology (gray zone A-A1-07 tracked, OQ-6).
- Evidence: VERIFIED official rule.

## ADR-009 — Evidence and audit discipline (package constitution)

- Status: ACCEPTED. Seven-class tagging; contradictions retained with explanation; declared
  gaps; nothing silently corrected — the original P01–P10 dossier is preserved verbatim and
  the P11 layer defers to it where they differ (P11 layer corrections are logged in
  `02_.../COMPETITION_SOURCEBOOK.md` §11).

## ADR-010 — The safety wall is the product; precision is earn-in

- Status: ACCEPTED (P10 verdict §A). Wall = coverage ∪ import reverse closure ∪ fixture
  closure ∪ import-failure insurance ∪ config→SUITE ∪ R-rules ∪ fail-safe emitter (COR-05/06).
  Function-granularity refinement and the name graph are precision layers gated on E-12/E-14;
  the empty-plan gate is default-OFF pending COR-03 recalibration (band 0.33–1.67%).
- Evidence: kit-verified semantics + mechanism analysis (no reproduced failures exist).

## ADR-011 — Artifacts keyed by test-ID with live number join (COR-06)

- Status: ACCEPTED. Number-keyed maps would corrupt if the final tests.json renumbers →
  `unknown_test` voids the run. All maps ID-keyed; join at load; every emitted number
  validated. Evidence: official rejection semantics.
