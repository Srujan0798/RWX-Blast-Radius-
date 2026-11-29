# 14 — Phase 2 Resource Blueprint

Agent CPX · P04 v1.0 · 2026-11-21 ~10:45 UTC. This is a plan, not a build. Nothing here has been implemented. Hours are ESTIMATES counted from Phase 2 start (T0). The hard cutoff is Sun 22 Nov 16:00 UTC (21:30 IST). Proposed candidate freeze: Sun ≈ 10:00 UTC (R-19, D-12).

## The governing question, answered per row
"What resource performs what task, through which architecture, with what expected benefit, and how is the benefit verified?" Each DAG node below names all five. The detail rows are in `11_CAPABILITY_REQUIREMENT_MATRIX.csv`.

## T0 + 0:00–0:30 — harness verification (before any engineering)
| Check | Owner | Pass condition | Fallback |
| --- | --- | --- | --- |
| Claude Code version, `/agents` creates A3–A7 definitions, `isolation: worktree` works | A1 | 2 worktrees created and removed | plain `git worktree` by hand |
| PreToolUse deny hook blocks a write to `kit/` | A1 | blocked write logged | CODEOWNERS-style manual review |
| Second-family reviewer callable (Codex CLI or API) | A2 | one review round-trip | same family with a fresh context (weaker; record it) |
| Docker Desktop: Apple Virtualization + Rosetta, 10 GB VM, amd64 build of a trivial image under scorer flags | A5 | `--network none --read-only --cpus 2 --memory 4g --user nobody` run succeeds | CI-only container testing |
| GitHub Actions x64 job on a private repo | A5 | timed run of a trivial selector | sandbox x86 / ask team |
| Graphify AST build on the Mac matches E-P4-2 counts | A3 | node/edge counts equal (E-P4-6) | skip Graphify; stdlib maps only |
| E-P4-3 model calibration: 3 identical small tasks per candidate model | A1 | numbers recorded | default routing from 03 |

## DAG (critical path in bold)
| Node | Task | Resource / architecture | Owner | Depends | Est. | Benefit metric | Verification |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **N1** | repo scaffold, CLAUDE.md, COMPLIANCE.md, Dockerfile on the pinned base | Claude Code + Karpathy rules | A1/A7 | T0 checks | 0.5 h | builds under scorer limits | CI job green |
| **N2** | freeze interfaces: map schemas, selector I/O, corpus label format | A1 + A2 review | A1 | N1 | 0.5 h | 0 schema changes after N2 without A1 approval | git log |
| N3 | import + symbol + fixture map builder (stdlib) | E-P4-1 method | A3 | N2 | 2–3 h | deterministic; ≤ 2 s CPU | hash equality on rebuild |
| N4 | coverage map build at eb11aec (offline) | coverage.py / sys.monitoring | A3 | N2 | 1–1.5 h | every test id mapped or explained | count report |
| N5 | corpus generator + labeller; blind held-out split | mutation (S-087), x86 labelling + 10 % amd64 check (E-P4-8) | A6 | N2 | 3–4 h | ≥ 200 mutants, ≥ 12 kinds | double-label agreement |
| **N6** | selector rules: diff→entities, ladder, conservative fallback | stdlib product | A4 | N3, N4 | 3 h | 0 misses on sample + practice | eval/run.py |
| N7 | packer (LPT + fill + exact small-n) | stdlib; property tests (S-089) | A4 | N2 | 1 h | = brute force for n ≤ 10 | property tests |
| **N8** | eval harness + regression table | P02 ref_scorer + differential (S-090) | A6/A5 | N5, N6 | 1.5 h | every candidate scored identically | results JSON in git |
| G1 | **gate:** 0 held-out misses for the base candidate; A2 compliance review | A2 | — | N8 | 0.5 h | pass/fail | report |
| N9 | refinements: E-P4-4 symbol granularity, E-P3-2 fill, O-8 heavy tests | G3 maps | A4/A3 | G1 | 2–4 h | Δseconds < 0 at Δmisses = 0 | held-out |
| N10 | native x86 CPU profiling, E-P4-5 | GitHub Actions x64 (S-092) | A5 | N8 | 1 h | CPU ms per commit | median of 5 |
| G2 | **gate:** practice submission(s), ≤ 29 left; budget ≈ 1 per candidate change | A1 | — | N9/N10 | — | practice score + misses | board read with time |
| N11 | E-P3-3 dynamic verification (only if time) | D-17 gate | A4/A5 | G2 | 2 h | identical selections 5/5 | D-17 |
| **N12** | final pick, freeze ≈ Sun 10:00 UTC, docs | A1 + A7 | A1 | G2 | 1 h | submitted before the queue surge | confirmation |
| G3 | **gate:** cross-family review of the final diff + COMPLIANCE.md | A2 | — | N12 | 0.5 h | 0 open findings | sign-off |

Estimated critical path N1→N2→N3/N4→N6→N8→G1→N9→G2→N12 ≈ 13–16 h, with N5 and N7 running in parallel. That leaves ≈ 13 h of margin against the cutoff. Margin is consumed first by the labelling compute (R-31).

## Experiments carried into Phase 2
| ID | Question | Pass criterion | Node |
| --- | --- | --- | --- |
| E-P3-1 | held-out corpus representative? | covers ≥ 12 change kinds incl. fixture, conftest, rename | N5 |
| E-P3-2 | free-capacity fill reduces miss risk at 0 s? | Δmisses ≤ 0, Δseconds = 0 | N9 |
| E-P3-3 | dynamic verification safe? | D-17 gate | N11 |
| E-P4-3 | model calibration per task class | recorded; routing adjusted | T0 |
| E-P4-4 | symbol-level beats module-level? | Δseconds < 0 at 0 misses | N9 |
| E-P4-5 | selector CPU on native x86 | ≤ 100 ms median (TARGET, not measured) | N10 |
| E-P4-6 | Graphify Mac = sandbox counts | equal | T0 |
| E-P4-7 | worktree parallelism helps? | wall time vs serial on N3 + N7 | N3/N7 |
| E-P4-8 | arm64 vs amd64 label agreement | 100 % on a 10 % sample | N5 |

## What ships (D-19)
Selector code (stdlib only), precomputed data maps keyed to eb11aec code locations, Dockerfile, README/COMPLIANCE.md. **Nothing else.** No harness, skill, Graphify output, model, corpus or eval code ships (10).
