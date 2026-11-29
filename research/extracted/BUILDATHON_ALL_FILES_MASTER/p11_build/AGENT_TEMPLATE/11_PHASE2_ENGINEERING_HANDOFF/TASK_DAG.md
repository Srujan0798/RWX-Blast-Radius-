# PHASE 2 TASK EXECUTION DAG

**Status note (P11):** the official starter kit was already obtained and inspected during
Phase 1 (S009), and kit-data desk arithmetic is complete — T03's expected values and T04's
data substrate are therefore pre-anchored. Task statuses below reflect the handoff state:
nothing has been *executed* in Docker yet; all kit-verified values are [KIT] anchors.

Fields per task (P11 §11): ID / Title / Responsibility / Inputs / Outputs / Dependencies /
Required model tier / Required skills / Acceptance conditions / Validation procedure / Risk /
Priority (P0 essential, P1 competitive advantage, P2 optimization, P3 optional).

Task list (24 tasks):

## P0 — Essential

- **T00 Missing-material re-entry (Day 0)** | Owner A7 (catalogue) + A1 (P10 lines) | conversation archive access | 30-repo catalogue classified; unrecovered P10 lines recovered or declared | — | mid | records review | catalogue classified; P10 register completed or closed | cross-check vs registers | archive access may lapse → declare permanently | **P0 — SUBSTANTIALLY DONE AT P11**: catalogue recovered (02_THIRTY_SKILL_AUDIT.csv) and the full P10 dossier (17 files) recovered; residual = verify no other gaps at Day 1
- **T01 Starter inspection** | Owner A1 (all assist) | starter archive | inspection report; OPEN_QUESTIONS updates | — | senior | artifact audit discipline | all Day-1 questions answered or scheduled | STARTER_INSPECTION_PLAN cross-check | misread rules poison everything | **P0**
- **T02 Environment setup** | A6 | starter, official docs | working container + toolchain | T01 | mid | Docker, macOS tooling | scorer runs end-to-end locally | run starter once | arch mismatch (arm64) | **P0**
- **T03 Baseline reproduction (E0)** | A6 | kit (shipped in-archive), Docker | recorded baseline; replica ≡ score.py; CPU calibrated | T02 | senior | measurement discipline | G0 passes; simulated ≈ 40.349×N [KIT] | replica diff + 3-run median | CPU accounting (OQ-3) | **P0**
- **T04 Metadata generator core (A/F)** | A3 | sqlglot pinned clone, kit tests.json schema | ID-keyed maps (L1/L1f/L2b/L2), durations, skipped | T03 | senior | build pipelines | E3 integrity 100% + completeness assertion (COR-07) | spot checks vs tests.json | size budget; rebuild reproducibility | **P0**
- **T05 Patch parser (B)** | A2 | sample patches | structured change records | T01 | mid | text parsing | E1 30/30 + fuzz | parser audit | exotic diff shapes | **P0**
- **T06 Static symbol extraction (C/D)** | A2 | patched files, metadata | changed-symbol sets; kinds | T04, T05 | senior | stdlib ast | E2 no silent gaps | audit harness | dynamic features | **P0**
- **T07 Graph build (E/G)** | A3 | metadata | import graph; name maps; reverse edges | T04 | senior | graph modeling | coverage of all static imports | build-time checks | over-approximation size | **P0**
- **T08 Selection v1 (I, tiers T1+T2)** | A4 | graphs, indexes | per-commit selections | T06, T07 | senior | RTS algorithms | zero misses on samples | replica + answers | under-selection | **P0**
- **T09 Fallback ladder (J)** | A4 | all upstream | deterministic escalation; L3 path | T08 | senior | safety engineering | exception matrix passes | fault injection | over-triggering | **P0**
- **T10 Scheduler (K/L)** | A5 | selections, durations | workers lists; k choice | T08 | senior | scheduling math | E6 k optimality; hedge invariant | replica sweep | rounding edge cases | **P0**
- **T11 Integration + validator (M)** | A1 + A6 | all modules | end-to-end runs | T08–T10 | senior | systems integration | valid stdout 30/30 | validator + official scorer | interface drift | **P0**
- **T12 Safety-floor submission (E0b, G2)** | A6 | integrated build | official score for **SENTINEL+PIVOT** (shipping-first) | T11 | mid | ops | valid ×3; 0 misses; ≪ 1,614.1 s; ≈ file-oracle class + union overhead | official scorer | submission mechanics | **P0**

## P1 — Competitive advantage

- **T13 Selection calibration (E4)** | A4 | telemetry, answers | tuned tier thresholds per kind | T12 | senior | statistics, CV | G3 zero-miss all folds; savings > 0 | leave-one-kind-out | overfitting 30 commits | **P1**
- **T14 Metadata size optimization** | A3 | metadata | compact store ≤ gate | T04 | mid | data compression | size gate passes; E3 still 100% | integrity re-run | information loss | **P1**
- **T15 Mutation harness (E7, K11)** | A7 | sqlglot tree | synthetic unseen-kind corpus | T11 | senior | red-team tooling | corpus documented + versioned | review | unrepresentative mutations | **P1**
- **T16 Scheduling sweep (E6)** | A5 | telemetry | k-search confirmation; hedging rollout | T10, T13 | mid | optimization | G4 passes | replica sweep | — | **P1**
- **T17 CPU audit (E8)** | A5 | runs | CPU profile + fixes | T12 | mid | profiling | CPU ≤ budget; variance ≈ 0 | official-definition audit | noisy timing | **P1**
- **T18 Static-analysis precision** | A2 | E4 misses/over-selects | improved maps | T13 | senior | Python internals | measurable selection-size drop, 0 misses | E2/E4 re-run | regression risk | **P1**

## P2 — Optimization

- **T19 Confidence calibration (J thresholds)** | A4 | ledger stats | EV-tuned escalation rules | T13 | senior | decision theory | trigger histogram sane (L3 < ~5%) | telemetry review | silent miss increase | **P2**
- **T20 Calendar risk management** | A1 | timeline | freeze schedule before cutoff | T12 | mid | ops | freeze date set + honored | calendar check | late submission | **P2**
- **T21 Regression harness (gates as tests)** | A6 | all gates | CI-style gate runner | T11–T17 | mid | CI tooling | one-command gate run | dry run | — | **P2**

## P3 — Optional enhancements

- **T22 FineRTS-style precision pass** | A2 | literature R5 | richer impact reasoning | T18 | senior | research adaptation | E4 improvement with 0 misses | E4 re-run | complexity creep | **P3**
- **T23 ML-assist experiment (post-gates only)** | A4 | ledger data | learned hedge ranker candidate | T13 | senior | ML | beats rule-based on held-out folds only | G3 + E7 | overfit (ADR-006 default: rejected) | **P3**
- **T24 Top-5 re-scoring rehearsal (5 runs)** | A6 | final variant | 5-run variance report | G7 | mid | ops | variance within rounding | repeated official scoring | variance | **P3**

## Critical path

```
T01 → T02 → T03 → T04 → T06 → T08 → T09 → T10 → T11 → T12 → T13 → G3/G4 → T20/G7
```

## Parallelizable sets

- T00 runs Day 0 in parallel with T01/T02 (it blocks skill activation mapping, not inspection).
- After T03: {T05, T04} parallel; after T04: {T06, T07} parallel; after T08: {T09, T10} parallel;
  T14/T15/T17 independent of T13; T18/T19 follow T13; T21 anytime after T11.
- Model tiers: "senior" = strongest available model for that step (architecture/calibration/
  red-team); "mid" = standard model with reviewed output. All dev-time only (no runtime LLM).
