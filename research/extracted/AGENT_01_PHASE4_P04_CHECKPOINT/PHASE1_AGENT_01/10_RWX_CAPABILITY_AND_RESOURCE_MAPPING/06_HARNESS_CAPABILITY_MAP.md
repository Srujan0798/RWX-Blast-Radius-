# 06 — HARNESS CAPABILITY MAP

**Full survey:** `research/harness_evaluation.md` (73 KB, every URL verified,
plus an honesty ledger of what could not be verified). **Verdict: adopt no
framework.**

## 6.1 What we use, and what it does for the score

| Harness capability | Our implementation | Score-relevant function | Status |
|---|---|---|---|
| **Execution loop** | PLAN → DELEGATE → EXECUTE → TEST → OBSERVE → REVIEW → IMPROVE, with the *official scorer* as TEST | every iteration produces a number: 1929.214 → 744.294 → 438.357 → 238.349 → **176.732 s** | **in use** |
| **Persistent context** | five state files; the dossier's `MANIFEST.json` (SHA-256 per file) | no agent works from a contradictory state; a decision traces to its measurement | **in use** |
| **Tool management** | the 12 stdlib scripts in `brkit/` | the maps and the selector are reproducible and auditable | **in use** |
| **Skill loading** | 12 recommended skills, each with a named first task | one is a *map generator* (Graphify) used as an independent check on our coverage map | **planned, not installed** |
| **Hooks / gates** | `harness/golden.py` — the integration gate; a merge without 0 misses does not land | prevented two real bugs today (the applier cursor bug, the fixture-map ID bug) | **in use** |
| **Subagents** | seven seats, one owner per module, at most two writers, one gate | parallelises the three mechanisms; prevented duplicated implementation | **in use** |
| **Model selection / routing** | the tier matrix (`03_MODEL_ALLOCATION_MATRIX.md`) | premium intelligence on the four decisions that cost 300 s to get wrong | **in use** |
| **State handling** | the five state files + the ledger | every iteration appends a number or a reason | **in use** |
| **Error recovery** | the applier's context verification; the golden gate; the insurance ladder | a wrong answer is caught before it ships | **in use** |
| **Tracing / observability** | the benchmark ledger + the live snapshot series | the submission cadence and rejection rate are *measured*, not assumed | **in use** |
| **Evaluation** | the organiser's own `score.py` as the fitness function | no proxy metric, ever | **in use** |
| **Continuous refinement** | the twelve-commit gap, enumerated and tracked | the remaining work is a list, not a feeling | **in use** |

## 6.2 The six ideas we borrow, and from whom

| Idea | Source | How we use it |
|---|---|---|
| Progressive-disclosure `AGENTS.md` (~100 lines, read in layers) | OpenAI | our `CONTRACT.md` + `PROJECT_STATE.md` |
| Gates whose error messages carry remediation | OpenAI | "map missing" beats "exit 1" |
| Minimal blocking gates | OpenAI | the golden harness runs in < 60 s or it gets fixed first |
| Arena / Goals semantics | Qwen Code | the task graph is an ordered goal list with one current goal |
| Minimalism | mini-swe-agent | a ~250-line orchestrator beats a framework in a 28-hour window |
| Ranked dependency map | Aider | a *ranked* candidate list, so precision can be traded against coverage |

## 6.3 What we reject, and why

| Rejected | Reason |
|---|---|
| LangGraph | state-machine overhead for a task list we hold in a file |
| Temporal | durable execution we do not need in a 28-hour sprint |
| DSPy / Agentless | programme optimisation is the wrong axis — our "programme" is a deterministic function of a patch, not a prompt |
| OpenHands | a sandbox we would have to fight |
| Hermes, DeepSeek Harness, Grok Build (as frameworks) | their CLIs are fine as **model executors**; the frameworks are not |
| A heavy multi-agent framework | the bottleneck is iteration rate, and a framework makes it worse |

## 6.4 The 2-hour hard cap

**Building the harness is capped at two hours.** Measurement apparatus is
worth it; a framework is not. If the orchestrator exceeds the cap, the
orchestrator is abandoned and the state files carry the load.
