# RISK REGISTER — AGENT_01

P = our estimate of likelihood inside the remaining window; I = impact.

| ID | Risk | P | I | Trigger / early warning | Response | Residual |
|---|---|---|---|---|---|---|
| **R1** | **A missed failing test on one of ~60 final commits** ⇒ +300 s on a ~200 s score ⇒ no first place | 0.15–0.30 | fatal | the held-out set shows any miss | D9's tier ladder; escalate T0→T1→T2 by confidence; T2 = all tests | an unmodelled patch kind — then re-read the official *"What fails means"* |
| **R2** | **The coverage map is incomplete or measured in a different environment** | **HAPPENED** | critical | a miss traced to a module the map says nothing about | **DONE:** (a) `SKIP_INTEGRATION` must be unset — it skips all 60 executor tests; (b) the spawned process pool — `brkit/poolfix.py`; (c) statement-start mapping; (d) import-time widening; (e) environment fidelity verified three ways | the map is measured with an in-process pool and the pool effect is re-injected by hand — **P4b rebuilds it branch-aware and child-process-aware** |
| **R3** | **Unseen patch kinds** in the final (*"kinds of change not in practice"*) | 0.45 that we did not model | high | the track page says so explicitly | enumerate and handle: new file, deleted file, rename, test-file edit, fixture edit, non-Python file, `setup.py`/`pyproject.toml` edit, a patch that breaks syntax, a module-level constant, an in-function change, a comment-only change, and a patch that changes nothing | a patch that changes the test harness itself is unhandleable — accept and insure (T2) |
| **R4** | **The field is saturated** — the top five are all within a few percent of the oracle | 0.40 | medium | the board's top-10 spread stays under 10 % to the deadline | shift weight to the free worker-partition optimum (D4), the dialect rule (D12), and **submit-early** (D7) | realistic outcome is top-5; first place needs a clean unseen set |
| **R5** | **One submission per hour** — every one of ~30 slots is consumed | 0.60 that we waste them | medium | a rejected or weak submission appears in the queue | only submit candidates that beat the current best by a margin we believe; record every submit / do-not-submit decision | — |
| **R6** | **Repository size or build failure** (> 20 MB, or the 10-minute build times out) | 0.10 | fatal | a local build exceeds 20 MB or 8 minutes | ship compressed (gzip level 9); the tree is **5.1 MB** today; keep the pinned source only if the total passes ~8 MB, decided at P4 not at P8 | — |
| **R7** | **We run out of time because we over-engineered the harness** | 0.35 | medium | > 2 h spent on `orch.py`; a protocol call with no ledger row | **2-hour hard cap** on harness construction; the five state files *are* the harness; the official scorer is the fitness function | — |
| **R8** | **The backup track's runtime gap is unbridgeable in the time left** | 0.25 | high | the SS PoW shows the board's pace needs native Rust | keep the pipeline warm (D13) and make the switch condition explicit (D1.3): a switch means a Rust rewrite, not a faster SQL dialect | if both tracks are at risk, submit the best Track A candidate anyway — a scored entry beats no entry |
| **R9** | **Two agents write the same module** | 0.30 | medium | duplicated files (`los.py`/`los2.py`), merge conflicts | one owner per module; at most two writers; one integration gate that runs the golden harness | — |
| **R10** | **The 1-second tie band is misread** and we pick our final candidate late | 0.25 | medium | — | re-read the rule verbatim before the final pick; the band applies to *final* scores on unseen commits, ranked by submission time | our practice score cannot tell us our final score, so the choice is inherently a judgement under uncertainty |
| **R11** | **The 40/30 scaling assumption is wrong** — the practice set's 40 commits are distributed differently from the 30 shipped | 0.35 | medium | the practice board number after our first submission differs from our scaled prediction | our first submission is a **calibration**: compare the board's number against our 30-commit local score × 40/30, and correct the model | all scaled headroom claims in this dossier move with it; the *ranking* of the three tracks does not, because it rests on the mechanism (tunable risk, exact loop) rather than on the number |
| **R12** | **The organisers read our entry and find the map unacceptable** under *"no table from a patch, or from a kind of edit, to the tests it breaks"* | 0.10 | fatal | — | the shipped artefact is a **coverage map of the pinned commit** plus AST indices — explicitly permitted. **Nothing in it is keyed by a patch.** The README states this, and the build script shows the provenance | the reviewer's concern would be about *how* the map is used; ours uses it to map changed lines → tests, which is the canonical permitted use |
| **R13** | **Our own dossier is treated as independent evidence for the track selection** when it is not | 0.30 | high | the orchestrator cites INTEL-001 as a second opinion | it is declared in `README.md` §1: this seat authored both the implementation and its evaluation; **the six remaining seats' independence is the missing control** | the falsification conditions in D1 are written so another agent can attack them with evidence |

---

# P02 APPENDIX — risks identified by the official-intelligence pass

| ID | Risk | P | I | Trigger | Response | Residual |
|---|---|---|---|---|---|---|
| **R14** | **An unseen patch kind triggers a miss** — the rules promise "kinds of change not in practice", and one miss ends the entry | 0.45 | fatal | the held-out set shows a miss for an unmodelled kind | the insurance ladder (T0 minimal → T1 file scope → T2 everything); 12 kinds in the held-out set; the ladder escalates on *structural* uncertainty, never on patch identity | a patch that changes the test harness itself is unhandleable — accept and insure at T2 |
| **R15** | **A second environment difference** beyond the known process-pool one — our map would again be silently wrong | 0.25 | critical | a miss that traces to a module the map says nothing about | per-test duration comparison against `tests.json` (a >3× divergence is investigated); rebuild with `COVERAGE_PROCESS_START` so child-process code is attributed | U2 — the one check we have not yet run |
| **R16** | **The organisers judge our fixture map non-compliant** | 0.10 | fatal | a reviewer reads it as an edit→failure table | D16: ship the generator, state the provenance, show that nothing is patch-keyed | a human judgement we can only influence with clarity (U3) |
| **R17** | **The practice set's distribution differs from the sample's**, so our scaled headroom is wrong | 0.35 | medium | the first submission's board number disagrees with our local prediction | treat the first submission as a one-shot calibration (U4); the *ranking* of the three tracks does not depend on this | the score estimate moves; the decision does not |
| **R18** | **A test whose file cannot be imported is not reported at all** by pytest — so it is *not* counted as failing, and our "the whole file fails" assumption is wrong | 0.25 | high | U6 — the experiment is cheap | determine the organisers' actual behaviour by creating a mutant that breaks a widely-imported module | if pytest reports a collection error rather than per-test failures, the blast radius of a syntax error is smaller than we assumed — but then those tests are *not* failing either, so the rule may not bite |
| **R19** | **A per-test timeout in the organisers' runner turns a slow test into a failure** that coverage cannot predict | 0.20 | high | U7 | determine whether a timeout is configured (their max recorded duration is 28.817 s, which hints at a ~30 s cap) | slow-failures are the one failure mode with no static defence; insurance is the only answer |

---

# P03 APPENDIX — risks from the competitive-intelligence pass

| ID | Risk | P | I | Trigger | Response | Residual |
|---|---|---|---|---|---|---|
| **R20** | **The practice score is a best-of-N with no visible history**, so the leader's standing may not survive the final's single-commit selection | 0.35 | medium | — | optimise for our **worst case** on the held-out set, not our best practice score (D23) | we cannot observe their variance |
| **R21** | **3.8 % of runs are rejected**; a rejection consumes our hourly slot without changing our score | 0.038 base rate | medium | a rejected submission in the queue | validate locally with the organisers' `score.py` before every submission (D24) | a rejection caused by a platform-side fault, not our output |
| **R22** | **The 1-hour limit may in fact be raised**, and we plan around a constraint that does not exist | 0.50 | low | — | probe once, deliberately, with a validated output (D25) | none material |
| **R23** | **We over-invest in the last 5.7 s** (past the oracle), where sophistication has negative expected value | 0.40 | medium | work continues after the floor is reached | D22: switch to "stop and bank" (robustness, compliance, timestamp) | the switch may come one day late |
| **R24** | **The visible board is only the top 50 of 162**; the true leader of the practice population may differ from the visible leader | 0.35 | low | — | never claim a population ranking (D26); re-snapshot continuously | the full ranking is not public and cannot be made public |
| **R25** | **The leader is improving ≈5 s/hour** and will reach the floor before we do | 0.60 | medium | the snapshotter's rate series | the gap only closes if we close it; prioritise by score impact per hour | if we miss the floor, the tie-break is our only route |

---

# P04 APPENDIX — capability and resource risks

| ID | Risk | P | I | Trigger | Response | Residual |
|---|---|---|---|---|---|---|
| **C1** | **We cannot build or verify the Docker image** — no Docker in this sandbox, and the M4 Pro has never been used for it | 0.35 | **fatal** | the first build attempt fails | **P12 is the first Phase 2 task**; primary path is Docker Desktop + buildx on the M4 Pro with `--platform linux/amd64`, fallback a remote amd64 builder | the image is trivial (one script, four data files) — the risk is toolchain setup |
| **C2** | The 40-minute coverage build OOMs on the M4 Pro | 0.25 | high | the build dies at 24 GB | one worker per test file — `-n 2` OOM-killed a worker at 3 GB | — |
| **C3** | We mis-set `SKIP_INTEGRATION` and ship a map missing the executor tests | 0.15 | **fatal** | the build summary is not "1620 passed, 1 skipped" | that summary line **is** the gate | caught by the gate |
| **C4** | **We copy a competitor's code** — the public 138.1 s blueprint is a standing temptation | 0.15 | **fatal** | a diff against their repo appears in our history | **D32**: techniques are fair, code is not; we implement from the pinned commit and can explain every line | the README must show our own provenance |
| **C5** | The agent fleet starves the coverage build (24 GB shared) | 0.35 | medium | the build slows or dies | cap concurrent agents while a build runs; the build is the long pole | — |
| **C6** | We rely on a skill or plugin that is not actually installed/connected | 0.30 | medium | a task is assigned to a capability nobody has | the audit records `PUBLICLY AVAILABLE — NOT installed` for all 30 | skills are a productivity aid, never on the critical path |
| **C7** | **We run out of working hours before the plan is executed** | 0.55 | high | the lanes are not running in parallel | four lanes, one gate; and the *list* is cut per D31 | the cut list is in `12_INTEGRATION_COSTS.md` |
| **C8** | **The intelligence phase continues and the product never gets built** | 0.40 | high | another protocol arrives and consumes the window | **P04 is the last Phase 1 protocol**; every subsequent hour must close a commit or protect the score | the user decides |
