# CONSTRAINTS REGISTER

Status legend: VERIFIED = official text (kit files shipped in this archive at
`02_OFFICIAL_COMPETITION_INTELLIGENCE/OFFICIAL_STARTER_KIT/`, cross-checked live 2026-11-21).
Phase-1-note items that the kit later confirmed are marked VERIFIED (KIT).

| # | Constraint | Value | Status | Source |
| --- | --- | --- | --- | --- |
| C1 | Workers per commit | ≤ 8 non-empty (empties dropped first) | VERIFIED | S005/S009 |
| C2 | Worker overhead | 2 s per non-empty worker | VERIFIED | S005/S009 |
| C3 | Miss penalty | 300 s per commit with ≥1 unselected failing test | VERIFIED | S005/S009 |
| C4 | Cost arithmetic | whole ms; dur = floor(s×1000+0.5); cost = max load + 2000×k; 0 if no workers | VERIFIED | S005/S009 + score.py |
| C5 | CPU charge | all container processes, user+sys, start→exit; counts 1:1 into total; build not charged | VERIFIED | S005/S009 |
| C6 | Runs per scoring | 3 runs, all valid; median; 0.1 s rounding halves-up; ties → earlier submission | VERIFIED | S005/S009 |
| C7 | Repository | public GitHub, Dockerfile at top, ≤ 20 MB, no submodules/LFS fetched, commits retained | VERIFIED | S001 + kit README |
| C8 | Runtime resources | **2 CPUs, 4 GB (mem+swap), ≤ 256 processes, read-only disk, /tmp 64 MB (empty each run), user 65534 (nobody), HOME=/tmp** | VERIFIED (KIT) | kit Makefile/README |
| C9 | Runtime time limit | **3 minutes whole batch (practice); 4.5 minutes (final)** | VERIFIED (KIT) | kit README |
| C10 | Runtime network | **none** (`--network none`) | VERIFIED (KIT) | kit Makefile |
| C11 | stdout cap | **2 MB — more rejects the run** | VERIFIED (KIT) | kit README |
| C12 | Build resources | 4 cores, 8 GB, 10 minutes | VERIFIED (KIT) | kit README |
| C13 | Build network | allowed, **public registries only** (PyPI, npm, Docker Hub, GitHub releases at fixed tag, sqlglot repo at pinned commit); final rebuilds every image after cutoff | VERIFIED (KIT) | kit README |
| C14 | Build-time test execution | **explicitly allowed** (clone sqlglot pinned, install, run its tests for coverage/import maps) | VERIFIED (KIT) | kit README |
| C15 | Knowledge legality | **no patch→tests and no edit-kind→tests lookup tables; pinned-commit maps (coverage/imports/fixtures) allowed; top entries are read** | VERIFIED (KIT) | kit README §Rules |
| C16 | Image base | python:3.13-slim @ pinned digest; scorer is linux/amd64 (use `--platform linux/amd64` locally) | VERIFIED (KIT) | kit Dockerfile/Makefile |
| C17 | Failure semantics | fail = pytest failure/error/timeout OR test-file import failure; subtest failure = test failure; SKIP_INTEGRATION=0 labeling; comment-only changes not promised harmless | VERIFIED (KIT) | kit README |
| C18 | Logging | stderr only; stdout = answers only | VERIFIED | S001 + kit README |
| C19 | Target repo | sqlglot @ eb11aec4be8cb2122afe713a4816662c3f0fb2fa | VERIFIED | S001/S003 |
| C20 | Finals | unseen commits incl. unseen kinds; ≈1.5× practice count (~60); top-5 re-scored 5 runs | VERIFIED | S001 + kit README |
| C21 | Deadline | cutoff Sunday 4:00 PM UTC; final scores the entered commit; else best practice counts | VERIFIED | S001 + kit README |
| C22 | Anti-collusion | same repository/commit/archive as another team → disqualified (the later one) | VERIFIED (KIT) | kit README |
| C23 | Sample set | 30 commits with answers (kinds code 16/fixture 8/multi 3/comment 3; 12 zero-fail); practice board ≈ 40 commits (baseline identity, H-B1) | VERIFIED (KIT) + INFERENCE | kit data + board |
| C24 | Prize | page: $5,000 (team count time-varying 164→225); directive: $20,000 winner-take-all | CONTRADICTION RETAINED | DA-4 |

## Derived engineering budgets (proposed where tagged)

- Runtime CPU: **≤ ~2 s per run** (proposed; recalibrate against board CPU accounting).
- Runtime wall: plan for ≤ 3 min whole batch with margin (VERIFIED limit); per-commit target
  ≤ ~10 ms average [KIT-informed: at ~40–60 commits the 3-min budget leaves ample headroom].
- Metadata store: plain files in the image (read-only at runtime); repo ≤ 20 MB hard;
  working target ≤ ~12 MB [proposed].
- Writes at runtime: only `/tmp` (64 MB, empty per run) — any scratch data fits there or not
  at all [VERIFIED].
- Emitter: assert stdout ≤ 2 MB before finishing [proposed guard, VERIFIED limit].
