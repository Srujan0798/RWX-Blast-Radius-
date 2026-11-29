# Risk Register — Agent CPX

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-01 | Research protocols consume the time needed to build; ~30 h remain for 10 protocols plus implementation | High | Fatal | D-03: run PoW in parallel; time-box each protocol (≤1 h), with an explicit build start | Orchestrator |
| R-02 | Team not eligible (current-student school email), more than 2 people on the team, or no MIT license | Unknown | Fatal | team confirms in P02; add LICENSE to every repo | Team |
| R-03 | My sandbox (py3.14, no Docker) differs from official images | Medium | Medium | tag every result by environment; rerun key results in the official image on the Mac | CPX |
| R-04 | Apple Silicon emulation distorts timing (Shopping, Mech) | High | Medium | treat Mac timings as correctness-only; use official practice runs for speed | Team |
| R-05 | Stale cached web data | Medium | Medium | uncached fetches (D-04) | CPX |
| R-06 | Seven agents duplicate the same reproduction work | Medium | Medium | publish the IR index to the orchestrator; I own reproduction | Orchestrator |
| R-07 | Hourly submission caps (1/2/4 per hour) make server feedback scarce; rejected submissions count | High | Medium | rely on exact local scorers where they exist (Blast Radius, Shopping); validate locally before submitting | Team |
| R-08 | Practice board misread as a final ranking | Medium | Medium | IR-003: practice ≠ final on all three tracks | All |

## P02 additions (2026-11-21) — P01 rows above kept unchanged

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-01u | Update to R-01: ~29.8 h remain at P02 close; P02 itself took about 10–15 min of wall time | High | Fatal | D-03 still recommended: start the map/harness build in parallel now | Orchestrator |
| R-02u | Update to R-02: eligibility still unconfirmed | Unknown | Fatal | user confirms student status, team ≤ 2, MIT license | User |
| R-09 | Unknown labelling timeout; performance-only regressions can fail heavy tests | Medium | 300 s per miss | treat perf-sensitive edits as able to break heavy tests; U-02 | CPX |
| R-10 | Compliance ambiguity (mutation tables, trained models) → disqualification after "top entries are read" | Medium if used | Fatal | D-08; COMPLIANCE.md; rebuild scripts for all maps | All |
| R-11 | Unseen change kinds in the final (renames, deletions, test/conftest/setup edits) | High | 300 s each | robust parser (03 §3.2); corpus with ≥ 12 kinds; fallback ladder D-11 | P05/P09 |
| R-12 | Library output on stdout (warnings, prints) rejects the run | Medium | whole submission rejected | dup2 stdout → stderr; validator (04 §4.2) | P09 |
| R-13 | Nondeterministic selection shifts the median | Low | seconds | D-13 | P09 |
| R-14 | Coverage blind spots (spawn processes, attribute/dict reads, class bodies, fixture names) | High (seen in pre-P01) | 300 s each | static maps + class/module expansion; in-process optimizer pool at map time | P05/P09 |
| R-15 | Rebuild drift in the final (unpinned dependency) | Low | entry scores nothing or changes | base image by digest; lockfile; no build-time network beyond allowed hosts | P10 |

### P03 additions (2026-11-21 ~10:27 UTC; earlier rows unchanged)

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-16 | Practice overfit: tuning to ≈40 practice commits and the misses count | High | 300 s per final miss | D-16; pre-registered practice submissions (09/10 O-6) | All |
| R-17 | Sample/practice/final divergence: sample-clean entries miss on hidden commits (public 139.7 → 1620.7 case) | High | 300 s each | held-out corpus with new kinds (E-P3-1) | P05/P09 |
| R-18 | Public-repo exposure: our design can be read or copied once public ("github can get scooped") | Medium | loss of edge, not score (the later duplicate is disqualified) | push to the public repo shortly before the first submission; submit early; keep README factual but brief | Team |
| R-19 | Deadline queue surge: late demand ≫ p95 capacity; one entry in flight per team | Medium | final pick not scored in time / lost practice slot | freeze the candidate by Sun ≈10:00 UTC (proposal); D-12 | Orchestrator |
| R-20 | The top-5 approaches are unknown; we may underestimate them | High | strategic misjudgement | assume the top is at least as strong as the best public design (09/11 Q3) | CPX |
| R-21 | Dynamic verification adds CPU/time nondeterminism → median shifts, possible misses on budget expiry | Medium if adopted | seconds to 300 s | D-17 gate; include-on-timeout | P09 |

### P04 additions (2026-11-21 ~10:50 UTC; earlier rows unchanged; detail in 10/13)

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-22 | Listed skill/harness/model not actually available on the team Mac or account | Medium | lost setup time | 30-min T0 checks; plain git fallback | A1 |
| R-23 | Supply chain: unpinned `npx`/`curl \| bash` installers and MCP servers run arbitrary code | Medium | secret leak / tampering | pin versions; install only adopted items; review | A1 |
| R-24 | Telemetry/data exposure of strategy (e.g. Claude-Mem) | Low–Medium | edge loss | reject; no third-party memory | A1 |
| R-25 | Emulated amd64 timing mistaken for scorer timing | Medium | wrong CPU trade-offs | D-23 | A5 |
| R-26 | arm64 vs amd64 label disagreement | Low–Medium | corrupted corpus | E-P4-8 | A6 |
| R-27 | Graphify INFERRED edges leak into product maps | Low | compliance + accuracy | C-13; stdlib-only builder | A2/A3 |
| R-28 | Parallel agent edit/schema conflicts | Medium | lost hours | D-25 | A1 |
| R-29 | Review theatre without measurable change | Medium | time sink | findings must change a test or rule | A1/A2 |
| R-30 | Harness churn / breaking changes | Low (primary) | broken loop | freeze version at T0 | A1 |
| R-31 | Labelling compute exceeds the window | Medium | weaker zero-miss evidence | stratified corpus; measure in hour 1 | A6 |

### P05 additions (2026-11-21 ~11:40 UTC; earlier rows unchanged; detail in 11/09 and 11/17)

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-32 | Maps or checksums recorded on Python 3.14 (sandbox/Mac) differ from the 3.13 runtime | High (3.14 `__annotate__` measured) | silent misses | build all maps inside python:3.13-slim at image-build time; E-P5-Q4 | A5 |
| R-33 | Static import map misses lazy dialect loading | High (38/60 test files measured) | misses on dialect edits | explicit registry edges (TX-05) + dynamic import-time sets | A3 |
| R-34 | Import-time/class-table edits attributed to no test by coverage | High (28.7% of lines measured) | misses on table edits | shared-variable rule (TX-04) or conservative attribution | A3 |
| R-35 | Nondeterministic or state-sharing tests cause misses unrelated to selection | Unknown | 300 s per event | E-P5-Q6 repeated/reordered baseline runs | A6 |
| R-36 | Over-trusting paper-reported numbers from other languages/projects | Medium | wrong design choice | D-27 gate; evidence classes in 11/12 | A2 |
| R-37 | Checksum no-op rule judged as a prohibited "edit kind → tests" table | Low–Medium | disqualification risk | document as computed semantics (A5); ask the organisers (U-P5-07) | A1 |

### P06 additions (2026-11-21 ~12:51 UTC; earlier rows unchanged; detail in 12/12, 12/13, 12/18)

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-38 | sqlglot `tests/test_generator.py::TestGenerator::test_generator_memory` (Trino subtest; tracemalloc delta 212500 not < 1024) failed 3/3 serial runs, passed 4/4 concurrent runs on the sandbox; nondeterministic, cause unknown | Measured (sandbox only) | wrong labels/ground truth around generator code | N13 repeated runs in the target image (E-P5-Q6); treat as always-selected when generator code changes (HYPOTHESIS) | A6 |
| R-39 | Harness version drift / auto-update changes behaviour mid-event | Medium | broken hooks/settings | pin versions at T0; install via Homebrew, which the CC overview says does not auto-update (S-145 overview.md); re-run T0 checks after any upgrade | A1 |
| R-40 | Skill/plugin supply-chain code (hooks, scripts) executes on the dev Mac | Medium | compromise / drift | copy only SKILL.md at pinned blobs; no plugins/MCP (D-35, D-36) | A1 |
| R-41 | `claude -p` without `--bare` runs a project's hooks and `.mcp.json` even in untrusted folders | Medium | untrusted code execution | never run it in third-party trees (D-39) | A1 |
| R-42 | Sandbox gaps: file tools, MCP and hooks run outside the shell sandbox; ~/.ssh readable by default; fails open without `failIfUnavailable` | Medium | secret exposure | denyRead rules; failIfUnavailable; T0 self-test (S-135) | A1 |
| R-43 | Token/quota exhaustion (multi-agent ~15x, teams ~7x, vendor-reported) | Medium | stalled work near deadline | ≤ 3 workers; ops/costs.csv; Grok fallback; manual path | A1 |
| R-44 | Correlated model errors and judge self-preference make review look stronger than it is | High | undetected misses | tests decide (D-33); cross-family review only advisory | A6 |
| R-45 | Control-plane overhead exceeds its value | Medium | lost hours | cap infrastructure at 1.25 h; fallback = manual task list | A1 |
| R-46 | Codex subagents inherit parent permissions | Medium | reviewer gains write access | run reviewer as a separate read-only process; no Codex subagents | A1 |

### P07 additions (2026-11-21 ~13:25 UTC; earlier rows unchanged; detail in 13/16)

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-47 | pytest rootdir prepend makes in-box runs test the unpatched code (observed, E-P7-3b) | High if unmitigated | false `[]` → 300 s | D-44 assertion; unittest runner or importlib mode; X-01 | A6 |
| R-48 | in-box verdict ≠ grader verdict (runner, env, subprocess, ProcessPool, timeouts) | Unknown | false `[]` | XC-lite only; ineligible classes; X-01 | A6 |
| R-49 | the T1 no-op rule is wrong for some comment/docstring edit (official caveat) | Low–Medium | false `[]` | D-45; X-06 | A6 |
| R-50 | heavy tests leak into the max load through coverage of hot paths | Medium | up to +28.8 s per commit | finer evidence for heavy tests (N-2); X-03 | A3 |
| R-51 | council correlation: three same-family designers (cross-family spawns failed) | High | shared blind spots | evidence-gated decisions; self-challenge (13/17 G); cross-family review in Phase 2 if available | A1 |
| R-52 | XC CPU exceeds its gain on amd64 or with a different commit mix | Medium | net loss of several seconds | selective XC; partial re-import (N-3); turn off if net negative | A3 |
| R-53 | practice/final commit mix differs from the samples | Unknown | architecture ranking changes | D+E+F stays competitive without XC; learn from our own submissions | A1 |
| R-54 | citation errors persisting across protocols (NameRTS title since P05) | Low | traceability | re-verify titles at the primary page when cited (D-48) | A6 |

### P08 additions (2026-11-21 ~13:46 UTC; earlier rows unchanged; detail in 14/13, 14/17, 14/20)

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-55 | GitHub clone of the pinned commit unavailable during the final rebuild | Low | build failure = no final score | retry in Dockerfile; vendoring fallback (UE-08) | A7 |
| R-56 | coverage blind spots (subprocess, multiprocessing, exec) or heavy tests leaking into selections | Medium | misses (300 s) or +28.8 s | coverage process patch (S-191); X-12; flags → widening | A5 |
| R-57 | import-time widening too broad | Medium | score cost, not safety | X-09 fallback share; primary vs backup comparison | A4 |
| R-58 | memoized / once-executed lines attributed only to the first test | Medium | misses | shuffled pass flags (X-07); R1b widening | A5 |
| R-59 | M2 hunk applier differs from git apply semantics | Low | wrong regions → misses | X-13; mismatch → RUN_ALL | A7 |
| R-60 | tests.json id drift or staleness relative to the maps | Low–Medium | wrong selections | UE-07 threshold → DEGRADED_NO_MAPS → RUN_ALL; unmapped always included | A7 |
| R-61 | dev infrastructure leaking into the submission repo | Low | rule violation | export allowlist + X-14 + G3 | A2 |
| R-62 | Phase 2 schedule: cap-3 makespan 21.0 h vs 20.5 h to freeze (estimates) | Medium | late or untested final | BACKUP at G2; K20/K22 optional; cap 4 for non-test tasks | A1 |

### P09 additions (2026-11-21 ~14:05 UTC; earlier rows unchanged; detail in 15/13, 15/16)

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-63 | ref_scorer differs from score.py on some input | Low | wrong local scores; undetected rejects | AG2.6 diff on the E-P9-2 corpus + all outputs; 4,301-digit case fixed | A7 |
| R-64 | SYN mutants unrepresentative of the hidden final commits | Medium | misses not seen in validation | 16 GC strata + DY catalogue; UA rows widen to L1; S30 kinds covered | A6 |
| R-65 | labelling cost (~103 s per full suite, sandbox) limits held-out n; temptation to label with a partial suite (circular) | High | weak bounds (n ~100-200 -> <= 1.5-3%) | LB-01 throughput first; full-suite labels only; report bounds | A6 |
| R-66 | held-out leakage (rules tuned on held data) | Medium | overstated safety | different seed and weights; use each held batch once; DEV/HELD tags (ER-5) | A2 |
| R-67 | no native x86 host for CPU measurements | Medium | CPU unknown until the board | GitHub Actions x64 runner; board median as a coarse check | A7 |
| R-68 | underpowered strata force L1 widening broadly | Medium | higher simulated cost, not misses | prioritise strata with many sites; accept the cost | A4 |
| R-69 | /data/tests.json missing or malformed (UE-17) | Very low | no valid selection possible | defensive exit + stderr; decide before AG2 | A7 |
