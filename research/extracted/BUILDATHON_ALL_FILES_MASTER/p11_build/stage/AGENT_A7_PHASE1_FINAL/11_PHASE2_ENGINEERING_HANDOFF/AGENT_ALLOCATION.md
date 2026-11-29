# AGENT EXECUTION PLAN — SEVEN ROLES AND MODULE OWNERSHIP

P11 §10.E. Phase 1 agents A1–A7 map onto the seven implementation roles (orchestrator
assignment D04). Original module names (M1–M10; layers L1/L1b/L2/L2b/L1f; BULWARK, AEGIS,
PIVOT, THRIFT; SENTINEL) are shown so ownership maps onto the original dossier directly.

| Role (agent) | Owns (components; original) | Owns (DAG tasks) | Owns (gates) | Secondary duties |
| --- | --- | --- | --- | --- |
| **Chief Architect (A1)** | integration, interfaces I1–I6, ADRs; INTEGRAL composition | T01 inspection lead, T11 integration, T20 calendar risk | G7 final; last-green authority | adjudication reserve (COR-10); ledger reviews |
| **Static-Analysis Engineer (A2)** | B/C/D/E (M2/M3; import L2b; symbol tables) | T05 parser, T06 static analysis, T18 precision | G1.1 (E1/E2) | unidiff attribution (COR-12) |
| **Graph Engineer (A3)** | A/F/G (A1/DS-1; coverage L1, fixture L1f, completeness COR-07) | T04 metadata, T07 graph build, T14 size | G1.2 (E3 + size gate) | coverage-map rebuild reproducibility |
| **Selection-Algorithm Engineer (A4)** | I/J (M5/M6; BULWARK union, AEGIS gate) | T08 wall selection, T09 ladder, T13 E4 calibration, T19 θ0 | G3 zero-miss gate | leave-one-kind-out protocol |
| **Scheduler Engineer (A5)** | K/L/N (PIVOT, THRIFT; COR-02 exact W≤2) | T10 scheduler, T16 E-142/143 sweep, T17 CPU audit | G4 + CPU budget | replica co-owner |
| **Testing Engineer (A6)** | M (M1/M10 contract battery; score.py cross-check) | T02 env, T03 E0, T12 G2 submission, T21 gate runner | G0/G2/G5 evidence | measurement discipline |
| **Red-Team Reviewer (A7)** | O (packaging/license; COR-08/12) + mutation harness | T00 catalogue re-entry check, T15 E7 fuzz, T22 red-team pass | G5/G6 sign-off; submission checklist | skepticism on every promotion |

## Working agreements (updated by P10 corrections)

1. Council ≤ 2 sessions in the window; orchestrator adjudicates in reserve (COR-10); no
   majority voting — official-rule/arithmetic arguments outrank consensus.
2. Every promotion: gate pass + ledger entry + red-team sign-off for architecture-level
   changes; premium models only for judgment work (COR-11).
3. Registers updated same-session (anti-loss rule); the original dossier is append-only.
4. Nobody merges to the submission repo without the checklist run; SENTINEL+PIVOT is the
   revert target at any red gate (last-green, D-052).
