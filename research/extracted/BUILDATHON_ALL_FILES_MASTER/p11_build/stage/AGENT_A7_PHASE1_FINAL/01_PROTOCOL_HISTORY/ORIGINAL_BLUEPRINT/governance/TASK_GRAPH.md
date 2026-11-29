# TASK_GRAPH — RWX Blast Radius Sprint

**Owner key:** SA = Strategic Architect · RL = Research Lead · TDM = Technical Decision Maker · AR = Adversarial Reviewer · PA = Pod A (Maps & Statics) · PB = Pod B (Selector & Scheduler) · PC = Pod C (Eval & Infra)

Statuses: PENDING → IN_PROGRESS → DONE / BLOCKED. A task is DONE only when its acceptance evidence is recorded in BENCHMARK_LEDGER or a gate memo.

## Phase 0 — Ignition (T0+0h → T0+2h)

| ID | Task | Owner | Depends | Status |
|---|---|---|---|---|
| T-0.1 | Download + unpack starter kit (selector, 30 commits, ground truth, local scorer, tests.json) | PC | — | PENDING |
| T-0.2 | Run provided selector through local scorer; submit unchanged | PC | T-0.1 | PENDING |
| T-0.3 | linux/amd64 parity container (--platform linux/amd64, 2 cores, user nobody, 64 MB /tmp) | PC | T-0.1 | PENDING |
| T-0.4 | Initialize ledgers; record D-0001/D-0002/D-0003 | SA | — | DONE (this file set) |
| T-0.5 | Resolve OV-2 (tests.json schema); output serializer v0 | PA | T-0.1 | PENDING |

**Gate G0:** valid submission recorded; scorer runs end-to-end.

## Phase 1 — Ground Truth (T0+2h → T0+6h)

| ID | Task | Owner | Depends | Status |
|---|---|---|---|---|
| T-1.1 | E0 parity: local scorer reproduces official 1614.1 s within 2% | PC | T-0.2, T-0.3 | PENDING |
| T-1.2 | E1 per-commit full-suite cost table (30 commits) | PC | T-1.1 | PENDING |
| T-1.3 | Resolve OV-1 (batch order) and OV-3 (CPU accounting) | PC | T-1.1 | PENDING |
| T-1.4 | Ground-truth fixture: per-commit failing tests + change-type labels | RL | T-0.1 | PENDING |
| T-1.5 | Mode 3 survey kickoff: Ekstazi / STARTS / prioritization entries | RL | — | PENDING |

**Gate G1 (GO/NO-GO):** parity pass → proceed to H3 build; parity fail → fallback = improve provided selector with file-level heuristics, keep submitting.

## Phase 2 — Core Engine (T0+6h → T0+14h)

| ID | Task | Owner | Depends | Status |
|---|---|---|---|---|
| T-2.1 | E2 coverage map pipeline: tracer run at build, compact encoding, committed map (≤10 min build, repo ≤20 MB) | PA | T-1.4 | PENDING |
| T-2.2 | Import/symbol graph (T2 tier source) | PA | T-2.1 | PENDING |
| T-2.3 | Selector v1: T1 coverage-delta + T2 static closure | PB | T-2.1, T-2.2 | PENDING |
| T-2.4 | Budget capper (6.0 s busiest worker) + LPT balancer + k* = round(sqrt(T/2)) | PB | T-2.3 | PENDING |
| T-2.5 | E3 evaluation on 30-commit ground truth (target ≤250 s, 0 misses) | PC | T-2.4 | PENDING |
| T-2.6 | Golden-file output tests (one JSON line per commit, ≤8 workers, no dupes) | PB | T-2.3 | PENDING |

**Phase exit:** v1 ≤ 250 s with 0 misses on practice set.

## Phase 3 — Unseen Hardening (T0+14h → T0+22h)

| ID | Task | Owner | Depends | Status |
|---|---|---|---|---|
| T-3.1 | Synthetic commit generator (mutations: operator/constant, import deletion, docstring, fixture, conftest, comment-only) ≥50 commits | PC | T-1.4 | PENDING |
| T-3.2 | T3 safety rules (conftest scope, fixture users, docstring/doctest, import-integrity, packaging canaries) | PB | T-2.5 | PENDING |
| T-3.3 | E4 evaluation with T3 (target: miss rate ≤5% at budget, per-type table) | PC | T-3.1, T-3.2 | PENDING |
| T-3.4 | Margin/threshold tuning via global hyperparameters only | TDM | T-3.3 | PENDING |
| T-3.5 | Council of Kangs memo #1 (architecture review) | SA | T-3.3 | PENDING |

**Gate G2:** miss rate ≤5% on synthetic set at budget; council memo answered.

## Phase 4 — Economy & Freeze (T0+22h → T0+28h)

| ID | Task | Owner | Depends | Status |
|---|---|---|---|---|
| T-4.1 | E5 wall-clock compliance in parity container (batch <3 min, ≥20% headroom, CPU ≤15 s) | PC | T-3.3 | PENDING |
| T-4.2 | CPU profiling + map compression | PA | T-4.1 | PENDING |
| T-4.3 | Worker-count sweep vs k* formula; sensitivity table per hyperparameter | PB | T-4.1 | PENDING |
| T-4.4 | Adversarial worst-case diff suite + compliance audit | AR | T-3.3 | PENDING |
| T-4.5 | Council memo #2 + freeze decision | SA | T-4.4 | PENDING |

**Gate G3:** architecture frozen; tuning-only afterwards.

## Phase 5 — Submission Lock (T0+28h → cutoff)

| ID | Task | Owner | Depends | Status |
|---|---|---|---|---|
| T-5.1 | Repository hygiene: public, Dockerfile at top, ≤20 MB, no submodules/LFS, README compliance note | PC | T-4.5 | PENDING |
| T-5.2 | Best-candidate submission by Sun 19:30 IST; hourly buffer submissions after | PC | T-5.1 | PENDING |
| T-5.3 | Ledger close-out; final PROJECT_STATE + DECISION_LEDGER entries | SA | T-5.2 | PENDING |

**End state:** accepted submission on final board before Sun 21:30 IST / 16:00 UTC.
