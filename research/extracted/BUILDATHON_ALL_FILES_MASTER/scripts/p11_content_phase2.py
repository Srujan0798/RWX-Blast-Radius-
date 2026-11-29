# -*- coding: utf-8 -*-
"""P11 content module — phase 2 (consolidated sourcebook, 8 handoff documents,
evidence register, license audit, corrections index)."""

# ---------------------------------------------------------------------------
# 02_OFFICIAL_COMPETITION_INTELLIGENCE/P11_CONSOLIDATED_SOURCEBOOK.md
# ---------------------------------------------------------------------------

SOURCEBOOK = """# P11 CONSOLIDATED SOURCEBOOK — RWX — BLAST RADIUS (OFFICIAL)

Agent: __AGENT__ | Compiled: 2026-11-21 | Evidence classes per 12_SOURCE_AND_EVIDENCE/

## 0. Reading order and provenance

- Operative RWX dossier (P02 v2.0): RWX_OFFICIAL_INTELLIGENCE/ (this dir).
- Historical three-track comparison (P02 v1.0, retained per D-008, zero decision weight
  after the P11 §2 scope fence): COMPETITION_WIDE_INTELLIGENCE_HISTORICAL_P02/.
- Official sources, dated snapshots, and the VERBATIM starter kit:
  SOURCES_AND_SNAPSHOTS/ (SOURCE_REGISTER.csv S001-S051 with retrieval dates;
  starter_kits/blast_radius/ holds kit_SCORING.md, kit_README.md, kit_Dockerfile.txt,
  kit_Makefile.txt, kit_selector.py, kit_sample_tests.json, kit_sample_answers.json,
  blast-radius-sample.tar.gz).
- Track page: https://www.joinbuilders.org/buildathon/tracks/blast-radius — scoring spec:
  .../files/SCORING.md?inline=1 (both snapshotted 2026-11-21; rules file outranks kit
  prose where they disagree).

## 1. The challenge (VERIFIED FACT — kit README + track snapshot)

Produce a Docker image that, given /data/commits/<id>.patch (unified diffs against
sqlglot @ eb11aec4be8cb2122afe713a4816662c3f0fb2fa; each stands alone) and
/data/tests.json (1,620 numbered tests + `skipped` list), prints one JSON line per
commit on stdout: {"commit": "...", "workers": [[test numbers...]...]} — choosing which
tests to run per change and how to split them across <= 8 workers, to minimize the
official aggregate score. Sample answers additionally ship
{"commits": {"<id>": {"failing": [numbers], "kind": "code|fixture|multi|comment"}}};
the program never sees them (only patches + tests.json are mounted).

## 2. Scoring mathematics (VERIFIED FACT — kit_SCORING.md, reproduced by script)

Inputs/units: milliseconds everywhere; test duration = round(seconds*1000).
Per commit: worker load = sum of its tests' durations; no workers -> 0; otherwise
cost = max load + 2 s x (number of non-empty workers).
Misses: failing test in no worker -> +300 s (commit cost still counts).
Run total: simulated = sum(commit costs) + 300 x misses; total = simulated + CPU time
(all container processes, user+sys, microseconds; build NOT charged).
Score: image runs 3x; all 3 must be valid; score = middle total rounded to 0.1 s:
floor((microseconds + 50000) / 100000) / 10. Lower is better. Equal scores rank the
earlier submission first. "Fails" = pytest failure, error or timeout, or the test's
file cannot be imported; one failing subtest fails the whole test (SUBFAILED trap).

## 3. Output validation contract (VERIFIED FACT — 8 rules, in order)

not_json / wrong_shape (exactly keys commit+workers; workers = list of lists of whole
numbers; 3.0 counts, true/"3"/3.5 do not) / unknown_commit / repeated_commit /
unknown_test / repeated_test / too_many_workers (<= 8 AFTER dropping empty workers) /
missing_commit (every commit in /data/commits covered) / not_utf8 (BOM not stripped).
Lines any order; empty workers dropped. stdout <= 2 MB; any non-answer line on stdout
rejects the run; logs go to stderr. Local: `make check` (format only), `make sample`
(build, run once on the 30 sample commits under scorer limits, print simulated seconds
+ misses — exact for that output).

## 4. Runtime envelope (VERIFIED FACT — kit README "How your image runs")

| Phase | Cores | Memory | Time | Network | Notes |
| --- | --- | --- | --- | --- | --- |
| Build | 4 | 8 GB | 10 min | public registries only (PyPI, npm, Docker Hub, GitHub releases at fixed tag, sqlglot repo at pinned commit) | may clone sqlglot + run its tests for coverage/import maps |
| Run | 2 | 4 GB | 3 min whole batch (4.5 min final, ~1.5x commits) | NONE | disk read-only; /tmp 64 MB empty per run; user nobody (65534), HOME=/tmp; <= 256 processes; stdout <= 2 MB |

Repository <= 20 MB; git submodules and LFS not fetched — commit maps as plain files;
artifacts must be readable by `nobody` (mode-600-written-by-root trap). Scorer is
linux/amd64 — build/run with `--platform linux/amd64` on Apple Silicon.

## 5. Legality boundary (VERIFIED FACT + adjudications — P10 01_)

PROHIBITED (specification violation if built): any table from a patch, or from a kind of
edit, to the tests it breaks — including answer-derived constants and kind-keyed
branches on the sample vocabulary. ALLOWED: maps built from the pinned commit
(coverage, imports, fixtures) — the three sanctioned maps. Submissions: own team's
public GitHub repo, Dockerfile at top, repo+commit hash entered on the track page;
same repository/commit/archive as another team -> DQ (later submission); only the final
counts; final rebuilds every image after the cutoff. Adjudicated posture (P10): UQ-23
(audit reading of non-enumerated artifacts A5/A6/A7) unresolved; pre-committed
drop-ladder COR-08 protects compliance.

## 6. Verified arithmetic anchors (kit data; scripts preserved)

| Anchor | Value | Class |
| --- | --- | --- |
| Sample commits | 30 (16 code / 8 fixture / 3 multi / 3 comment); 73 failing refs across 18 commits | VERIFIED FACT |
| Suite | 103.047 s across 1,620 tests (+1 skipped) | VERIFIED FACT |
| Starter full-suite plan | 40.349 s/commit (LPT-3) | VERIFIED ARITHMETIC |
| Board baseline | 1,614.1 (CPU-inclusive, median-of-3) | VERIFIED FACT (snapshot P03) |
| H-B1 batch structure | 40 x 40.349 = 1,614.0 ~= board -> n=40 | HYPOTHESIS (arithmetic-supported) |
| Zero-miss sample band | ~1,210.47 s simulated | VERIFIED ARITHMETIC (G3 anchor) |
| W=8 vs W=4 (full suite) | 44.817 vs 36.817 s | VERIFIED ARITHMETIC |
| Miss asymmetry | 300 s = 8.15 full-suite commits | VERIFIED ARITHMETIC |
| LPT exactness | FALSE; gaps up to 2,000 ms/commit; 18.4 s/40 upper bound | VERIFIED ARITHMETIC (COR-02) |
| Empty-plan gate constant | 6.15% derivation flawed; correct band 0.33-1.67% | VERIFIED ARITHMETIC (COR-03) |
| Oracle bounds (per 40) | oracle 94.4 s; file-oracle 256.5 s; intra-file gap ~= 216 s | VERIFIED ARITHMETIC (kit) |

## 7. Unresolved official behaviors (UNRESOLVED — documented, not hidden)

1. UQ-23: whether the final audit reads non-enumerated artifacts (A5/A6/A7) as
   prohibited lookup tables; posture = drop-ladder COR-08 pre-committed.
2. Behavior of patches that ADD test files (new test numbers at run time).
3. Final-set size (~1.5x commits), renumbering of tests.json, adversarial duration
   distributions — all E-20/E-21 measurement obligations, not assumptions.

## 8. Engineering implications (condensed from RWX_OFFICIAL_INTELLIGENCE/11_)

Safety dominates: never trade a miss for precision. Worker count is a per-commit
decision. CPU is charged — the selector must be I/O-and-bitset work, not test execution.
The sanctioned maps + conservative expansion are the legal backbone; anything beyond
them must earn its way in through the P09/P10 experiment gates.
"""

# ---------------------------------------------------------------------------
# 11_PHASE2_ENGINEERING_HANDOFF/ (P11 §10) — 8 documents
# ---------------------------------------------------------------------------

ENV_SETUP = """# ENVIRONMENT SETUP (P11 §10.A)

Target machine: MacBook Pro M4 Pro (arm64/macOS), local IDE; official scorer is
linux/amd64. Command status classes: VERIFIED (present in the preserved official kit),
DOCUMENTED (stated in official prose), PROPOSED (our engineering choice — confirm on T0).

## 1. Required software

| Item | Version / source | Status |
| --- | --- | --- |
| Docker (or OrbStack/colima) | any current; `--platform linux/amd64` mandatory on Apple Silicon | DOCUMENTED (kit README; R-004) |
| make | any | VERIFIED (kit Makefile) |
| Python (host) | 3.9+ | DOCUMENTED (kit README "Python 3.9 or newer") |
| Container Python | as pinned by the official Dockerfile / requirements.lock | INSPECT at T0 (kit_Dockerfile.txt preserved under 02_.../SOURCES_AND_SNAPSHOTS/starter_kits/) |
| git | any | PROPOSED (repo + CI) |

## 2. Repository structure (PROPOSED, mirrors 08_.../15_PRODUCT_DIRECTORY_TREE.md)

- Dockerfile at repo TOP (submission rule, VERIFIED).
- maps/ — build-time artifacts committed as plain files (coverage/import/fixture), <= 20 MB total.
- selector/ — deterministic selector code (M1-M10 contracts).
- harness/ — replay + CI (dev-time only; never shipped).
- MIT LICENSE + attribution at root (13_DECISIONS_AND_RISKS; LICENSE_AUDIT.md).

## 3. Dependency management

- Runtime image deps: start from the official base (kit Dockerfile); `pip install -r
  requirements.lock` reproduces the labeling environment — DOCUMENTED (kit README:
  sqlglot's own `pip install -e .[dev]` picks NEWER versions; do not use it for labeled runs).
- Dev-time extras (pytest, coverage tooling) live outside the submission image.

## 4. Environment variables

- SKIP_INTEGRATION=0 — required when reproducing the labeling run of sqlglot's tests
  (DOCUMENTED: executor tests skipped unless set; the officials labeled with it set).
- HOME=/tmp and user 65534 at run — enforced by the official environment (VERIFIED).
- No other env contract exists at run time; do not rely on one.

## 5. Build / runtime / validation commands

| Command | Effect | Status |
| --- | --- | --- |
| `make sample` | build, run once on 30 sample commits under scorer limits, print simulated seconds + misses | VERIFIED (kit) |
| `make check` | output format validation only | VERIFIED (kit) |
| `docker build --platform linux/amd64 .` | reproduce the submission build locally | VERIFIED-equivalent (Makefile does this) |
| `just replay` | local replay harness over the kit corpus (T-03) | PROPOSED (P08 T-03) |
| `sha256sum -c SHA256SUMS.txt` | archive/dossier integrity | VERIFIED (this archive) |

## 6. Container requirements & limits (all VERIFIED — kit README)

Build: 4 cores / 8 GB / 10 min / public-registries-only network. Run: 2 cores / 4 GB /
3 min batch (4.5 final) / no network / read-only disk / /tmp 64 MB / nobody 65534 /
<= 256 processes / stdout <= 2 MB. Repo <= 20 MB; no submodules/LFS; maps as plain files
readable by nobody.
"""

STARTER_INSPECTION = """# STARTER INSPECTION PLAN (P11 §10.B)

Execute the moment the official starter material lands in the local environment. Every
Phase 1 claim below is already checked against the PRESERVED kit copy
(02_OFFICIAL_COMPETITION_INTELLIGENCE/SOURCES_AND_SNAPSHOTS/starter_kits/blast_radius/);
the inspection task is to diff the live starter against that record, not to rediscover.

## Inspection checklist (file -> what to extract -> reconciliation)

1. README (starter) -> limits table, submission rules, "things that will catch you" ->
   diff vs kit_README.md; any drift is a SOURCE_REGISTER event + risk update.
2. SCORING.md -> the 8-rule output contract, cost formula, misses, CPU charging,
   median-of-3, rounding -> re-run verify_scoring_math_A1.py against the live text.
3. Dockerfile -> base image, Python version, env vars -> pin our image on the same base.
4. Starter code (kit_selector.py) -> the baseline selection policy -> E-00 harness anchor.
5. Test metadata (tests.json) -> test count/numbering, `skipped` list, duration table ->
   confirm 1,620 tests / 103.047 s / 1 skipped.
6. Input samples (30 patches) -> parse all 30; classify kinds vs sample_answers
   (16 code / 8 fixture / 3 multi / 3 comment); 73 failing refs / 18 commits.
7. Official evaluator (score.py in kit) -> rule codes and order -> byte-compare vs kit.
8. Example outputs -> round-trip through the 8-rule battery (O-01..O-11).
9. Dependency files (requirements.lock) -> pin labeled-run environment.
10. Makefile -> sample/check targets, platform flags -> mirror into our harness.

## Decision-critical questions this inspection must answer (map to P09 10-question table)

Q1 Does the live scorer text match kit_SCORING.md byte-for-byte? Q2 Is tests.json
numbering gapless from 0? Q3 Which kinds exist in the hidden vocabulary — does `kind`
appear in any official input? (it must NOT enter our code; COR-04 structural rules only).
Q4 Are answer files present in our mounted environment? (they must not be used).
Q5 Does the Dockerfile pin the same base as requirements.lock expects?
Q6 Any change to build network allowlist? Q7 Any change to runtime limits (cores/time/
tmp/stdout)? Q8 Is the missing_commit rule still "every commit in /data/commits"?
Q9 Is the too_many_workers rule still "<= 8 after dropping empty"? Q10 Tie rule and
final-commit selection unchanged?

FAILURE CONDITION: any Q with a different answer -> stop, log, re-run the affected
P02/P09 verification scripts, and update RISKS.md before any implementation work.
"""

BASELINE_REPRO = """# BASELINE REPRODUCTION (P11 §10.C) — the first exact experiment (E-00/E-21)

GOAL: establish the official baseline locally and bind every later number to it.
STATUS CLASS: all inputs below are VERIFIED from the preserved kit; the reproduction
itself is Phase 2 execution.

## Experiment E-00 (exact, first)

- INPUTS: the starter kit (or its live twin), 30 sample commits, tests.json.
- ENVIRONMENT: Docker --platform linux/amd64 on the MacBook; the official image
  constraints enforced locally (2 cores / 4 GB / no network / nobody).
- PROCEDURE: run the starter selector unmodified via `make sample` (VERIFIED command).
- EXPECTED OUTPUT: validity OK; simulated seconds per commit ~= 40.349 (full-suite,
  LPT-3 worker split, W=3) — kit arithmetic anchor; 0 misses (all tests run).
- REQUIRED MEASUREMENTS: (a) per-commit cost table; (b) batch simulated total
  (expect ~1,210.47 s band = 30 x 40.349 - epsilon); (c) container CPU seconds
  (build NOT charged; run charged); (d) wall time vs the 3-minute limit.
- COMPARISON WITH OFFICIAL REFERENCE: submit once to the practice board; board number
  = middle of 3 runs INCLUDING server CPU; expect board ~= local simulated + CPU delta.
  The 1,614.1 baseline anchor (40 x 40.349) is a 40-commit-batch reading — E-20 on the
  live board confirms/refutes H-B1; do NOT hard-code 40/60 anywhere (XD-09).
- FAILURE CONDITIONS: local != kit anchor by > 1% -> platform mismatch (re-verify
  --platform linux/amd64, requirements.lock); board delta unexplained -> CPU-charging
  misunderstanding (re-read SCORING.md; re-run verify_scoring_math_A1.py); any
  validity rejection -> stop everything (contract bugs are run-killers, G2).

## Successor experiments (already specced — do not re-derive)

E-21..E-26 baseline family (local-scorer spec, 10-question answers); E-27..E-34 I/O
contract batteries; E-35..E-40 selection correctness; E-41..E-49 safety battery;
E-50..E-57a/b architecture comparison; E-58..E-69 ablations; E-70..E-78 scheduler
benchmarks; E-79..E-85 CPU/memory/wall; E-86..E-93 generalization; E-94..E-99
determinism; E-100..E-109 adversarial; E-120..E-155 P10 adversarial battery.
Full plans: 09_EXPERIMENTAL_VALIDATION/ (120-experiment register, decision rules,
runbook R-1..R-19). All PLANNED — zero executed in Phase 1.
"""

IMPL_SEQUENCE = """# IMPLEMENTATION SEQUENCE (P11 §10.D) — recommended module order

Authoritative graph: 08_INTEGRATED_SYSTEM_DESIGN/17_IMPLEMENTATION_TASK_DAG.md (T-01..T-24
with owners, tiers, acceptance, validation). This file restates the order + dependencies
for the local engineering environment; nothing here supersedes that DAG.

## Stage order (dependency-driven)

1. T-01 architecture freeze (AG-1) -> signed contracts (07_). Nothing codes before this.
2. T-02 repo scaffold + CI amd64 (AG-7) -> g0.
3. T-03 replay harness `just replay` reproducing kit ground truth (AG-7) -> g1;
   UNBLOCKS everything else.
4. PARALLEL BLOCK A (after T-03): T-04 parser A/B (AG-6) || T-05 static pass B3
   (AG-5, maps A3/A5/A6/A7) || T-06 labeled run B4 (AG-5, AN[t] capture) ||
   T-07 fixture map B5 (AG-5) || T-09 calibration B6 (AG-3).
5. T-08 B7 serializer + format freeze (AG-5/AG-6) — CONTRACT FREEZE BOTTLENECK;
   nothing downstream merges before it.
6. Runtime chain: T-10 M1 validator/loader -> T-11 M2 patch parser -> T-12 M3 change
   intelligence -> T-13 M4 graph engine -> T-14 M5 impact engine -> T-15 M6 selection
   engine -> T-16 M7 risk/fallback (gate decision) -> T-17 M8 scheduler (no map dep;
   can start at T-08) -> T-18 M9 serializer + M10 guard.
7. T-19 SENTINEL+PIVOT backup build (branches EARLY off T-03/T-10 — deliberately OFF
   the critical path) -> EARLY SUBMISSION (D-016).
8. T-20 INTEGRAL integration + ablation -> T-21 mutant corpus -> T-22 CPU/wall
   measurement -> T-23 unseen-kind stress -> T-24 package freeze + submission ladder.

## Critical path (P08 analysis, preserved)

T-01 -> T-02 -> T-03 -> T-06 -> T-08 -> T-13 -> T-14 -> T-15 -> T-16 -> T-18 -> T-20 ->
T-21 -> T-22 -> T-24. High-risk tasks: T-05/T-06 (AN[t] semantics, UQ-20), T-12
(structural-flag soundness, UQ-22), T-16 (gate calibration, R-032), T-21 (corpus time).

## Priority classes (P11 §11)

P0 essential: T-01..T-03, T-08, T-10, T-11, T-16, T-17, T-18, T-19 (backup submission),
T-24. P1 competitive advantage: T-05..T-07, T-12..T-15, T-20. P2 optimization: T-21,
T-22, T-09 calibration. P3 optional: gate ON (only after E-08/E-12/E-14), LANCE
(two-key activation), function-granularity L2.
"""

AGENT_ALLOCATION = """# AGENT ALLOCATION (P11 §10.E)

Authoritative ownership: 08_INTEGRATED_SYSTEM_DESIGN/16_AGENT_OWNERSHIP_MATRIX.md
(CORE1-7 / F8-F9 mapping). P10 minimum effective system (binding under the live clock):
AG-6 + AG-7 + AG-4 + AG-1 + part-time AG-3; <= 2 council sessions; premium models only
for judgment work (T-01 policy, T-16 thresholds, T-23 unseen-kind rules, AG-4 reviews).

| Role | Owner | Owns | Key gates |
| --- | --- | --- | --- |
| Chief architect | AG-1 | selector architecture, build/run phase split, final say within contract | AG-4 review + council adjudication |
| Technical planner | AG-2 | task DAG, integration gates, submission schedule, tie-aware ladder | gate checklist |
| Research authority | AG-3 | RULE_PROVENANCE (rule -> citation -> experiment), calibration B6 | every rule cites source + experiment |
| Red-team reviewer | AG-4 | challenges omission rules, audit boundary, unseen-kind risk; GATES EVERY SUBMISSION | written objection or pass |
| Static-analysis engineer | AG-5 | G1/G2/G5 maps from the pin; legality ledger | map vs replay miss=0 on sample |
| Selection algorithm engineer | AG-6 | decision program: parse -> changed files -> closure -> pack -> emit | local scorer validity + score target |
| Scheduler engineer | (AG-6 lane, M8) | worker-count sweep + exact/local-search assignment | kit anchors reproduced |
| Testing engineer | AG-7 | replay harness, CI amd64, regression tracking, submission records | harness reproduces kit ground truth first |

## Council lane mapping (P11 consolidation)

A1 -> AG-1/AG-2 adjacency (feasibility + strategy); A2 -> strategy inputs (competitive);
A3 -> AG-3; A4 -> AG-5; A5 -> orchestrator + AG-4 review lane; A6 -> AG-6 (M8/PIVOT);
A7 -> AG-4 + AG-7. Coordination rules: single-writer ownership; parallel-safe set
T0-T2 = AG-3 || AG-5 || AG-7 with AG-1/AG-2 converging; AG-6 joins at contract freeze
(T-08); AG-4 gates every advance; conflicts escalate to council adjudication, never
majority voting.
"""

VALIDATION_GATES = """# VALIDATION GATES (P11 §10.F) — first milestones to a competitive submission

Authoritative: 09_EXPERIMENTAL_VALIDATION/12_ACCEPTANCE_GATES.md (G1-G7 with criteria,
evidence bindings, task bindings). Never waived: gate failures fall back to the last
green configuration (D-052, R-034).

| Gate | What must hold | On failure |
| --- | --- | --- |
| G1 Environment | container builds (x86 CI, digest-pinned); runs as nobody 65534, HOME=/tmp; no-network run; repo <= 20 MB, MIT + attribution | fix environment before ANY other work |
| G2 Contract | I-01..I-09 + O-01..O-11 batteries green; byte-identity serialization; <= 8 workers, dedup | NO submission of any kind |
| G3 Correctness | `make sample` 0 misses; simulated in the ~1,210.47 s band; 30/30 replay tables; no untested load-bearing assumptions | fix interpretation before comparisons |
| G4 Safety | miss matrix all zeros for submitted config; chaos -> widening + audit reasons, 0 silent drops; fallback ladder legal | demote per D-042 (LANCE -> BULWARK -> SENTINEL-equivalent -> SUITE floor); NEVER waived for score |
| G5 Performance | CPU <= 10 s target / 20 s cap; RSS <= 200 MB; wall <= 3.6 min (>= 20% margin); replay < 1,614.1-band | THRIFT artifact downgrade ladder; else backup stack |
| G6 Generalization | leave-one-category-out 0 misses; overfit audit 3/3 clean (no prohibited lookup tables) | narrow claims; superset laws only |
| G7 Reproducibility | determinism battery green; manifest/checksums verified; submission record complete | re-seal; re-verify |

Milestone ladder for Phase 2 start: G1 -> G2 -> G3 (baseline) -> G4 (SENTINEL+PIVOT
submission 1) -> G5 (competitive target) -> G6 (unseen-kind confidence) -> G7 (freeze).
"""

TASK_DAG = """# TASK DAG (P11 §11) — Phase 2 dependency graph

Full 24-task record (12 fields per task): 08_INTEGRATED_SYSTEM_DESIGN/
17_IMPLEMENTATION_TASK_DAG.md. Condensed view with P11 priority classes:

| ID | Task | Owner | Depends | Priority |
| --- | --- | --- | --- | --- |
| T-01 | Architecture freeze | AG-1 | — | P0 |
| T-02 | Repo scaffold + CI amd64 | AG-7 | T-01 | P0 |
| T-03 | Replay harness (E-00) | AG-7 | T-02 | P0 |
| T-04 | Parser A/B | AG-6 | T-03 | P1 |
| T-05 | Static pass B3 (maps) | AG-5 | T-03 | P1 |
| T-06 | Labeled run B4 (AN[t]) | AG-5 | T-03 | P1 |
| T-07 | Fixture map B5 | AG-5 | T-03 | P1 |
| T-08 | Serializer + format freeze | AG-5/6 | T-05,06,07 | P0 |
| T-09 | Calibration B6 (E-04/E-08) | AG-3 | T-03 | P2 |
| T-10 | M1 validator + loader | AG-7 | T-08 | P0 |
| T-11 | M2 patch parser | AG-6 | T-04,T-10 | P0 |
| T-12 | M3 change intelligence | AG-6 | T-11 | P1 |
| T-13 | M4 graph engine | AG-6 | T-08,T-10 | P1 |
| T-14 | M5 impact engine | AG-6 | T-12,T-13 | P1 |
| T-15 | M6 selection engine | AG-6 | T-14 | P1 |
| T-16 | M7 risk/fallback | AG-6 | T-15,T-09 | P0 |
| T-17 | M8 scheduler | AG-6 | T-15 | P0 |
| T-18 | M9 serializer + M10 guard | AG-6/7 | T-16,T-17 | P0 |
| T-19 | SENTINEL+PIVOT backup build + EARLY SUBMISSION | AG-6 | T-03,T-10 | P0 |
| T-20 | INTEGRAL integration + ablation | AG-6 | T-11..T-18 | P1 |
| T-21 | Mutant corpus (E-14) | AG-6/7 | T-20 | P2 |
| T-22 | CPU/wall measurement | AG-7 | T-20 | P2 |
| T-23 | Unseen-kind stress (E-17) | AG-3/6 | T-21 | P2 |
| T-24 | Package freeze + submission ladder | AG-7/2 | T-20..T-23 | P0 |

Critical path: T-01 -> T-02 -> T-03 -> T-06 -> T-08 -> T-13 -> T-14 -> T-15 -> T-16 ->
T-18 -> T-20 -> T-21 -> T-22 -> T-24. Parallelizable: T-05 || T-06 || T-07 || T-09
(after T-03); M4 at T-08; M8 has no map dependency. T-19 is deliberately off the
critical path so the D-016 earliness ladder is never blocked by graph work.
Model tiers: premium only for T-01 policy, T-16 thresholds, T-23 unseen-kind rules,
AG-4 reviews; standard everywhere else. Skills: Superpowers (TDD loop), Matt Pocock
(review), anthropics/skills (docs) — dev-time only; NO skill enters the product tree.
"""

SUBMISSION_CHECKLIST = """# SUBMISSION CHECKLIST (P11 §10.G)

## Before every submission

- [ ] Public GitHub repository of our own team; Dockerfile at the TOP level (VERIFIED rule).
- [ ] MIT LICENSE present; third-party attribution retained (12_SOURCE_AND_EVIDENCE/
      LICENSE_AUDIT.md); zero vendored research code (P10 10_ audit binding).
- [ ] Repo <= 20 MB; no git submodules; no Git LFS; maps committed as plain files
      readable by user nobody (no mode-600-written-by-root artifacts).
- [ ] Build reproducibility: digest-pinned base; --platform linux/amd64 verified in CI
      (G1); final rebuilds every image after the cutoff — nothing that changes post-deadline.
- [ ] Output validation: `make check` clean; emitter contract battery green (G2);
      stdout <= 2 MB; UTF-8; no log lines on stdout.
- [ ] Runtime compliance: no network at run; nobody 65534; <= 8 non-empty workers;
      every /data/commits file emitted (COR-05); artifacts ID-keyed with live join +
      number validation (COR-06).
- [ ] Official scoring reproduced locally: `make sample` simulated + misses exact;
      CPU measured; median-of-3 understood (validity of all 3 required).
- [ ] Gate state green (G1-G7 as applicable); last-green policy acknowledged (D-052).

## Strategic rules (VERIFIED + decided)

- DQ: same repository/commit/archive as another team disqualifies the LATER submission.
- Only the final counts; the practice board carries no prize. Final scores the commit
  hash you pick; if none, your best practice submission counts.
- Earliness ladder D-016: a defensible submission exists BEFORE any graph code is
  trusted (SENTINEL+PIVOT ships first).
- Final-entry selection by worst-case robustness; enter the final choice >= 2 h before
  cutoff; no new work inside the last 3 h (P07 §6.7 / R-002 clock).
- Prohibited forever (P10 verdict, class SPECIFICATION VIOLATION): any patch->tests or
  kind->tests table, answer-derived constants, kind-keyed branches on the sample
  vocabulary. "Top entries are read."

## Final verification steps

1. `unzip -t` the shipped image context is N/A — instead: clean-clone the repo, build
   from scratch, `make sample`, compare against BENCHMARK_LEDGER row.
2. sha256 of the frozen commit hash recorded in the submission log (AG-7).
3. Re-run 12_SOURCE_AND_EVIDENCE/LICENSE_AUDIT.md checklist on the frozen tree.
4. Record the submission timestamp; confirm board reception (rule code only on failure).
"""

# ---------------------------------------------------------------------------
# 12_SOURCE_AND_EVIDENCE/EVIDENCE_REGISTER.csv (P11 §4)
# ---------------------------------------------------------------------------

EVIDENCE_ROWS = [
    ("E-101", "Track = RWX Blast Radius; objective = select + schedule regression tests per commit",
     "VERIFIED FACT", "Track page + kit README snapshots", "S002 / kit_README", "2026-11-21", ""),
    ("E-102", "Output contract: one JSON line per commit {commit, workers}; <= 8 non-empty workers; every commit covered",
     "VERIFIED FACT", "kit_SCORING.md rule table (8 rules, ordered)", "kit_SCORING", "2026-11-21", ""),
    ("E-103", "Per-commit cost = busiest worker load (ms) + 2 s x non-empty workers; 0 if no workers",
     "VERIFIED FACT", "kit_SCORING.md 'Cost of one commit'; reproduced by scoring_math_reproduction.py", "kit_SCORING / 02_ scoring", "2026-11-21", ""),
    ("E-104", "Miss = failing test in no worker; +300 s each; commit cost still counts",
     "VERIFIED FACT", "kit_SCORING.md 'Misses'", "kit_SCORING", "2026-11-21", ""),
    ("E-105", "Total = simulated + container CPU time (user+sys, us); build not charged; median of 3 runs; floor((us+50000)/100000)/10",
     "VERIFIED FACT", "kit_SCORING.md 'A run's total' + 'A submission's score'", "kit_SCORING", "2026-11-21", ""),
    ("E-106", "Tie rule: equal scores rank the earlier submission first",
     "VERIFIED FACT", "kit_SCORING.md", "kit_SCORING", "2026-11-21", ""),
    ("E-107", "Runtime: 2 cores / 4 GB / 3 min batch (4.5 final, ~1.5x commits) / no network / read-only disk / /tmp 64 MB / nobody 65534 / <= 256 procs / stdout <= 2 MB",
     "VERIFIED FACT", "kit_README.md 'How your image runs'", "kit_README", "2026-11-21", ""),
    ("E-108", "Build: 4 cores / 8 GB / 10 min / public registries only; may clone sqlglot + run tests for coverage/import maps",
     "VERIFIED FACT", "kit_README.md", "kit_README", "2026-11-21", ""),
    ("E-109", "Repo <= 20 MB; submodules/LFS not fetched; maps as plain files readable by nobody",
     "VERIFIED FACT", "kit_README.md", "kit_README", "2026-11-21", ""),
    ("E-110", "Prohibited: any patch/kind -> tests lookup table; sanctioned maps allowed; top entries read",
     "VERIFIED FACT", "kit_README.md 'Rules'", "kit_README", "2026-11-21", ""),
    ("E-111", "DQ: same repository/commit/archive as another team -> later submission disqualified",
     "VERIFIED FACT", "kit_README.md 'Rules'", "kit_README", "2026-11-21", ""),
    ("E-112", "'Fails' = pytest failure/error/timeout or file cannot be imported; one failing subtest fails the test",
     "VERIFIED FACT", "kit_README.md 'Scoring'", "kit_README", "2026-11-21", ""),
    ("E-113", "sqlglot executor tests skipped unless SKIP_INTEGRATION=0; officials labeled with it set",
     "VERIFIED FACT", "kit_README.md 'Things that will catch you'", "kit_README", "2026-11-21", ""),
    ("E-114", "Sample set: 30 commits; kinds 16 code / 8 fixture / 3 multi / 3 comment; 73 failing refs over 18 commits",
     "VERIFIED FACT", "kit_sample_answers.json (counted by script)", "kit answers", "2026-11-21", ""),
    ("E-115", "Suite: 1,620 tests (+1 skipped), sum 103.047 s",
     "VERIFIED FACT", "kit_sample_tests.json (counted by script)", "kit tests", "2026-11-21", ""),
    ("E-116", "Practice board baseline 1,614.1 (CPU-inclusive median-of-3)",
     "VERIFIED FACT", "Leaderboard snapshots P03 (3 polls)", "snapshots P03", "2026-11-21", "volatile page; snapshot is evidence of record"),
    ("E-117", "Starter full-suite plan = 40.349 s/commit (LPT-3)",
     "VERIFIED ARITHMETIC", "p09_kit_arithmetic.py on kit data", "09_ anchors", "2026-11-21", ""),
    ("E-118", "40 x 40.349 = 1,614.0 ~= 1,614.1 -> H-B1 (n=40 batches)",
     "HYPOTHESIS", "kit arithmetic + board anchor", "H-B1 / R-030", "2026-11-21", "structural confirmation only via E-20; never hard-code 40/60"),
    ("E-119", "Zero-miss sample band ~1,210.47 s simulated",
     "VERIFIED ARITHMETIC", "kit arithmetic (30 x 40.349 class)", "G3 anchor", "2026-11-21", ""),
    ("E-120", "W=8 worse than W=4 on full suite: 44.817 vs 36.817 s",
     "VERIFIED ARITHMETIC", "p09_kit_arithmetic.py", "09_ anchors", "2026-11-21", "W must be swept per commit"),
    ("E-121", "One miss (300 s) = 8.15 full-suite commits",
     "VERIFIED ARITHMETIC", "300 / 36.817", "P10 00_ finding 4", "2026-11-21", ""),
    ("E-122", "LPT is NOT the exact assignment solver",
     "VERIFIED (counterexample)", "p10_desk_arithmetic.py; kit-data gaps up to 2,000 ms/commit; 18.4 s/40 upper bound", "COR-02", "2026-11-21", "replaces earlier 'LPT exact' claim (P08)"),
    ("E-123", "theta0 = 6.15% derivation flawed; correct band 0.33-1.67% of defensive-plan cost",
     "VERIFIED ARITHMETIC", "p10_desk_arithmetic.py", "COR-03", "2026-11-21", "gate default-OFF until re-derived with margin"),
    ("E-124", "Two contract hazards void runs: missing_commit (parsed-commits-keyed fail-safe) and unknown_test (number-keyed artifacts vs renumbered final)",
     "VERIFIED (spec analysis)", "kit_SCORING rule table vs design docs", "COR-05/COR-06", "2026-11-21", "hardening mandatory before any submission"),
    ("E-125", "Oracle bounds: oracle 94.4 s/40; file-oracle 256.5 s/40; intra-file gap ~216 s/40",
     "VERIFIED ARITHMETIC", "p07 kit forensics", "07_ 01_", "2026-11-21", "per-40-batch framing tied to H-B1"),
    ("E-126", "Union + import reverse closure + fixture closure + import-failure insurance + config->SUITE = safety wall",
     "INFERENCE (structural)", "P10 safety-wall analysis; verified semantics of import-failure", "P10 16_ A", "2026-11-21", "safe-by-construction claim holds on sample replay; needs E-41..E-49"),
    ("E-127", "Import-failure rule: a file that cannot be imported fails ALL its tests",
     "VERIFIED FACT", "kit_README.md 'Fails' definition", "kit_README", "2026-11-21", "converts a hidden miss channel into a sound whole-file rule"),
    ("E-128", "NameRTS name-based reachability transfers as module-granularity precision layer",
     "RESEARCH-SUPPORTED", "P05 full-paper + repo analysis (44-entry bibliography)", "05_ 04_", "2026-11-21", "never standalone; never runtime probes; earn-in via E-12/E-14"),
    ("E-129", "Whole-program call-graph construction (PyCG-class) inside the contract",
     "REJECTED", "needs evidence capture the contract charges/flakes", "P05/P10", "2026-11-21", ""),
    ("E-130", "Runtime test execution/instrumentation in the selector",
     "REJECTED", "CPU charged 1:1 + wall + flakiness vs median-of-3 validity", "P07/P10", "2026-11-21", "rejected on score, not legality"),
    ("E-131", "Predictive test prioritization (TCP-class) as score strategy",
     "REJECTED", "300 s asymmetry dominates precision gains", "P05 11_", "2026-11-21", ""),
    ("E-132", "Unconditional empty plans anywhere in pipeline",
     "REJECTED", "only miss-without-exception channel", "ADV-14", "2026-11-21", ""),
    ("E-133", "Compliance: no specification violation found in surviving architecture (19-rule reconstruction)",
     "INFERENCE (audit)", "P10 01_ component x rule matrix", "P10 01_", "2026-11-21", "residual: UQ-23 + added-test-file behavior"),
    ("E-134", "UQ-23: audit reading of non-enumerated artifacts A5/A6/A7",
     "UNRESOLVED", "no official ruling accessible in Phase 1", "UQ-23 / COR-08", "2026-11-21", "pre-committed drop-ladder protects compliance"),
    ("E-135", "Unseen final change kinds outside the 4 sample kinds",
     "UNRESOLVED", "official prose states 'unseen kinds'", "track snapshot", "2026-11-21", "16-scenario catalog + superset laws LG-1/2/3"),
    ("E-136", "Live event: kickoff Nov 20 2026 6PM ET; cutoff Nov 22 2026 4:00 PM UTC displayed (page prop 17:00; R-019 margin)",
     "CROSS-VERIFIED", "homepage snapshot + LinkedIn post + page props", "S001 / F-001", "2026-11-21", "clock governs D-016/D-052"),
    ("E-137", "Coverage map is authoritative for execution evidence but proves only executed-in run reach",
     "RESEARCH-SUPPORTED", "P05 08_ + P10 05_ proves/does-not-prove matrix", "P10 05_", "2026-11-21", "complement (not redundancy) with static layers"),
    ("E-138", "30-skill catalogue audited 30/30: 4 recommended, 2 conditional, 24 rejected",
     "VERIFIED FACT (audit)", "02_THIRTY_SKILL_AUDIT.csv with URLs + licenses", "04_ 02_", "2026-11-21", "duplicates logged (D-023); nothing installed"),
    ("E-139", "Mode-7 wall: zero agentic machinery in the product image",
     "DECISION (architecture)", "P06 boundary C-1..C-12 + P10 09_", "06_ 15_", "2026-11-21", ""),
    ("E-140", "PRIMary = corrected INTEGRAL; BACKUP = SENTINEL+PIVOT shipping first",
     "DECISION (adjudicated)", "P10 13_ MODIFY PRIMARY + 16_ verdict", "P10 16_", "2026-11-21", "orchestrator makes the final selection at P11 §16"),
]

EVIDENCE_REGISTER = """EID,Claim,Category,Evidence_Basis,Source,Date,Transfer_limitation_or_note
""" + "\n".join(",".join('"' + c.replace('"', '""') + '"' for c in row) for row in EVIDENCE_ROWS) + """

# P11 §4 categories used: VERIFIED FACT / CROSS-VERIFIED / RESEARCH-SUPPORTED /
# INFERENCE / HYPOTHESIS / UNRESOLVED / REJECTED. Verdicts additionally carry the
# class VERIFIED ARITHMETIC (computed by preserved scripts on officially shipped data).
# Historical reports were NOT silently corrected: E-122/E-123 record the corrections
# as new evidence with their predecessors' identities intact (COR-02/COR-03).
"""

LICENSE_AUDIT = """# LICENSE AUDIT (P11 §7/§14) — consolidated

Authoritative records: 05_RESEARCH_AND_ALGORITHMS/13_REPRODUCIBILITY_AND_LICENSE_AUDIT.md
(P05 per-source audit) and 10_ADVERSARIAL_AUDIT/10_LICENSE_AND_SOURCE_AUDIT.md (P10
per-source audit + MIT release conformance). This file is the P11 synthesis and the
Phase 2 checklist anchor.

## Submission licensing (VERIFIED rules + decided posture)

1. The competition requires a public repository; our release is MIT with attribution
   retained for everything referenced (README credits + SOURCE_REGISTER.csv links).
2. ZERO-VENDORING LINE (P10, binding): research code is NOT copied into the product.
   NameRTS (Apache-2.0 with unfilled copyright field) and PyCG (no license) are cited
   and reimplemented-from-principle only where a rule cites them; paper ideas are fine,
   paper code is not.
3. sqlglot is CLONED at the pinned commit inside the official build allowlist
   (kit README: "sqlglot's own repository at the pinned commit") — never vendored into
   our tree.
4. Third-party skills/tools (04_ 02_THIRTY_SKILL_AUDIT.csv, 30/30 rows) are dev-time
   only; none enters the product tree; the 24 REJECTED verdicts stand, including all
   AGPL/proprietary/paid items (OpenMontage AGPLv3, Headroom paid product).
5. Catalogue duplicates and mismatches are logged decisions (D-023), not silent drops.

## Compliance surfaces carried into Phase 2

- No prohibited lookup tables (patch/kind -> tests) — spec violation class.
- UQ-23 posture: non-enumerated artifacts A5/A6/A7 carry a pre-committed drop-ladder
  (COR-08) so a hardening of the audit reading costs score, never compliance.
- Build network restricted to public registries; nothing from team-controlled addresses.
"""

CORRECTIONS_INDEX = """# CORRECTIONS INDEX — P10 architecture corrections (P11 §9 integration)

Authoritative register: 10_ADVERSARIAL_AUDIT/15_ARCHITECTURE_CORRECTIONS.md
(COR-01..COR-12 with triggers, experiments, priorities, costs). Classification below
uses the P11 §9 classes; nothing is hidden or averaged.

| ID | Correction (one line) | P11 §9 class | Validation |
| --- | --- | --- | --- |
| COR-01 | Scoping invariant on the selection pipeline (changed-symbol analysis scoped; no cross-file symbol leapfrog) | RESOLVED (design rule) | unit tests + E-35..E-40 |
| COR-02 | "LPT solves assignment exactly" is FALSE — gaps up to 2,000 ms/commit (18.4 s/40 upper bound); scheduler = exact W<=2 + pass-bounded local search W>=3, fee-aware sweep | RESOLVED (VERIFIED ARITHMETIC) | E-70..E-78 |
| COR-03 | Empty-plan gate theta0 = 6.15% derived from wrong cost class; band 0.33-1.67%; gate default-OFF, re-derive with margin | RESOLVED (VERIFIED ARITHMETIC) | E-08/E-04; gate ON only after |
| COR-04 | Structural patch-class rules (non-Python, config, docs, binary handling) formalized — structural flag must be sound | REQUIRES PHASE 2 TESTING | E-17 structural corpus |
| COR-05 | Fail-safe enumeration keyed on /data/commits DIRECTORY (never on parsed commits) — missing_commit voids runs | RESOLVED (design rule, P0) | emitter contract battery g2 |
| COR-06 | Artifacts ID-keyed with live join + number validation (renumbered final tests.json = unknown_test voids runs) | RESOLVED (design rule, P0) | g2 + E-29 |
| COR-07 | A1 artifact completeness assertion (every build-time artifact accounted) | RESOLVED | build checks |
| COR-08 | Pre-committed drop-ladder for non-enumerated artifacts under a hardened UQ-23 audit reading | ACCEPTED RISK (documented posture) | none in Phase 1; posture executed if triggered |
| COR-09 | Priced expansion ladder for uncertainty widening (cost-documented conservatism) | ACCEPTED RISK | E-48/E-90 |
| COR-10 | Ops hardening: council sessions capped <= 2; g3 unwaivable; LANCE two-key activation | RESOLVED (procedural) | T0-T6 blueprint |
| COR-11 | Model-routing tier checks (premium only for judgment tasks) | RESOLVED (procedural) | routing matrix |
| COR-12 | Packaging/license gates (MIT, attribution, no vendoring, mode/readability audits) | RESOLVED | G1 + LICENSE_AUDIT.md |

## Rejected design elements (P10 verdict, verbatim enforcement)

Any patch->tests or kind->tests table (incl. answer-derived constants); runtime test
execution / instrumentation / modified xdist; runtime graph traversal + per-commit
incremental closures; merged super-graph or cross-layer intersection on safety layers;
LANCE default-ON; theta0 = 6.15% as a constant; "LPT is exact" claims; unconditional
empty plans; point-value batch budgets hard-coding 40/60; vendored research code;
premium models for mechanical tasks; > 2 council sessions; vector memory / graph
engines / agentic machinery inside the product image.

## Disagreements (P10 Stage B — preserved, not averaged)

12 registered disagreements across 7 lanes with evidence, resolution and residual
uncertainty: 13_DECISIONS_AND_RISKS/DISAGREEMENTS.md (copy of P10 14_). Per P11 §16
the orchestrator's master decision register supersedes; this archive does not assume
its lane recommendation wins.
"""
