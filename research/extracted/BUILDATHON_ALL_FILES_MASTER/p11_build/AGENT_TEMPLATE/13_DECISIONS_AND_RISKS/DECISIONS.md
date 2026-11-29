# DECISIONS REGISTER (P11 LAYER)

The authoritative original ledger is preserved at
`01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/05_DECISION_LEDGER/DECISIONS.md` (D-001..D-058, including
D-016 shipping-first backup, D-030 council mechanism, D-052 last-green policy, D-055..D-058
P10 verdict adoption). This P11 layer records the consolidated decisions that govern Phase 2.

| ID | Decision | Status | Context / rationale | Consequences | Evidence class |
| --- | --- | --- | --- | --- | --- |
| D01 | Track locked: RWX — Blast Radius only | ACCEPTED | P01 lock; P11 §2 | other-track specs retained as historical record only | VERIFIED (directive) |
| D02 | PRIMARY = corrected INTEGRAL (wall + earn-in precision + PIVOT + THRIFT) | ACCEPTED | P10 verdict §A | precision layers gated on E-12/E-14 | kit-verified + verdict |
| D03 | BACKUP = SENTINEL+PIVOT, **shipping-first, last-green** | ACCEPTED | original D-016/D-052 | banks a legal score before precision work | kit-verified logic |
| D04 | A1–A7 map to the seven Phase 2 roles | ACCEPTED | orchestrator assignment at P11 | AGENT_ALLOCATION.md | orchestrator decision |
| D05 | Evidence policy: seven-class tagging; contradictions retained; gaps declared | ACCEPTED | P11 §3/§4 | original dossier preserved verbatim; P11 layer defers on conflicts | VERIFIED (directive) |
| D06 | Recall-first asymmetric-loss policy | ACCEPTED | 300 s = 8.15× full-suite commit [KIT] | zero-miss gate G3 governs all tuning | VERIFIED ARITHMETIC |
| D07 | Runtime: stdlib + unidiff, single process, zero subprocesses | ACCEPTED | CPU 1:1; read-only disk; offline | THRIFT discipline; ATTRIBUTION for unidiff | VERIFIED constraints |
| D08 | Recovery of "missing materials" | **DONE AT P11** | dossier + kit + catalogue + leaderboard recovered on disk | gaps list rewritten; T00 residual only | VERIFIED (files present) |
| D09 | Build/run split (all heavy work at uncharged build) | ACCEPTED | build 10 min/4c/8GB networked; run 2CPU/4GB offline | maps as plain files; COR-06/07 | VERIFIED rules |
| D10 | Scheduler: per-commit fee-aware W sweep; exact W≤2; bounded search W≥3 | ACCEPTED | COR-02 [KIT] | hedge invariant checked by replica | VERIFIED ARITHMETIC |
| D11 | ML-first selection rejected | REJECTED (design) | small suite; unseen kinds | optional P3 only | RESEARCH-SUPPORTED |
| D12 | Kind-conditioned policy — **compliance-scoped** | ACCEPTED AS AMENDED | kit bans patch/kind→tests tables | kinds condition policy parameters only; ADR-008 amended | VERIFIED official rule |
| D13 | This package consolidates; original dossier authoritative where they differ | ACCEPTED | P11 Final Directive | P11-layer corrections logged transparently (sourcebook §11) | process decision |
| D14 | The safety wall is the product; precision is earn-in | ACCEPTED | P10 verdict §A | L2-function/LANCE OFF until E-12/E-14; AEGIS gate OFF until COR-03 re-run | kit-verified semantics |
| D15 | Artifacts keyed by test-ID string with live number join | ACCEPTED | renumbering hazard COR-06 | unknown_test prevention | VERIFIED rejection semantics |
| D16 | Empty plans legal and valuable; gate default-OFF | ACCEPTED | 12/30 zero-fail [KIT]; COR-03 band | θ0 recalibration before ON | VERIFIED ARITHMETIC |
| D17 | Submit SENTINEL+PIVOT first (G2), promote INTEGRAL only on green gates | ACCEPTED | shipping-first + last-green | calendar risk reduced | process decision |

## Historical notes

- Phase 1 early notes left T unknown and time limits unresolved — resolved by the kit during
  Phase 1 (S009); the P11 reconstruction initially re-stated the stale values and corrected
  them upon dossier recovery (logged in sourcebook §11). No historical document has been
  altered; all corrections live in the P11 layer.
