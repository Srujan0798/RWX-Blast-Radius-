# NINE-PART OPERATING ARCHITECTURE (DEVELOPMENT-TIME)

Consolidated from P06. This is the **development environment** architecture — it never ships.
The shipped product runtime is specified separately (`07_.../PRIMARY_ARCHITECTURE.md`) and the
two are strictly separated (`DEV_VS_PRODUCT_RUNTIME.md`).

## Core modes

### Mode 1 — Council of Kangs (independent multi-model intelligence)

- Purpose: independent, non-averaged intelligence on hard decisions; divergent views preserved.
- Phase 1 usage: architecture candidates, red-team lines, contradiction resolution.
- Phase 2 usage: architecture change reviews; ambiguous official-rule interpretation;
  pre-submission red-team pass. Protocol: independent written positions first, then
  confrontation; no simple-majority voting (disagreements escalate with both positions kept —
  see `13_.../DISAGREEMENTS.md`).

### Mode 2 — Hierarchical multi-agent orchestration

- Purpose: senior planner decomposes; specialist executors implement with narrow scope.
- Phase 2 mapping: the seven roles in `11_.../AGENT_ALLOCATION.md` (Chief Architect plans,
  specialists own components B–O respectively).

### Mode 3 — Research-paper integration

- Purpose: convert published methods into engineering steps with validation requirements.
- Phase 2 usage: NameRTS adaptation (I/J), Ekstazi-style file sets (J-L2), LPT theory (L);
  each carries a validation experiment (E4/E6).

### Mode 4 — Specialized skills, plugins, tools (selective activation)

- Purpose: activate capabilities deliberately, not catalog-ornamentally (P11 §7 forbids
  embedding irrelevant tools). Phase 2 list: `04_.../PHASE2_SKILL_ACTIVATION.md` (K1–K12),
  final mapping to the 30-repo catalogue by Task T00.

### Mode 5 — Harness and loop engineering

- Purpose: autonomous propose→execute→score→analyze→refine loop with persisted state.
- Phase 2 loop: policy variant → local scorer replica → zero-miss gate → score diff → promote/
  revert; ledger in JSONL (foundation 8). Every promoted variant must state its delta and its
  risk of overfitting the 30-sample kinds.

### Mode 6 — Graph engineering

- Purpose: model dependencies and task relations explicitly.
- Phase 2 usage: (a) product graphs — import/dependency graph, test↔symbol bipartite graph;
  (b) process graph — the TASK_DAG with critical path (G0–G6 gates as milestones).

### Mode 7 — Dual-layer integration

- Purpose: keep development intelligence and product architecture in explicit, separate layers
  with one-way knowledge flow: dev-time findings may change product design; product runtime
  never depends on dev infrastructure at runtime.

## Foundations

### Foundation 8 — Memory and state engineering

- Persistent project knowledge: decisions register (D-ids), evidence register (E-ids), risk
  register, FMEA, disagreement register, experiment ledger — all version-controlled in the
  engineering repo from Day 0. Session-transient findings must be written into these registers
  within the same session (anti-loss rule learned from the P01–P10 compression experience).

### Foundation 9 — Deterministic orchestration and control

- Task graph with explicit dependencies (TASK_DAG), event triggers (gate transitions), state
  machine per task (planned → in-progress → gated → done), execution authority (only the role
  owning a module may promote it; the Chief Architect owns integration; the Red-Team Reviewer
  owns gate sign-off).

## Integration picture

```
   [Mode 1 councils] --positions--> [Foundation 9 orchestration] --tasks--> [Mode 2 specialists]
          ^                                   |                                  |
          |                            [Mode 5 harness loop]  <----scores------+
          |                                   |                                  v
   [Mode 3 research] --methods-->      [Foundation 8 memory]  <--ledger--- [Mode 4 skills]
                                   [Mode 6 graphs: product + process]
                                   [Mode 7 dual-layer boundary: dev findings -> product design,
                                    product runtime independent of dev infra]
```

All seven modes and both foundations operate **before** submission; the shipped container
contains only the product runtime (components A–O artifacts), nothing else.
