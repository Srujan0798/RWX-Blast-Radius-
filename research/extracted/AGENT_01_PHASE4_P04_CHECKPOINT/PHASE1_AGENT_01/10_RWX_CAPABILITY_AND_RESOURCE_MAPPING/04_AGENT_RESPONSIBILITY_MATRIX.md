# 04 — SEVEN-AGENT RESPONSIBILITY ARCHITECTURE

Seven seats. Each has a **named responsibility, a named artefact, an explicit
exclusion, and a machine-checkable exit**. The intelligence phase is closed —
so the seats are now **execution** seats, except for the two that must stay
independent.

| Seat | Role | Owns (artefact) | Must not | Exit gate |
|---|---|---|---|---|
| **A1 — Chief architect** | scope, the final pick, the submission-time rule | `GOVERNANCE.md`, `harness/PROJECT_STATE.md`, the benchmark ledger, the tie-break decision | touch a module directly | every decision has a ledger row; the final pick is justified in writing |
| **A2 — Coverage engineer** | the coverage map, the branch map, the pool/fork decision | `brkit/build_map.py`, `brkit/map_lines/`, `brkit/map.json.gz` | write selector logic | 1620/1620 tests mapped; the build reports "1620 passed, 1 skipped"; **zero misses** on the sample set |
| **A3 — Graph engineer** | the def-use / statement-start / fixture / dialect maps, the three mechanisms | `brkit/build_symbols.py`, `brkit/build_fixture_map.py`, `brkit/build_dialect_map.py`, `brkit/equivalence.py` | change the map format without telling A2 | the mechanism's target commits reach their oracle cost with **zero new misses** |
| **A4 — Implementation worker (selector)** | `brkit/selector.py` and the product tree | `product/` | change the maps | the golden harness passes (0 misses) and the organiser's `score.py` accepts the output with zero rejection codes |
| **A5 — Systems / performance engineer** | the image, the CPU budget, the M4 Pro build path | `product/Dockerfile`, the build plan, `verify/hardware_compute_plan.md` | change the selector's logic | the image builds under the scorer's exact flags; run < 3 min; **CPU < 0.5 s**; repo ≤ 20 MB |
| **A6 — Test writer / benchmark operator** | the golden harness, the held-out set, the ledger rows, the snapshotter | `harness/golden.py`, `brkit/oracle_run.py`, `brkit/mutate.py`, `heldout/` | change product code | ≥ 25 minted mutations labelled by the real suite, **zero misses** |
| **A7 — Adversarial reviewer** | attacks the map's soundness, the selector's edge cases, and our own claims | `harness/EDGE_CASES.md`, the red-team findings | fix anything itself (reports only) | every finding is fixed or recorded with a reason; ≥ 1 concrete "this selector would get this wrong" |

## 4.1 Two seats must stay independent

**A2 (coverage) and A7 (adversarial) must not read the selector author's
reasoning before forming their own.** That is not a nicety — it is what
produced the three highest-value findings of this sprint (A2's stronger
40-commit proof, A3's compliance challenge, A4's discovery of the public
blueprint). **Implementation seats may share context freely; review seats may
not.**

## 4.2 The parallel lanes for Phase 2

Three lanes, three owners, **one integration gate**:

```
LANE 1 (A2)   branch-coverage map  ──┐
LANE 2 (A3)   import-time state diff │     LANE 3 (A3)  operator-swap
              + constant reachability│     (P8f)        generalisation
LANE 4 (A6)   held-out ground truth ─┘
                              │
                    ┌─────────┴─────────┐
                    │  A4 merges behind  │
                    │  ONE golden gate  │
                    └─────────┬─────────┘
                              │
                    A1: pick, submit, bank the timestamp
```

**Rules that prevent the known failure modes:**
- **One writer per module.** Lanes 1 and 2 touch different files; a conflict
  means one of them is wrong.
- **No agent ships without the golden gate.** A lane that produces a number
  goes through `harness/golden.py` (0 misses required) before it merges.
- **The held-out lane (A6) runs concurrently with the implementation lanes** —
  it needs no product code, only the pinned tree and the mutation generator.
- **Documentation is last.** A6's ledger rows and the README are written
  *after* the numbers exist, never instead of them.
