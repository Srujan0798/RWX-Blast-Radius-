# INTEL_001 — INITIAL TRACK SCAN (P01 TASK 1)

AGENT: A1 | PROTOCOL: P01 | RECORD: INTEL_001 | DATE: 2026-11-21
ACCESS WINDOW: 2026-11-21 07:25-07:35 UTC | SOURCES: S001, S002, S003, S004
SCOPE FENCE: Task 1 only (homepage + three track pages). This is NOT P02/P03 depth.
Questions referenced: Q-A1-01..Q-A1-12.

## 0. CRITICAL OPERATIONAL FINDING (read this first)

F-001 [VERIFIED, S001+S002+S004, 2026-11-21]: The competition is LIVE.
- Kickoff: Friday Nov 20, 2026, 6:00 PM ET (Evans Lab 1008, Ohio State).
- Submissions close: Sunday Nov 22, 2026, 11:00 AM ET (= 16:00 UTC).
- Track cutoff (all three candidate tracks): "Sun 4:00 PM UTC".
- Live countdown rendered at fetch: "Scoring closes in 33:44:56" (minor cache-level
  discrepancy vs the 16:00 UTC anchor; see SOURCE_VALIDATION Section 2).

F-002 [VERIFIED, S001, 2026-11-21]: Prize economics. $20,000 total; $5,000 per track;
winner takes all per track; second place gets nothing; teams may enter and win multiple
tracks; MIT license required for everything built.

F-003 [VERIFIED, S001, 2026-11-21]: Team economics. Up to 2 people or solo; any current
student in any country; one team per person.

F-004 [VERIFIED, S002+S004, 2026-11-21]: The practice leaderboards are already deep:
RWX has 164 teams, Mech Royale 168 teams. Both boards were captured in snapshots at the
access window. This is Day 2 of a two-day-plus-morning event; most competitive teams
have been iterating for hours.

IMPLICATION (escalated, not decided): the P01-P11 sequence was authored for a long
runway; the actual runway is hours. Escalated as R-002. Recommendation to orchestrator:
compress P02/P03 substance into a single cycle immediately after P01 (the data for both
is already half-captured), and gate P05/P06 depth by what P07 feasibility actually needs.

## 1. RWX — BLAST RADIUS (candidate; pre-P01 preference; treated here as hypothesis H-TRACK-RWX-01)

### Task and I/O
- F-011 [VERIFIED, S002, L3-L9]: Given a batch of code changes (patches) to sqlglot
  (Python SQL parser), for each change choose which tests to run and how to split them
  across up to 8 workers. Most changes break at least one test; some break nothing —
  the right answer for those is to run nothing.
- F-012 [VERIFIED, S002, L15-L18]: Patches are against sqlglot pinned at
  eb11aec4be8cb2122afe713a4816662c3f0fb2fa; each stands alone. Input:
  /data/commits/<id>.patch (unified diffs) and /data/tests.json (all tests, numbered,
  with file path and recorded runtime in seconds). Output: one JSON line per commit on
  stdout, e.g. {"commit": "k7q2", "workers": [[12, 845, 901], [3, 77]]}; "workers": []
  runs nothing. Logs to stderr; stray stdout or > 2 MB stdout rejects the run.
- F-013 [VERIFIED, S002, L36]: Starter kit blast-radius-sample.tar.gz contains a working
  selector, 30 sample commits WITH the tests each one breaks, and the local scorer.
  (The broken-test lists for sample commits are provided by the kit for LOCAL
  development; whether they may be baked into the product is governed by the
  memorization prohibition below.)

### Scoring economics
- F-021 [VERIFIED, S002, L21-L24 + scoring table]: Per commit: cost = recorded test
  seconds of the BUSIEST worker + 2 seconds per worker (up to 8) + 300 seconds if any
  test that fails on that commit is left out. Running nothing costs 0 for that commit.
  Program's own CPU seconds are added across the batch (running sqlglot's tests during
  decision time is allowed and charged). Image runs 3 times; middle total counts;
  rounded to 0.1 s. Lower is better.
- F-022 [VERIFIED, S002, scoring table]: Baseline to beat: 1614.1 s (starter: run every
  test, split across 3 workers).
- F-023 [VERIFIED, S002, snapshot, volatile]: Best visible practice score at capture:
  149.7 s (team "fortnite pirate token", 1 submission). Next: 153.7 s (SophiaOmri),
  160.2 s (1212), 165.3 s (VibDiv), 166.9 s (two teams). Most active: @GMUNVIS,
  32 submissions, 185.6 s. Board is alphabetical, not score-ranked.
- F-024 [VERIFIED, S002, scoring table + L52]: Final tie rule: in the final, scores at
  most 1 second behind the best count as tied and rank by earliest submission; the rest
  group the same way from the next best. First place wins.
- F-025 [VERIFIED, S002, L39]: Feedback per scored run: simulated seconds, CPU seconds,
  and HOW MANY commits missed — never WHICH. You never see what your program printed on
  practice or final runs (L43).

### Runtime envelope
- F-031 [VERIFIED, S002, L29-L33]: Repo max 20 MB; no submodules/LFS. Build: networked,
  4 cores, 8 GB, 10 min; may install sqlglot and run its tests to build coverage/import
  maps. Runs: NO network, 2 cores, 4 GB, 3 minutes for the WHOLE batch (final: 4.5 min,
  approx 1.5x commits); user nobody; HOME=/tmp; read-only disk; empty 64 MB /tmp;
  max 256 processes.

### Rules constraints (what is allowed / forbidden)
- F-041 [VERIFIED, S002, L47]: FORBIDDEN: precomputed answers keyed by patch or by
  "a kind of edit" mapping to the tests it breaks. ALLOWED: maps built from the pinned
  commit (coverage, imports, fixtures), committed as plain files. Top entries are read
  (audited). [This is the anti-memorization wall; a legitimate strategy space exists
  between "static maps from the pinned commit" and "forbidden patch-keyed tables".]
- F-042 [VERIFIED, S002, L44]: 1 submission per hour initially; limit may be raised if
  the queue stays short.
- F-043 [VERIFIED, S002, L46]: Build-time downloads only from public registries (PyPI,
  npm, Docker Hub), GitHub releases at fixed tags, and sqlglot at the pinned commit.
  Nothing from team-controlled addresses; finals rebuild every image after cutoff.
- F-044 [VERIFIED, S002, L26-L27]: Failure definition: pytest failure, error, timeout,
  or import failure of the test file. A test with subtests is one test; one failing
  subtest fails it. "A change that only adds a comment is not promised to be harmless."
- F-045 [VERIFIED, S002, L49]: Only the final counts; the practice board carries no
  prize.
- F-046 [VERIFIED, S002, L52]: Final: chosen commit scored on UNSEEN commits, including
  kinds of change not in practice; at least the top 5 entries re-scored 5 runs each,
  one at a time on one idle machine; that middle total replaces their first score.

### First-order observations (HYPOTHESES, not conclusions)
- H-A1-RWX-1: The competitive frontier (approx 150 s vs baseline 1614 s) implies the
  field has already eliminated gross waste (running everything). Remaining spread is
  decided by (a) miss-penalty avoidance, (b) worker packing, (c) own-CPU thrift.
- H-A1-RWX-2: The 300 s miss penalty dominates single-commit economics; a strategy that
  saves 30 test-seconds but risks one miss is net-negative (300 > typical single-commit
  run costs implied by the approx 150 s totals). To be quantified from tests.json in POW.
- H-A1-RWX-3: Own-CPU-seconds charging makes heavyweight run-time analysis directly
  score-negative; precomputed static maps (allowed kind) shift cost into build time,
  which is NOT scored. This asymmetry is plausibly the core of a winning design.
  Confirm semantics via SCORING.md (A-A1-01).

## 2. DATABRICKS — SHOPPING SESSIONS (candidate)

- F-101 [VERIFIED, S003]: Task: 60M messy click-stream events -> two exact daily Parquet
  tables (user_daily, campaign_daily). Clean, join IDs (third file links user IDs across
  chains/shared devices), build sessions, credit sessions to the ad click that brought
  the shopper in, count assisting campaigns from the week before. Fastest correct wins.
- F-102 [VERIFIED, S003]: Metric: run time, lower better; baseline 172.00 s (PySpark
  local starter); final: chosen commit rebuilt and timed 3 times on 60M new events;
  scoring formula wording "median of 3 under 20 s" needs rules.md reconciliation
  (A-A1-03). Scorer version shopping-sessions-4.
- F-103 [VERIFIED, S003]: Envelope: image linux/amd64 max 8 GB; runs: 8 pinned vCPUs
  (hyperthreads), 24 GB, no swap, no network; /data read-only; /scratch+/output max
  50 GB; /tmp 64 MB; uid 1000; max 4096 threads; stdout max 50 MB; final run cap 3 min
  (over-cap = no score); practice cap 2x baseline and max 5 min.
- F-104 [VERIFIED, S003]: Any engine/language/AI: Spark, DuckDB, Polars, Rust, C++,
  plain Python. Three starters + dev-answer.zip (expected outputs for the 1M dev set,
  seed 1) + generator.zip (Rust) for making more data. 36 edge-case fixtures.
- F-105 [VERIFIED, S003, partial]: 2 submissions/hour; cutoff Sun 4:00 PM UTC; $5,000.
- F-106 [GAP]: Embedded leaderboard NOT captured in this fetch. OPEN (Q-A1-05).
- H-A1-SS-1: This is an engineering-throughput race with exact correctness gates
  (fixtures + hidden data), on the MOST generous hardware (8 vCPU / 24 GB). Local dev on
  24 GB M4 Pro is closest to this envelope of the three tracks; linux/amd64 Docker is
  still mandatory.
- H-A1-SS-2: Correctness is binary-gated (exact tables): speed optimizations that break
  edge cases score nothing. The dev-answer + fixtures + generator stack makes local
  validation unusually strong (unlike RWX, where ground truth for unseen commits is
  invisible).

## 3. BUILDERS — MECH ROYALE (candidate)

- F-201 [VERIFIED, S004, L3-L6]: 16-way 3D battle royale on the OSU campus map; zone
  closes over approx 7 minutes; weapons: arm gun (start), mortar, charged laser,
  lightning (pickups); power cubes from kills/crates buy upgrades. PLACEMENT counts, not
  kills. Bot-only scored matches: 10 Hz observations; reply with move/aim/fire.
- F-202 [VERIFIED, S004, L13-L16]: Interface mechfight/1 JSON lines on stdin/stdout.
  50 ms answer budget per observation (late answers skipped; after 1 s of missed
  answers the mech stands still). Container: 1 CPU, 512 MB, read-only /arena map; no
  network; uid 65534 (install packages system-wide at build); no disk writes outside
  /tmp (64 MB).
- F-203 [VERIFIED, S004, scoring section]: Metric: mean of (16 - place) per match;
  higher better; baseline 1.15 (starter Python bot); practice = 48 matches vs 15 house
  bots acting as a coordinated squad (share vision, hunt you weakest first; escalation
  as you thin them); seeds private and fixed all event; slot and spawn vary.
- F-204 [VERIFIED, S004, final section]: Final: chosen submission locks with practice
  score; top 32 -> qualifying (16 matches vs other qualifiers, new seeds); top 16 ->
  64-match series (new seeds; last 4 live at venue; count the same); series mean alone
  decides; earlier submissions break ties; organizers may adjust match counts BEFORE
  the final starts.
- F-205 [VERIFIED, S004, snapshot, volatile]: 168 teams; best practice at capture:
  5.58 (A-bot LLC, 1 sub; scorpion, 2 subs), then 5.42, 5.33, 5.31, 5.23, 5.21...
  Theoretical max 15.0 (win every match).
- F-206 [VERIFIED, S004, L28]: 4 submissions/hour; scoring usually minutes per
  submission.
- H-A1-MR-1: Practice score is vs house bots; the final is PvP vs qualifiers on new
  seeds. Practice-overfitting risk is structural (house-bot exploit hunting does not
  transfer 1:1 to PvP). Generalization risk is the highest of the three tracks in
  character (adversarial, non-stationary), even though the runtime envelope (1 CPU /
  512 MB / 50 ms) is the most restrictive.
- H-A1-MR-2: The 50 ms tick budget makes heavyweight per-tick inference infeasible;
  any ML must be tiny or distilled, or precomputed policy. 512 MB is a hard wall for
  model size. (Feasibility arithmetic at P07/P09.)

## 4. CROSS-TRACK COMPARISON SNAPSHOT (descriptive, from captured pages only)

| Dimension | RWX Blast Radius | Shopping Sessions | Mech Royale |
| --- | --- | --- | --- |
| Metric | Simulated CI seconds, lower better | Run time seconds, lower better | Mean (16 - place), higher better |
| Baseline | 1614.1 s | 172.00 s | 1.15 |
| Best visible practice (capture window) | 149.7 s [volatile] | NOT CAPTURED (gap) | 5.58 [volatile] |
| Teams at capture | 164 | unknown (board gap) | 168 |
| Subs/hour | 1 (may rise) | 2 | 4 |
| Run envelope | 2 cores / 4 GB / 3 min batch / no net | 8 vCPU / 24 GB / 3 min cap / no net | 1 CPU / 512 MB / 50 ms tick / no net |
| Build envelope | net, 4 cores / 8 GB / 10 min | net, 10 min, image max 8 GB | net, linux/amd64, 10 min |
| Final generalization | UNSEEN commits incl. new change kinds; top 5 re-scored 5x on idle machine | 60M unseen events, timed 3x | new seeds + PvP; top 32/16 funnel |
| Anti-memorization rules | explicit (patch->tests tables banned; pinned-commit maps allowed) | correctness-gated; no equivalent needed | none stated; seeds private |
| Feedback per submission | simulated seconds + CPU seconds + miss COUNT (never which) | practice board score | practice board score (48 matches) |
| Tie rule | final: within 1 s of best = tied, earliest wins | equal scores: earlier wins | equal scores: earlier wins |

## 5. WHAT REMAINS UNKNOWN (feeds P02/P03)

1. Shopping Sessions leaderboard standings and competitive depth (Q-A1-05, F-106 gap).
2. RWX SCORING.md exact semantics: CPU-seconds measurement; worker-cost edge cases
   (A-A1-01/02; S005).
3. Shopping rules.md: median-of-3 semantics; CSV dialect; edge-case list (A-A1-03; S006).
4. Mech protocol.md: observation schema; weapon/economy details (S007).
5. Whether the RWX "164 teams" and Mech "168 teams" counts include zero/one-shot
   teams (true contender count = P03).
6. Evaluation hardware identity (Q-A1-07).
7. Status page: queue behavior and submission-limit escalations (S013).
8. Whether starter-kit broken-test lists for the 30 sample commits may legally inform
   (not key) design decisions — boundary interpretation of L47 (A-A1-07, NEW; escalate
   to orchestrator + RWX rules text at P02).

## 6. Scope-fence statement

This record transcribes and classifies what the four pages said at the access window.
No leaderboard distribution analysis, no POW experiments, no algorithm design, no
hypothesis scoring was performed here. Those are P03, P09, P07 respectively.
