# Phase 2 — seven-agent allocation

Keep seven seats/workstreams. Each module has one accountable owner; no competing writes to the same implementation branch. Chief architect resolves contracts and integrates.

| Role | Responsibility / modules | Inputs → outputs | Required model tier | Required skills / capability | Acceptance |
|---|---|---|---|---|---|
| 1. Chief architect / integrator | Contracts, architecture decisions, dependency DAG, merge/release | Official starter + specialist proposals → interface specs, merged release | High-tier reasoning for critical decisions; ordinary coding model for boilerplate | planning, deterministic orchestration, Git integration | one contract; clean build; no scope drift |
| 2. Static-analysis engineer | Optional Python analysis / import extraction; first help validate import map | Pinned source → permitted import relationships; optional AST only after clearance | Specialist coding model, then independent reviewer | Python AST, dependency analysis | aliases/re-exports tested; feature disabled if permission unclear |
| 3. Graph/index engineer | Compact indexes, coverage/fixture provenance and traversal | Allowed maps + path IDs → evidence index | Strong coding model | graph algorithms, profiling | golden graph tests, cycle tests, compact representation |
| 4. Selection algorithm engineer | Patch-to-candidate policy and uncertainty fallback | PatchRecord + evidence → sorted candidate IDs | Strong reasoning/coding model | RTS, Python diff parsing, invariants | all sample failing IDs retained; fallback monotone |
| 5. Scheduler engineer | k sweep, LPT/greedy/round-robin and virtual workers | IDs + durations → WorkerPlan | Mid/high coding; mathematical review | scheduling, integer arithmetic | objective optimum among implemented k/schedulers; deterministic |
| 6. Testing / measurement engineer | B0 baseline, sample oracle tests, output contract, profiling | Official image + candidate → raw measurements and reports | Independent QA / analytical reviewer | pytest, container profiling, fuzzing | reproducible runs; zero known missed failures; caps respected |
| 7. Red-team / release reviewer | Adversarial cases, compliance, license, clean-room release | Candidate + evidence → findings, FMEA, final audit | Independent high-tier reviewer for risk; tools for scans | static/dynamic testing, compliance and SBOM | no unresolved critical risk without explicit sign-off |

Use branch/task ownership, contract-first APIs, bounded delegation, deterministic artifact naming, and explicit review gates. One role may be temporarily unassigned if no work is ready; do not manufacture tasks to keep all roles busy.
