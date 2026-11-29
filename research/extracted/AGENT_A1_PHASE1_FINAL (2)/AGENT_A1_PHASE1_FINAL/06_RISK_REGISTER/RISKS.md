# Initial risk register

| Risk ID | Risk | Likelihood | Impact | Early warning | Mitigation | Status |
|---|---|---|---|---|---|---|
| RSK-001 | Prematurely selecting RWX because prior agents favored it | Medium | High | Reports repeat same recommendation without new evidence | Maintain blind independent work through P08; require proof-of-work and falsification conditions | Open |
| RSK-002 | Comparing incompatible leaderboard metrics | High | High | Raw scores or run times compared across tracks | Normalize against each track's baseline and official metric; compare relative evidence only | Open |
| RSK-003 | Using stale live leaderboard/status data | High | Medium | Snapshot has no retrieval timestamp | Capture a fresh P03 snapshot with timestamp and metric definition | Open |
| RSK-004 | Mistaking supplied skill catalogue for installed/verified tools | High | Medium | Recommendation assumes repository behavior without inspection | Audit actual repository, version, license, dependencies and test before activation | Open |
| RSK-005 | Confusing development-time AI with permitted product runtime | Medium | Critical | Product architecture expects cloud model/network at scoring time | Separate dev-time and product-time architecture; verify offline constraints | Open |
| RSK-006 | Treating local Apple Silicon timings as competition-runtime truth | High | High | Track decision based on unadjusted local performance | Validate in linux/amd64 or official scorer as soon as possible | Open |
| RSK-007 | Over-investing in research/harness construction within fixed event window | Medium | Critical | More architecture documents than executable results | Use time-boxed research and discriminating proof-of-work gates in later protocols | Open |
| RSK-008 | Missing the actual submission cutoff due to timezone confusion | Low after correction | Critical | Using ceremony time or UTC incorrectly | Record 11:00 AM ET/EST = 16:00 UTC = 21:30 IST, Nov 22; recheck official page | Open |
| RSK-009 | Incomplete inspection of downloadable starter/rulebook files | High in P01 by design | High | Relying only on landing-page summaries | Download and inspect exact official starter assets in later authorized work/Phase 2 | Deferred |
| RSK-010 | MIT license or public repository obligations overlooked | Medium | High | External dependencies or pre-existing code with incompatible terms | Review official event license requirement and dependency licenses before integration | Open |


## P02 additions

| Risk ID | Risk | Likelihood | Impact | Early warning | Mitigation | Status |
|---|---|---|---|---|---|---|
| RSK-011 | RWX output validation has edge cases (UTF-8/BOM, exact keys, whole-number validation, duplicate tests, empty workers) | Medium | High | Locally accepted output rejected remotely | Implement validator directly from `SCORING.md`; property-test malformed cases | Open |
| RSK-012 | RWX miss penalty and unseen-change final make false negatives expensive | High | Critical | Practice misses >0 or heuristic depends on sample patch classes | Require recall-first safety validation and unseen-diff generalization in later work | Open |
| RSK-013 | Shopping strict parse/dedup/validation order differs from typical dataframe defaults | High | Critical | Fixture discrepancies, especially CRLF, earliest-invalid duplicate, Unicode digits | Implement rules literally; rule file overrides starter; test exact boundary cases | Open |
| RSK-014 | Shopping 60M final data can exceed 3-minute cap despite passing 1M/20M | Medium | Critical | Practice >60s or scaling is nonlinear | Measure scaling, memory, spill and worst partition before final | Open |
| RSK-015 | Mech checker passing may be mistaken for strategic success | High | High | Team relies on conformance result without match simulations | Separate conformance gate from 48-match strategy evaluation | Open |
| RSK-016 | Mech 50ms per decision with 1 CPU/512MB leaves little room for heavy runtime inference | High | High | p95/p99 latency near budget or jitter above 2% late threshold | Keep runtime policy deterministic/lightweight; profile on matching sandbox | Open |
| RSK-017 | Starter archives/schema/checker are uninspected | High | High | Local implementation assumes file structure or package behavior from page copy | Inspect exact archives, READMEs, schema and checker before product design in Phase 2 | Open |
| RSK-018 | MIT requirement conflicts with pre-existing proprietary code or dependencies | Medium | High | Code provenance or transitive license unclear | Inventory licenses and new-vs-prior code boundaries before public release | Open |
| RSK-019 | Practice scoring differs in stability/retest methodology across tracks | Medium | Medium | Small score differences drive selection | Follow track-specific repeat policy; avoid comparing absolute metrics across tracks | Open |


## P03 competitive-intelligence risks

| Risk ID | Risk | Likelihood | Impact | Evidence / early warning | Mitigation |
|---|---|---|---|---|---|
| P03-R01 | Only 50 score-bearing entries were exposed although page reports 218 teams | High (coverage limitation) | Medium | Rendered leaderboard extract ends after 50 entries | Label stats visible-only; retrieve fuller official board if possible. |
| P03-R02 | Practice leaders overfit the 30 sample commits | Medium | Critical | Final uses unseen changes | Optimize structural generalization and zero misses; test unseen-like categories in Phase 2. |
| P03-R03 | A missed failing test adds 300 s per commit | High consequence | Critical | Official scoring formula | Measure false negatives first; avoid unsupported aggressive omission. |
| P03-R04 | More workers increase 2 s overhead and CPU cost | Medium | High | Official worker formula | Exact scorer sweep from 1 to 8 workers. |
| P03-R05 | Public model-stack discussion creates false confidence in our own model council | High | Medium | Competitors publicly discuss multi-model/subagent use | Differentiate on verified selector quality and product score, not orchestration count. |
| P03-R06 | One-second final tie band and earlier-submission ordering disadvantage late near-ties | Medium | High | Official final ranking rule | Aim >1 s below best and preserve early valid submissions. |
| P03-R07 | Submission rate or queue conditions change | Medium | Medium | Status page is volatile; initial limit 1/hour | Recheck status before each submission; do not rely on current empty queue. |
| P03-R08 | Per-team score components and competitor timestamps are unavailable | High | Medium | Leaderboard shows total only | Do not infer misses/CPU/algorithm; rely on own scorer diagnostics. |


## P04 capability/resource risks

See `10_RWX_CAPABILITY_AND_RESOURCE_MAPPING/13_RESOURCE_RISK_REGISTER.md` for the expanded P04 risk matrix. High-priority risks added:
- Repository identity mismatch for ambiguous names (Caveman, GSD, OpenMontage, Humanizer).
- False confidence in graph and coverage completeness.
- Skill/harness instruction conflict and deadline-consuming migration.
- ARM64/QEMU timing not matching x86 scoring.
- Memory/context compression discarding exact scoring conditions.
- Third-party license/security and credential handling.


## P05 research-derived risks

| Risk ID | Risk | Impact | Mitigation / Phase 2 action | Status |
|---|---|---|---|---|
| R-P05-01 | NameRTS affected-test-file safety does not equal RWX failing-test-ID safety | High: a missed failing test costs 300 seconds | Evaluate against official sample answers; track failing test IDs separately | Open |
| R-P05-02 | NameRTS has two unsafe commits in its own 500-commit study | High | Reproduce failure categories; add conservative fallback for external callbacks/shared state | Open |
| R-P05-03 | Dynamic Python dependencies are missing from static graph | High | Widen on reflection, dynamic import, decorators, monkey patch, callbacks, global state | Open |
| R-P05-04 | Runtime-derived NameRTS metadata may exceed explicitly permitted baseline maps | Critical compliance risk | Obtain organizer clarification; otherwise limit artifacts to clearly allowed data | Open |
| R-P05-05 | Bytecode map produced under a different CPython version | High | Inspect scorer interpreter; pin identical version or avoid bytecode-based artifacts | Open |
| R-P05-06 | Coverage maps over-select or under-represent unobserved paths | High | Combine coverage with structural graph and conservative uncertainty rules | Open |
| R-P05-07 | PyCG call graph recall may be insufficient for safe selection | High | Use as supplementary evidence, never sole exclusion basis | Open |
| R-P05-08 | Dynamic instrumentation overhead exceeds build/runtime budget | Medium/High | Restrict to build-time if permitted; measure cost; do not include in product runtime by default | Open |
| R-P05-09 | LPT assignment minimizes makespan but not full RWX score | Medium | Sweep worker counts with measured CPU/worker fees | Open |
| R-P05-10 | External research results are not transferable to sqlglot | High | Use as hypotheses; reproduce on official sample and held-out commits | Open |
| R-P05-11 | Apache-2.0 code/dependencies misrepresented as MIT-only | Compliance | Prefer independent implementation; preserve notices for any copied source; audit dependencies | Open |


## P06 additional risks

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| P06-R01 | Multiple harnesses create conflicting state and merge work | Medium | High | One primary writer/harness; secondaries get isolated worktrees and bounded tasks |
| P06-R02 | Agent memory diverges from canonical project state | High | High | Git/SQLite/JSONL source-of-truth; agent memory is advisory only |
| P06-R03 | Unbounded loops consume time/API budget | Medium | High | Max 3 task iterations, 2 transient retries, fixed budget and escalation |
| P06-R04 | Plugin/MCP extends write/network access unexpectedly | Medium | High | Allowlist, least privilege, read-only default, review before install |
| P06-R05 | Local ARM64 emulation misrepresents amd64 runtime performance | High | High | Native amd64 benchmark before final tuning; QEMU timings labelled non-authoritative |
| P06-R06 | Framework setup consumes buildathon time | High | High | P0 lightweight harness; new framework only after measured need |
| P06-R07 | Skill overlap causes context conflicts or duplicate procedures | Medium | Medium | Pin and activate only one workflow per task class; maintain skill lock |
| P06-R08 | Logs leak secrets or sensitive code/tool arguments | Medium | High | Redacted metadata, no raw prompt/credentials, private logs |
| P06-R09 | Preview framework APIs change | Medium | Medium | DSH/Cordis remains optional architecture reference |


## P07 additional architecture risks
- Static or coverage-only under-approximation can miss a failing test, causing +300 seconds per affected commit.
- NameRTS-inspired context pruning may be unsafe for ambiguous Python attributes/dynamic dispatch.
- NameRTS runtime metadata permission remains unresolved; omit unless organizers clarify.
- Graph/coverage/index complexity may increase build CPU, product size, startup CPU and maintenance burden.
- Worker concurrency may reduce simulated makespan but increase measured container CPU.
- Sample tuning can overfit the 30 public commits and fail on unseen final changes.

## P07 v2 architecture risks

- **Dynamic Python false negatives:** AST/call graph incomplete; mitigate with categorical widening and baseline map union.
- **Coverage incompleteness:** baseline coverage misses unexecuted/new paths; coverage is positive evidence, not sole exclusion proof.
- **Name graph over-expansion:** common names and import visibility can explode candidate sets; control with scope-aware context and measured pruning.
- **Unsafe pruning:** D2/NameRTS context pruning can drop failing tests; keep shadow-only until held-out safety passes.
- **Metadata permission ambiguity:** AST/name/accessed-name artifacts beyond explicit maps require organizer interpretation.
- **Worker over-parallelization:** 2-second surcharge per non-empty worker; evaluate k=1..8.
- **CPU overhead:** complex static analysis may worsen whole-run score; measure selector CPU.
- **ARM64/amd64 mismatch:** local Apple Silicon timing is not authoritative; use native amd64 test environment.

## P08 risks
- R-P08-01: AST/name metadata compliance boundary unresolved — default omit from competition image until clarified.
- R-P08-02: baseline coverage may be incomplete — incomplete maps cannot act as negative evidence; widen selection.
- R-P08-03: dynamic Python semantics may hide dependencies — categorical risk widening and held-out tests.
- R-P08-04: over-selection erases score advantage — measure candidate duration and total score.
- R-P08-05: analysis CPU may exceed simulated savings — profile whole-container CPU per layer.
- R-P08-06: virtual scheduler confused with actual processes — no OS workers in product.
- R-P08-07: ARM64 timings are not representative — final validation on Linux/amd64.
- R-P08-08: other six agent dossiers unavailable in this branch — label this as A1-only synthesis until central merge.

## P09 validation risks (2026-11-21)

| ID | Risk | Impact | Mitigation |
|---|---|---|---|
| P09-R1 | Baseline not reproduced | All comparisons untrustworthy | Stop at Gate 1 until scorer and environment align |
| P09-R2 | Sample answer leakage into product | Compliance/disqualification risk | Keep labels outside repo/build context; add absence audit |
| P09-R3 | Recall metric misinterpreted | False confidence | Distinguish failing labels from affected-test relevance |
| P09-R4 | CPU overhead erases simulated savings | Worse official score | Measure cgroup CPU and compare total, not simulated alone |
| P09-R5 | Overfit to 30 commits | Final unseen miss | Holdout by change category and synthetic structural scenarios |
| P09-R6 | Local ARM benchmark treated as amd64 | Invalid performance estimate | Use constrained linux/amd64 runtime for release measurements |
| P09-R7 | Statistical overclaim from small sample | Wrong architecture promotion | Publish raw outcomes and sample limitations |
