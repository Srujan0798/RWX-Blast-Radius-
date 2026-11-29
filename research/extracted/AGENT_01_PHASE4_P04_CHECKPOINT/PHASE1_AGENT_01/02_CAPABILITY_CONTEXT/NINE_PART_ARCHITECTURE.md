# NINE-PART OPERATING ARCHITECTURE — AGENT_01's working interpretation

The charter lists seven core modes and two control foundations. My seat owns
the **interfaces** between them, so this file states how they compose into
**one** system rather than nine parallel technologies.

```
                    ┌───────────────────────────────────────────┐
                    │   CENTRAL ORCHESTRATOR (scope + gates)     │
                    │   PROJECT_STATE · TASK_GRAPH · DECISIONS    │
                    └─────────────────┬─────────────────────────┘
                                      │ bounded contracts, one owner per task
   ┌──────────────┬───────────────────┼───────────────────┬──────────────┐
   ▼              ▼                   ▼                   ▼              ▼
 MODE 1        MODE 2              MODE 3              MODE 4         MODE 5
 council      hierarchy          research             skills         harness
 (resolve)    (route)            (supply ideas)      (supply craft) (supply loop)
   │              │                   │                   │              │
   └──────────────┴─────────┬─────────┴───────────────────┴──────────────┘
                            ▼
                    MODE 6  graph engineering
              (the shared representation that makes the rest compose)
                            ▼
                    MODE 7  dual-layer integration
             dev-time intelligence ──▶ product-time artefact
                            ▼
   FOUNDATION 8 (memory & state)  ×  FOUNDATION 9 (deterministic control)
              the five state files           the gates, the harness, the ledger
```

## The one sentence that matters

> **Mode 6 is the hinge.** In the selected track, the graph representation is
> not a supporting artefact — it *is* the shipped product. The coverage map,
> the definition→use edges and the task DAG are the same kind of object seen
> from two ends: one becomes the container's data, the other becomes the
> orchestrator's dispatch table.

## How the nine parts were actually discharged (not just acknowledged)

| Part | Discharged as | Artefact |
|---|---|---|
| Mode 1 | Blind independent analysis → adversarial cross-examination → **experiment as adjudicator** | `research/` (5 briefs authored by separate agents, none of them seeing each other's conclusions) |
| Mode 2 | Senior → specialist → execution tiers, one owner per module, one integration gate | `BLUEPRINT.md` §11, `GOVERNANCE.md` TASK_GRAPH |
| Mode 3 | Papers selected for **implementable** effect, each with a validation method | `research/blast_radius_research.md` §7 shortlist |
| Mode 4 | 30-skill matrix, 10 ACTIVATE for Track A, licences checked | `research/skills_matrix.md` |
| Mode 5 | ~250-line orchestrator over model CLIs; five state files; official scorer as the fitness function | `research/harness_evaluation.md`, `harness/` |
| Mode 6 | The 3-layer impact graph | `brkit/build_map.py`, `brkit/build_symbols.py`, `brkit/build_fixture_map.py`, `brkit/build_dialect_map.py` |
| Mode 7 | Dev-time = agents/research/skills; product-time = **one script + four maps + the pinned source**, no agent machinery, no network | `product/` (5.1 MB, MIT) |
| Foundation 8 | Five versioned state files; state lives in files, never in an agent's head | `harness/*.md`, `GOVERNANCE.md` |
| Foundation 9 | The golden harness is the gate; every merge must pass it; every iteration appends a number or a reason | `harness/golden.py` |

## The failure mode this composition is designed to prevent

Nine disconnected technologies produce nine reports and no system. The
composition above makes that structurally impossible: **Mode 6 is the shared
representation**, Mode 7 decides what crosses the boundary into the container,
and Foundation 9 decides what is allowed to merge. A workstream that cannot
name the artefact it contributes to the product has, by construction, not
contributed.
