# 08 — RESEARCH RESOURCE MAP

**Full briefs:** `research/blast_radius_research.md` (64 KB), `research/mech_royale_research.md` (68 KB), `research/harness_evaluation.md` (73 KB), `research/skills_matrix.md` (87 KB), `research/shopping_sessions_research.md` (46 KB) — plus `verify/scoring_math_verification.md` (76 KB) and `verify/compliance_boundary.md` (57 KB).

## 8.1 The research that actually changed the product

| Finding | Source | Product change it caused | Measured effect |
|---|---|---|---|
| The penalty is **per commit**, so a *ranking* cannot help | Kalagnanam & Henrion, UAI 1988 (arXiv:1304.2362); Turney 2000 | rejected the whole ML-based selection family; adopted the cost-sensitive threshold `P(fail) > τ/300 000` | the entire selection policy |
| A **worker fee of 2 s** dominates small selections | `SCORING.md` | per-commit optimal `W` instead of a fixed count | **12.8 s (13.6 %)** |
| Coverage is **sound but imprecise** | coverage.py docs | coverage as the backbone, precision layers on top | the backbone of the whole product |
| The **spawned process pool** hides the pickling path | the pinned sqlglot source (`ProcessPoolExecutor(spawn)` + `Expression.__reduce__` → `serde.dump`) | `poolfix.py` | **24 misses → 0** on one commit |
| coverage records a statement's **first line** | coverage.py behaviour | the `stmt_start` AST map | one silent miss → a hit |
| Module import belongs to **no test** | coverage.py behaviour | import-time widening | `tsql.py:17` fixed |
| The optimiser's fixtures map **one file → one pytest function** | the pinned `tests/test_optimizer.py` + `tests/helpers.py` | the AST-derived fixture map | 8 commits at ~2 s instead of 21.8 s |
| A dialect's attributes are only observable by its **users** | the pinned tree's `# dialect:` markers | the dialect map | **130 s** |
| `is`↔`==` on `None`/enum members is **behaviour-preserving** | Python semantics | Mechanism A | **61.6 s local / 82.2 s scaled** |
| The organiser's own CI product does **runtime-balanced test partitioning** | `rwx-research/abq`, `rwx-research/captain` (public) | validates our partition optimiser | — |

## 8.2 Research we deliberately did **not** act on

| Approach | Why not |
|---|---|
| ML-based test selection (TestDistill, DeepTest, PRT, TIA-GNN) | a flat per-commit penalty makes ranking worthless; 30 samples cannot calibrate a threshold |
| History-based selection (Bazel/Nx affected) | **structurally unavailable** — the patches are synthetic mutations of a pinned tree; there is no history |
| Import-graph reachability | **measured**: 4524 s and still missing — sqlglot's import graph is far too dense |
| Program slicing in full | the cheap, sound subset (our statement-start map + def-use refinement) captures the score-relevant part at 1/50 the cost |
| Another competitor's code | `jklein07/blast-radius` is public and is a **technique reference only**; we implement everything ourselves from the pinned commit, and we never vendor their code |

## 8.3 The research still worth doing in the remaining window

| Question | Why | Cost | Owner |
|---|---|---|---|
| Does **branch coverage** actually close `8y7j`/`fryt`/`gbav`/`2qn5`? | 27 s scaled | 65 min build + 1 day | A2/A3 |
| Does **import-time state diffing** close `4d63`/`ktz3`/`5y72`? | 53 s scaled | 2 days | A3 |
| Does **operator-swap value profiling** generalise beyond `is`/`==`? | 10 s scaled + generality | 1 day | A3 |
| Does the **held-out set** show a zero miss rate across ≥12 patch kinds? | the only predictor of the final | 4 h | A6 |
| **What is the organisers' per-test timeout?** | a slow-failure mode no static analysis predicts | 1 h | A1 |
| **How does pytest report a broken import** — as per-test failures or a collection error? | decides the blast radius of a syntax error | 2 h | A6 |
