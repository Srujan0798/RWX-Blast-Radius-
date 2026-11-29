# 01 — NINE-PART ARCHITECTURE MAPPING FOR RWX

Each of the nine components is mapped to (a) its RWX responsibility, (b) what
we actually use, (c) its measured or stated benefit, and (d) how we would know
it is not working.

## CORE 1 — Council of Kangs

| | |
|---|---|
| **RWX responsibility** | Decide the selection policy, the scoring model, the compliance position, and the final pick — independently, then adversarially. |
| **What we use** | **Three seats already ran under an independence rule** (forbidding them to read our numbers first): **A2** (scoring maths), **A3** (compliance), **A4** (public competitor intelligence). |
| **Benefit** | A2 reproduced 94.351 / 107.194 / 1210.470 s exactly and re-derived the 40-commit count with a **stronger physical proof** than ours. A3 confirmed the boundary and **challenged our comment rule** — a challenge we then had to answer. A4 found the public 138.1 s blueprint and the leader's ≈118 s floor belief. |
| **How we would know it is not working** | If an independent seat cannot reproduce our scoring model, or disagrees on the compliance reading, the disagreement is unresolved and the affected decision is not taken. |
| **Routing** | Premium models for: the scoring model, the compliance position, the three mechanism designs, the adversarial review, and the final pick. **No premium model on:** map generation, fixture-map extraction, or the mechanical parts of the selector. |

## CORE 2 — Hierarchical multi-agent orchestration

| | |
|---|---|
| **RWX responsibility** | Seven roles, one owner per module, one integration gate. |
| **What we use** | Senior: chief architect, technical decision-maker, adversarial reviewer. Specialist: coverage engineer, graph engineer, performance engineer. Execution: implementation workers, test writer, benchmark operator. |
| **Benefit** | **Measured:** the golden harness is the single gate; every merge must pass it (0 misses on the sample set), so a broken selector can never enter the integration branch. |
| **How we would know it is not working** | Two agents editing the same module, or a merge without a benchmark-ledger row. We saw exactly this class of bug twice today (the applier cursor bug and the fixture-map ID bug) — both were caught by the golden gate, not by review. |
| **What can run in parallel** | The three mechanisms (B, C, D) touch different modules and can run in three worktrees; the map build and the held-out labelling can run concurrently; the documentation cannot (it waits for numbers). |

## CORE 3 — Research-paper integration

| | |
|---|---|
| **RWX responsibility** | Supply the *decision rule*, not a paper list. |
| **What we use** | The cost-sensitive selection rule (Kalagnanam & Henrion, UAI 1988) and the asymmetric-cost framing (Turney 2000); coverage.py's dynamic-context and subprocess documentation; the sqlglot source itself as the primary technical document. |
| **Benefit** | **The rule is the whole design**: `include t iff P(fails) > τ/300 000 ms` is why coverage-first beats aggressive minimisation here. The ML-based selection family was **rejected on principle** — a ranking cannot exploit a flat per-commit penalty. |
| **How we would know it is not working** | A paper that changes our architecture without a measured delta. We have none pending. |

## CORE 4 — Thirty skills, tools and plugins

| | |
|---|---|
| **RWX responsibility** | Be a *map generator* or a *reviewer*; never a dependency of the shipped container. |
| **What we use** | **12 recommended, 4 untested, 14 rejected** (`02_THIRTY_SKILL_AUDIT.csv`). All are `PUBLICLY AVAILABLE`; **none is installed here.** |
| **Benefit** | The highest-value one is **Graphify / Understand Anything** as an *independent second dependency graph* to diff against ours — a coverage blind-spot detector. **Diagram Design** produces the one artefact that explains the 3-layer impact graph to a reviewer. |
| **How we would know it is not working** | A skill that ships in the container, or that is activated without a named engineering task. |

## CORE 5 — Harness and loop engineering

| | |
|---|---|
| **RWX responsibility** | The loop must terminate on evidence. |
| **What we use** | A **~250-line orchestrator** over model CLIs (no framework); the **five state files** as the shared state; the **official scorer as the fitness function**. |
| **Benefit** | Every iteration appends a number or a written reason it changed nothing. **Measured:** 1929.214 s → 744.294 s → 438.357 s → 238.349 s → **176.732 s**, each step a ledger row. |
| **How we would know it is not working** | An iteration with no ledger row, or a harness build that exceeded its 2-hour cap. |

## CORE 6 — Graph engineering

| | |
|---|---|
| **RWX responsibility** | The product *is* a graph cut. |
| **What we use** | Four shipped graphs (coverage, def-use/statement-start, fixture, dialect) plus the agent task DAG. **One rejected:** the import graph — measured at 4524 s and still missing. |
| **Benefit** | The coverage map is *sound* (it cannot produce a false negative) and the fixture/dialect maps make it *precise*; together they are worth 185.6 s of the 143.998 s gap. |
| **How we would know it is not working** | A miss that the graph should have prevented — which is precisely what the held-out set measures. Full map: `verify/graph_engineering_map.md` (seat A5). |

## CORE 7 — Dual-layer integration

| | |
|---|---|
| **RWX responsibility** | Decide what crosses into the container. |
| **What we use** | **Development-time only:** the council, the research, the skills, the harness, the state files, the map *build*, the mutation generator, the oracle runner. **Product-time:** the selector, the four maps, the pinned source. |
| **Benefit** | The container has **no agent machinery, no network, no model weights and no writes**; it is one script and four data files, 5.4 MB of a 20 MB cap. |
| **How we would know it is not working** | A dependency in the image that is not strictly necessary, or anything that needs the network at run time. |

## FOUNDATION 8 — Memory and state engineering

| | |
|---|---|
| **RWX responsibility** | One source of truth; no agent works from a contradictory state. |
| **What we use** | `GOVERNANCE.md` (PROJECT_STATE, TASK_GRAPH, RESEARCH_LEDGER, BENCHMARK_LEDGER, DECISION_LEDGER) + `harness/*.md` + the dossier's `MANIFEST.json` (SHA-256 per file). |
| **Benefit** | The dossier is a **cumulative** record across four protocols with a per-file hash; a decision can be traced to the measurement that justified it, and a reversal does not erase history. |
| **How we would know it is not working** | Two files disagreeing about the current score — the manifest hash and the ledger row are the tiebreak. |

## FOUNDATION 9 — Deterministic orchestration and control

| | |
|---|---|
| **RWX responsibility** | Make the *selection* deterministic and the *process* observable. |
| **What we use** | The golden harness as the integration gate; per-commit optimal worker partitioning (`max(load) + 2000·W`, cross-verified by seat A2); a deterministic selector (no wall-clock or dict-order dependence); the live telemetry series for operational control. |
| **Benefit** | **Measured:** the partition optimiser alone is worth 12.8 s (13.6 %); the deterministic product's CPU is 1.8 s and is charged to the score, which is why the map is lazy-loaded and the repo model is committed rather than scanned. |
| **How we would know it is not working** | A run whose output differs between two invocations on the same input — we check by running the selector twice and diffing. |
