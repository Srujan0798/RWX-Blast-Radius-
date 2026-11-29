# RESPONSIBILITIES — AGENT_01

## Scope

| Area | In scope | Out of scope |
|---|---|---|
| Scoring model | Exact arithmetic of `SCORING.md` / `rules.md` / `protocol.md`; the marginal-value rule under a per-commit penalty | — |
| Evaluation | The golden harness, the benchmark ledger, held-out set design, the stopping rule | — |
| Product architecture | The impact-graph design; the runtime footprint against the container limits | — |
| Selection | The weighted scorecard and its falsification conditions | — |
| Dual-layer boundary | Which development-time machinery becomes product-time | — |

## Explicit exclusions — these belong to other seats

| Not mine | Belongs to |
|---|---|
| The 30-skill catalogue audit, licences, install mechanisms | Skills & Tooling seat (Mode 4) |
| Agent-runtime / harness framework survey, memory subsystems | Harness Engineering seat (Mode 5) |
| CSV dialect conformance, union-find, sessionisation, attribution algorithms | Data-Engineering seat (Track B) |
| Game AI, navigation, perception, opponent modelling | Game-Intelligence seat (Track C) |
| Competition-wide paper collection | Research-Paper seat (Mode 3) |

## Interfaces

- **Orchestrator** — receives this dossier and the decision ledger; resolves
  cross-seat conflicts.
- **Implementation seats** — consume my cost model and fitness function as
  their acceptance criteria.
- **Adversarial seat** — my selection is the primary target; the falsification
  conditions in D1 are written to be *attacked*, not defended.

## Reporting cadence

Every protocol phase appends to `04_INTELLIGENCE_RECORDS/` (new `INTEL-nnn`
files), `05_DECISION_LEDGER/DECISIONS.md`, `06_RISK_REGISTER/RISKS.md` and
`07_PROTOCOL_LOG/EXECUTION_HISTORY.md`. **A phase that produces no number and
no ledger entry has not happened.**
