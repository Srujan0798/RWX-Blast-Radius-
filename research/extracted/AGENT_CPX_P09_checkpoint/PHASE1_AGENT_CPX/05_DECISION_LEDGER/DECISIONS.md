# Decision Ledger — Agent CPX

| ID | Decision | Alternatives | Evidence | Reason | Reconsider if |
| --- | --- | --- | --- | --- | --- |
| D-01 | Self-assign ID "CPX", specialization "Empirical Verification & PoW" | wait for assignment | P01 template placeholders empty | not blocking; this role fits my execution sandbox | orchestrator assigns a different role |
| D-02 | Keep all three tracks open; treat the earlier RWX recommendation (76/100) as carried-forward evidence, not a decision | keep RWX locked in | P01 directive §2; IR-002 (multi-track allowed) | the protocol requires independence; new evidence changes the framing | P11 |
| D-03 | Recommend that P09 proof-of-work runs **in parallel** with P02–P08 rather than after them | strictly sequential P01→P11 | cutoff ~30 h away (S-001); PoW alone needs 2–4 h per track | a sequential schedule leaves little or no build time | orchestrator rejects; then I follow sequence and log the risk |
| D-04 | Never use cached fetches for live competition pages | cached fetches | IR-003 / SOURCE_VALIDATION (two stale caches seen) | stale data already misled once | — |
| D-05 | Snapshot and hash all rule files for change detection | re-read ad hoc | Verification Rule 2 | cheap and deterministic | — |

## P02 additions (2026-11-21, P02 v1.0) — P01 rows above are kept unchanged as history

| ID | Decision | Alternatives | Evidence | Reason | Reconsider if |
| --- | --- | --- | --- | --- | --- |
| D-06 | **Supersedes D-02:** work only on RWX Blast Radius | keep three tracks open | P02 directive "Our competition selection is FINAL" | orchestrator decision; D-02 stays as history | never in this programme |
| D-07 | Reimplement the scorer from SCORING.md text (`tools/ref_scorer.py`) instead of running the kit's `score.py` | run `score.py` | P02 boundary "Do not execute the competition starter archive" | independent oracle; enables cross-check later | P09: compare both on ≥ 1000 random outputs |
| D-08 | **Corrects the pre-P01 blueprint (line 246):** no edit-kind-keyed priors, mutation-result tables or trained (patch→tests) models ship. The synthetic corpus is used only for evaluation and for a few global thresholds | fit priors per (edit kind, coverage distance) | RQ-25 wording "from a kind of edit"; 06 P3–P5 | disqualification risk outweighs a few seconds of gain | organisers confirm in writing that a technique is allowed |
| D-09 | Maps keyed by test **id**; read the mounted tests.json at run time and translate to numbers | ship numbers | U-01 | numbering may differ between sets | — |
| D-10 | The packer is "fill to max load": choose the worker count explicitly; add 0-ms tests and likely extras into free capacity | minimal set, fixed 8 workers | 02 §5 (formula); `tools/sensitivity.py` | strictly dominates minimal packing at equal cost | — |
| D-11 | Never output empty for an unparseable or unknown change; fallback ladder file → package → full suite | empty on doubt | 05 §5.5; 300 s vs 36.8 s | the asymmetric penalty | — |
| D-12 | Submit a strong, compliant final candidate early; set the final commit explicitly | wait for the best | RQ-32 (1 s tie → earliest) | earlier submission wins inside the tie band | — |
| D-13 | Deterministic selector (no RNG, no clock budgets) | adaptive time budgets | 02 §2 (median of 3) | stable simulated cost across runs | — |

### P03 additions (2026-11-21 ~10:27 UTC; D-01..D-13 unchanged)

| ID | Decision | Alternatives | Evidence | Reason | Reconsider if |
| --- | --- | --- | --- | --- | --- |
| D-14 | The product-critical path (map builder, corpus labeller, output validator) gets priority over development-agent infrastructure; none of that infrastructure ships in the image | build the full agent stack first | 09/05 §5 (≈29.7 h, ≤29 practice slots); 11 Q6; V2 rule | the infrastructure is cost without score | the orchestrator assigns build ownership differently |
| D-15 | Clarifies D-08: **offline** mutation validation is allowed and required; only **shipping** mutation-outcome / edit-kind tables stays excluded | drop D-08; keep D-08 vague | 09/06 §3 (public use of mutation harnesses for validation); 09/11 | the held-out corpus is the only final proxy | organisers state otherwise |
| D-16 | The primary Phase 2 selection metric is misses on a held-out corpus with new change kinds; sample and practice score come second | optimise practice score | 09/06 §4, 09/09 F-1..F-5 | practice rank is a weak final predictor | — |
| D-17 | Refines D-13 (does not supersede it): deterministic by default. Score-time dynamic verification may be tested only as E-P3-3, with include-on-timeout semantics and identical selections over 5 runs under `--cpus 2` as the adoption gate | ban dynamic verification; adopt it now | official allowance (S-004/S-036); 09/10 O-3; 09/11 | potential precision and robustness gain; nondeterminism risk | E-P3-3 fails its gate |
| D-18 | Board/competitor figures are always cited with retrieval time. No first-place probability is assigned to any team | — | V2 protocol; P03 §3 | — | — |

### P04 additions (2026-11-21 ~10:50 UTC; D-01..D-18 unchanged)

| ID | Decision | Alternatives | Evidence | Reason | Reconsider if |
| --- | --- | --- | --- | --- | --- |
| D-19 | The product is a stdlib-only selector plus precomputed data maps keyed to eb11aec code locations; no development tool, skill, model or graph tool ships | ship Graphify / pytest-based selector / LLM component | 10/C-1..C-14; 08/06; E-P4-1 | lowest run-time CPU, no network/deps at run time, clear compliance | a necessity test (10 §B) passes for a specific dependency |
| D-20 | Graphify is dev-time exploration only (AST mode, no LLM); product maps come from our own deterministic stdlib builder | Graphify graph as product input; Understand Anything | E-P4-2 (2,632 INFERRED edges, 6.9 MB) vs E-P4-1 (75 KB) | INFERRED edges are not explainable; size/cost | never for INFERRED; E-P4-6 fails → drop Graphify |
| D-21 | Primary harness = Claude Code (subagents with worktree isolation, PreToolUse deny hooks) + a different-family reviewer (Codex CLI or API); DeepSeek Harness, Hermes Agent and ECC rejected | multi-harness; DSH; Hermes; ECC | S-071, S-073, S-076, S-077; 06 | one loop, verified features; DSH is a developer preview with breaking changes | T0 checks fail (14) |
| D-22 | Skill set per 02: ACTIVATE Karpathy, Graphify; ADAPT Superpowers, Ponytail, gstack review prompts, Headroom (optional), Diagram Design; REFERENCE Anthropic Skills; all others ignored/rejected | install all 30 | 02 CSV; S-040..S-069 | only skills mapped to a measurable task | a skill shows a measured benefit in Phase 2 |
| D-23 | Mac (Apple Silicon) = correctness and amd64 container checks under emulation; CPU timing only on native x86 (GitHub-hosted x64 runners); labels produced on arm64 are checked by re-labelling a 10 % sample on amd64 (E-P4-8) | time on the Mac | S-079, S-080, S-081, S-092 | emulation distorts timing | E-P4-8 disagreement > 0 → x86-only labelling |
| D-24 | Models are routed by task class (03), different-family review of every gated diff, E-P4-3 calibration; no majority voting — disagreements are settled by an experiment | voting / single model for all | V2 + P04 rules; 03 | voting does not measure correctness | — |
| D-25 | Seven agents (A1–A7) with path ownership, separate git worktrees, interfaces frozen at DAG node N2, A1 sole merger, A6 holds the blind held-out split | free-for-all; fewer agents | 04; S-076 | avoids edit conflicts and evaluation leakage | E-P4-7 shows no parallel gain → reduce to 3–4 agents |

### P05 additions (2026-11-21 ~11:40 UTC; D-01..D-25 unchanged; detail in 11/)

| ID | Decision | Alternatives | Evidence | Reason | Reconsider if |
| --- | --- | --- | --- | --- | --- |
| D-26 | No third-party RTS code in the product; NameRTS/testmon/Ekstazi ideas re-implemented independently in stdlib and cited in the README | vendor NameRTS (Apache-2.0) or BabelRTS (GPL-3.0); depend on testmon (MIT) | 11/13 licence audit (GitHub API 11:09Z); D-19 | Apache notice terms and GPL copyleft conflict with a plain MIT release; dependencies are not stdlib | the organisers confirm that Apache-2.0 components with notices are acceptable AND a component is needed |
| D-27 | Adoption gate for every selection component: 0 misses in its blind held-out stratum (E-P5-Q1) and positive cost gain (E-P5-Q2) | adopt on literature evidence | 11/09, 11/12 (Java/other-project results do not transfer) | the 300 s cliff dominates; paper results are from other languages and projects | never relaxed for safety |
| D-28 | Worker assignment = LPT with k chosen per commit over 1..8 (never fixed 8); empty selection → 0 workers | fixed k = 8; fixed k = 4 | E-P5-5 (k = 8 optimal in 0/2,400; run-all best k = 4); Graham 1969 | exact model of the score; negligible CPU | the scorer changes away from recorded durations |
| D-29 | Primary design candidate = C3 hybrid (coverage backbone + checksums + shared-variable/registry/add-remove rules + fixture map + fallback); NameRTS is design input, not the algorithm | full NameRTS port; pure static; pure coverage | E-P5-2b, E-P5-3/3b, E-P5-4; B12 | measured sqlglot safety holes are specific and closable; unpruned name graphs saturate | E-P5-Q1/Q2 falsify H-04/H-05 |
| D-30 | No prioritisation/ML/history component in the product; ranking only for slack filling (A7) or certified dropping | TCP techniques from B22; learned selection (B23) | 11/11; 08/06 P1–P5 | order is irrelevant to the score; history unavailable; P5 is treated as prohibited | the organisers explicitly allow learned models |

### P06 additions (2026-11-21 ~12:51 UTC; D-01..D-30 unchanged; detail in 12/)

| ID | Decision | Alternatives | Evidence | Reason | Reconsider if |
| --- | --- | --- | --- | --- | --- |
| D-31 | No graph engine: `ops/phase2_taskgraph.json` + `taskgraph.py` (stdlib, 168 lines) + git as the state store | LangGraph / workflow engine / agent teams task list | E-P6-3 (20 nodes, 6/6 seeded faults, 1/1 illegal transition, deterministic); S-155 | a 20-node static DAG has no runtime branching | the DAG needs dynamic re-planning > 2 times |
| D-32 | ≤ 3 concurrent workers, subagent depth 1, ≤ 2 concurrent full test runs, enforced by resource tokens | CC defaults (20 concurrent, depth 3); one agent per node | E-P6-3 (16.0 h plateau from cap 3); E-P6-4 (2.07 GB per run); S-130 | more agents add no makespan gain and cost tokens/RAM | actual durations change the critical path (U-P6-10) |
| D-33 | Tests and objective checks decide; no vote or debate; cross-family model review is advisory only | majority vote; multi-agent debate; MoA | S-160, S-162, S-163, S-165, S-168 | correlated errors and self-preference; debate gains reduce to voting | a reproducible RWX experiment shows review catches misses tests do not |
| D-34 | Product boundary CI test: the submission tree contains no dev-layer files (agents, hooks, skills, ops, model SDKs) | manual review | 12/15; D-19 | prevents dev infrastructure from shipping | — |
| D-35 | Skill registry = 4 Superpowers SKILL.md copied at pinned blobs + 4 own skills; no plugins, no MCP servers | install Superpowers plugin; load all 30 | E-P6-2; 05 CSV; S-132, S-144 | plugin adds a SessionStart hook; supply-chain surface | — |
| D-36 | Exactly 2 hooks (`guard.py` PreToolUse blocking guard; `log_event.py` fail-open event logger); any new hook/plugin/MCP needs A1 approval and a recorded test | more hooks; none | S-131; 12/06 | minimal executable surface | the guard proves unreliable for Bash writes (U-P6-02) |
| D-37 | Harness roles: Claude Code primary; Codex reviewer as a separate read-only process; Grok Build fallback only; Hermes/DSH patterns only; CC agent teams rejected | Hermes or DSH as harness; agent teams | 01; S-137, S-146, S-149, S-150 | documented controls; DSH self-declared not production-ready; teams experimental | T0 checks fail (17) |
| D-38 | Memory of record = git main (+ ops/ files); CC auto memory off; CLAUDE.md < 200 lines | auto memory; vector memory; Claude-Mem | S-133, S-157, S-158 | reviewable, versioned, no silent drift | — |
| D-39 | Permission/sandbox settings: bypass mode disabled, `sandbox.failIfUnavailable`, `allowUnsandboxedCommands: false`, deny rules for secrets/push/network, never `claude -p` without `--bare` in third-party trees | defaults | S-134, S-135, S-138 | defaults fail open and run untrusted hooks | — |
| D-40 | Move DAG node N4 from A3 to A5 (A3 reviews) | keep P04 assignment | E-P6-3 what-if (makespan 16.0 → 14.75 h = critical path) | removes an owner bottleneck | A5 lacks capacity at T0 |
| D-41 | Reliability ledger: record only objective outcomes (test pass, gate pass, reverts); change routing only after n ≥ 3 outcomes and with A1 approval | reinforce every past action; no learning | 12/13; S-164 | learn reliable workflows without self-reinforcing errors | — |

### P07 additions (2026-11-21 ~13:25 UTC; D-01..D-41 unchanged; detail in 13/)

| ID | Decision | Alternatives | Evidence | Reason | Reconsider if |
| --- | --- | --- | --- | --- | --- |
| D-42 | Preferred hypothesis CPX-1 = coverage backbone + rules R1–R8 + T1 no-op + evidence tiers + LPT/k-sweep/slack fill + gated XC-lite (13/17) | static-only (B), NameRTS graph (C), incremental hybrid (G), run-all | 13/01 matrix; E-P7-1..4; S-174 quotes | each component targets one score lever; smallest design that keeps them | X-01/X-02/X-09 outcomes (13/17 H) |
| D-43 | Execute-to-certify ships only as XC-lite (all-pass → `[]`), only when no heavy candidate, only after X-01 shows 0 false passes over ≥ 448 certifications and ≤ 0.1 s/commit CPU on amd64 | XC-full; no XC; XC on every commit | E-P7-3, E-P7-3b, E-P7-4; S-174 ("allowed and charged") | the 300 s cliff vs ~2 s gain per harmless commit | X-01 results |
| D-44 | Every in-box child asserts `sqlglot.__file__` is inside the overlay; subprocess/ProcessPool/flaky tests are XC-ineligible | trust sys.path order | E-P7-3b (pytest imported the original tree) | silent fidelity loss observed | — |
| D-45 | T1 `[]` only if AST+bytecode identical, parsed from bytes, no other file changed and no test reads the changed source as data | "comments are harmless" | S-174 caveat; test_typing.py:56–60 (S-185) | official caveat plus a real source-reading test | X-06 |
| D-46 | No probabilities are estimated from the 30 samples; tiers by evidence type; thresholds only from exact score arithmetic | per-test or per-kind P(fail) | E-P7-4; P05 09 §3 | uncalibratable on 30 commits and close to the prohibited tables | a ≥ 448-commit blind corpus exists — and even then only global constants (A7) |
| D-47 | "Incremental" cross-commit state is dropped; one process per batch with sharded, lazily loaded maps | incremental RTS state | SCORING.md: every patch is against the pinned commit | no chain of revisions exists | rules change |
| D-48 | Erratum: the NameRTS title is "Names Are All You Need: Effective and Safe Regression Test Selection for Python"; P05 text preserved, corrected here | overwrite P05 | S-181, S-182 | preserve history; fix the citation | — |

### P08 additions (2026-11-21 ~13:46 UTC; D-01..D-48 unchanged; full register with all fields in 14/01)

| ID | Decision | Alternatives | Evidence | Reason | Reconsider if |
| --- | --- | --- | --- | --- | --- |
| D-49 | PRIMARY = CPX-P: coverage backbone + rules R1–R8 + T1 + tiers + L1/L2/L3 widening + k-sweep packer; XC-lite OFF | file-level, static import, NameRTS port, CPX-1 + XC | S-174, E-P8-1/2, P05 | every scoring lever with runtime lookups only; not benchmark-validated | X-02 misses that are not rule bugs |
| D-50 | BACKUP = CPX-B: no name graph or def BFS; class/module edits → users(C)/file users; same packer | file-level + run-all as backup | VF evidence sources only | removes the least-proven parts | backup also misses → widen strata |
| D-51 | Offline committed maps; Dockerfile clones sqlglot at the pinned commit + hash verify; coverage in docker build officially permitted but rejected | maps in build; runtime maps | S-186 | determinism under the final rebuild | clone failures (R-55) |
| D-52 | zlib binary bitsets + compact JSON; no pickle/marshal/SQLite | JSON lists, pickle, SQLite | E-P8-1 | 221 KB, 0.01 s decode vs 487 KB, 0.24 s | decode > 5% of budget (X-04) |
| D-53 | Layered acyclic modules L0–L5, stdlib only | frameworks, registries | design; X-14 | no cycles (P08 §5) | never for cycles |
| D-54 | Internal error → that commit's RUN_ALL line; FATAL → exit 2, empty stdout; never invalid output | partial output | S-186 300 s penalty | run-all is always valid | scoring change |
| D-55 | Correction of P07's T3 cap: replaced by widening ladder + superset guard + Δ/300 framing (P07 text preserved) | keep the cap | E-P8-3 | cap never binds under optimal packing | penalty change |
| D-56 | Zero-ms fill (94 tests) + slack fill within the makespan | none | E-P8-3 | safety at no makespan cost | scorer charges per test |
| D-57 | Erratum: P07 "≈26k unique bitsets" was a row count; real 6,958 line / 2,414 function | — | E-P8-1 | correction | — |
| D-58 | Module/class-level coverage lines are not selection evidence; import-time readers widen to class users | use them | E-P8-1 (18,721 empty-context hits) | uninformative under one pytest process | per-test import contexts |
| D-59 | Two repos (rwx-dev private, rwx-blast-radius public) linked only by an export allowlist | one repo + .dockerignore | V2 rule | leak is one mistake away otherwise | rules require one history |
| D-60 | Unmapped tests always included | exclude | 6 tests, 0.494 s | cheap insurance | cost > 1 s |
| D-61 | Entrypoint python -I -B + compileall + explicit sys.path | default | S-190, E-P8-2 | isolation, read-only image | base image change |
| D-62 | No multiprocessing in the selector | parallel analysis | E-P8-2 (0.44 s/30 commits) | CPU charged anyway | X-04 > 5 s for 90 commits |
| D-63 | Agent ownership (14/16) + 27-task DAG validated by taskgraph.py | ad-hoc | E-P8-4 | deterministic orchestration | progress deviates > 2 h at G1 |
| D-64 | 120 s wall-clock valve → RUN_ALL for remaining commits; exception to D-13, error containment only | none | S-186 (3 min batch) | protects the whole run | X-04 worst case |

### P09 additions (2026-11-21 ~14:05 UTC; D-01..D-64 unchanged; rules in 15/15)

| ID | Decision | Alternatives | Evidence | Reason | Reconsider if |
| --- | --- | --- | --- | --- | --- |
| D-65 | Erratum: P08 19 reused X-10 for "total score vs starter"; that experiment is X-16. P07 X-10 stays "end-to-end determinism and limits" (P07/P08 text preserved) | keep the duplicate | 13/15 vs 14/19 | unambiguous IDs in the ledger | — |
| D-66 | The product never emits empty workers; recorded as hygiene, not an official rule (the scorer drops empties) | treat as a rule | SCORING.md | brief claim corrected | — |
| D-67 | No differential probing of the practice board to infer hidden labels | probe submissions | README rules (spirit of the no-lookup rule) | compliance + no information leak into rules | organisers explicitly allow it |
| D-68 | Architectures ranked by misses on held-out first, then official total; precision/recall diagnostic only | F1, recall | SCORING.md (300 s per miss) | the official score is the objective | — |
| D-69 | A rule narrows below L1 only with M = 0 on n >= 30 held mutants in its stratum and every UA covered; otherwise widen to L1 | ship unvalidated rules | 15/04 | rule-of-three bound | labelling throughput allows larger n |
| D-70 | Keep a component only if removing it raises M, or M does not rise and delta total < -eps (eps = max(1 s / 60 commits, 2 sigma)); ties to the simpler system | keep everything | 15/06 | no unmeasured complexity | — |
| D-71 | Output order from explicit sorting only; no str-keyed set/dict iteration decides order or ties | rely on PYTHONHASHSEED | E-P9-4 | -I ignores the seed | — |
| D-72 | An empty or hunk-less patch is L3 (RUN_ALL) | `[]` via a literal T1 reading | 15/11 AD-02 | nothing official promises it is harmless | official clarification |
| D-73 | P09 acceptance gates are named AG1-AG7; P08 G1-G3 milestones keep their names | reuse G1-G7 | 14/19 vs 15/12 | avoid ID collision | — |
| D-74 | XC-lite stays OFF by default: the X-01 target of >= 448 broken commits is likely unreachable in the window (labelling ~103 s per mutant) | plan to enable it | 15/13 labelling budget; E-P5-4 | evidence cannot be produced in time | LB-01 throughput much higher than estimated |
| D-75 | UE-06 erratum: sqlglot @ eb11aec has 0 lru_cache/@cache uses, so the decorator default detects nothing; X-07 shuffled coverage is the detector (P08 text preserved) | keep the default | rg on /tmp/br/sq | the default was empty | — |
