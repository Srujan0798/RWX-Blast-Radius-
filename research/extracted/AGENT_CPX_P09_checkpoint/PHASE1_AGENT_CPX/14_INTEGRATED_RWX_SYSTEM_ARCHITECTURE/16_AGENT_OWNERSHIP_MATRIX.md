# 16 — Agent Ownership Matrix
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

The roster A1–A7 and its path ownership come from P04 (10/04) and P06 (D-25, D-40). P08 binds them to the product modules. The tier→model mapping is still a **HYPOTHESIS** to be calibrated at T0 (E-P4-3; R-26: model access on the team Mac untested).

## 1. Product module ownership
| Module / artifact | Owner (writes) | Reviewer | Design authority | Tier (P06 03) for implementation / review |
| --- | --- | --- | --- | --- |
| contracts (`model.py`, schemas, error codes) — K03 | A1 | A2 | A1 | T1 (H) / T4 |
| M0 main, M1 env, M2 patchparse, M9 emit, M10 guard — K04, K05, K18 | A7 | A2 + A4 (M2 semantics) | A1 | T3 (E); M2 is T2 (S) because of diff semantics / T4 |
| M3 change, M5 impact, M6 select — K11, K12 | A4 | A3 (AST/graph semantics) + A2 | A1 | T2 (S) / T4 |
| M7 risk (thresholds and widening) — K13 | A4 | A2 + A1 | A1 (H: ≥ 1 expected miss at stake) | T1 (H) / T4 |
| M8 pack — K14 | A4 | A5 | A4 | T2 (S) / T4 |
| M4 maps + builders static/fixtures/pack — K06, K08, K09, K10 | A3 | A4 (consumer) + A2 (compliance) | A3 | T2 (S) / T4 |
| coverage builder — K07 | A5 (D-40) | A3 | A3 | T2 (S) / T4 |
| flaky probe, CPU profile — K16, K21 | A5 | A3 | A5 | T3 (E/M scripts) |
| corpus, labels, eval harness — K15, K17 | A6 | A2 | A6 (holds the blind split; A4 never sees held-out labels) | T3 (E) / T4 |
| XC-lite (optional) — K22 | A4 | A6 (fidelity) + A2 | A1 | T1 (H) / T4 |
| Dockerfile, export — K02 | A7 | A5 | A1 | T3 (E) |
| gates G1/G3 | A2 | cross-family reviewer (Codex, GPT family, D-37) | — | T4 |
| G2, final pick, docs — K23 | A1 | A2 | A1 | T1 |

**Interface freeze:** A3 ∥ A4 ∥ A7 work in parallel only after K03. The schema and the signatures in 07 are the only coupling (P04 10/04 rows "A3 ∥ A7", "A4 ∥ A7").

## 2. Core parts 1–7 and foundations 8–9 in Phase 2 (dev only)
| Part | Role in building the product | Concrete artifact | Ships? |
| --- | --- | --- | --- |
| CORE 1 Council of Kangs | adversarial review of R2–R8, T1 and the XC gate. Findings must become a test or a rule; no vote (D-33). | `reviews/council_*.md` | no |
| CORE 2 Hierarchical orchestration | A1 lead + 6 specialists; depth 1; ≤ 3 concurrent workers, ≤ 2 concurrent full test runs (D-32) | `ops/taskgraph.json` | no |
| CORE 3 Research integration | research-to-code handoff (§4) | `contracts/research_cards/*.md` | no (ideas cited in README) |
| CORE 4 Skills/plugins/tools | S01 Superpowers (TDD, verification, plans); S08 Graphify (A3 exploration only, D-20); 2 hooks (D-36) | `.claude/` | no |
| CORE 5 Harness & evaluation loops | eval harness + ref_scorer + corpus; the reliability ledger records objective outcomes only (D-41) | `eval/`, `ops/events.jsonl` | no |
| CORE 6 Graph engineering | dev: `taskgraph.py` (no engine, D-31). Product: adjacency lists and bitsets (10). | `tools/taskgraph.py`, `build/` | **only the generated maps** |
| CORE 7 Dual-layer integration | Layer A → maps → Layer B through the K03 schema; the export allowlist | `contracts/`, `tools/export_submission.py` | the export result only |
| FOUNDATION 8 Memory & state | git main + `ops/` is the memory of record; auto memory off (D-38) | git | no |
| FOUNDATION 9 Deterministic orchestration | the task state machine is validated by `taskgraph.py` F1–F8; scripts for mechanical tasks | `ops/`, `tools/` | no |

## 3. Model tier per activity
| Activity | Tier | Default (P06 03, HY) | Oracle |
| --- | --- | --- | --- |
| architecture changes, contract changes, M7 thresholds, XC gate | T1 | `opus` (A1) | A2 + cross-family review; an experiment decides |
| specialist implementation (M2, M3, M5, M6, M8, builders) | T2 | `sonnet` (opus for design reviews) | unit + property tests; corpus strata |
| bounded implementation (M1, M9, M10, M0, Dockerfile, docs, eval glue) | T3 | `sonnet` or the cheapest model passing E-P4-3 | golden tests |
| mechanical (packing maps, size check, scoring runs, CPU timing) | script | no model | exit code |
| gate review | T4 | Codex (GPT family) read-only | written findings, each tied to evidence |

## 4. Research-to-code handoff (CORE 3)
Every rule or algorithm that cites research needs a **research card** in `contracts/research_cards/` before code is written. A card has six fields:
1. **claim**, quoted;
2. **source**, with an S-id from SOURCE_REGISTER;
3. **applicability limit**, e.g. "NameRTS results are on other Python projects, not RWX";
4. **design element**, e.g. R2 readers;
5. **falsifying experiment**, e.g. X-02 stratum R2;
6. **status**: RS until the experiment passes, then VF for RWX.

A2 rejects any PR whose rule lacks a card or whose card claims RWX validity without the experiment.

## 5. Branch, worktree, review and approval boundaries
| Policy | Rule |
| --- | --- |
| worktrees | one per agent per task: `wt/<agent>/<task-id>`; branch `task/<task-id>-<slug>` |
| path ownership | an agent may write only the `outputs` paths of its task card (taskgraph F6 rejects overlaps) |
| merge | A1 only, into `main`. Requires: (1) the task's acceptance test green; (2) `contracts/SCHEMA.sha256` unchanged, or an A1 contract ticket; (3) no new misses on the eval regression table; (4) A2 review for T1/T2 tasks; (5) boundary tests green. |
| contract change | only A1, only with a ticket listing the dependent tasks to re-validate |
| submission | A1 runs `export_submission.py` on a tag `sub-<UTC>`. A2 signs off at G2 (practice) and G3 (final). The board is read with the UTC time recorded (V2 rule). |
| prohibited | an agent merging its own work; any write to `corpus/heldout/` except by A6; pushes to the submission repo except via export; any dev file in the export |
