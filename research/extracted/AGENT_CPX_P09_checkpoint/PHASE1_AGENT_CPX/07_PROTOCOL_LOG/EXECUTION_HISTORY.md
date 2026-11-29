# Execution History

| Time (UTC) | Protocol | Action | Result |
| --- | --- | --- | --- |
| 2026-11-21 09:37 | pre-P01 | fetched three track pages (uncached), downloaded all official artefacts | OK; hashes recorded |
| 2026-11-21 09:38–09:52 | pre-P01 | Blast Radius PoW: sqlglot clone, coverage map, 3 selector versions on 30 samples | IR-010 |
| 2026-11-21 09:52 | pre-P01 | delivered blueprint v1.0 (RWX primary) | carried forward as evidence (D-02) |
| 2026-11-21 09:57 | P01 | fetched homepage uncached | IR-002 new facts |
| 2026-11-21 ~10:00 | P01 | built dossier, manifest, ZIP | P01 complete |

## P01 acceptance checklist
- [x] Identity and scope documented (00_AGENT_PROFILE)
- [x] Official sources registered (SOURCE_REGISTER.csv, 18 entries, hashes)
- [x] Three candidate tracks recognised correctly (IR-001)
- [x] Nine-part architecture understood (NINE_PART_ARCHITECTURE.md)
- [x] 30-skill inventory represented correctly, marked unverified (RELEVANT_SKILLS.md)
- [x] Hardware assumptions recorded (HARDWARE_CONTEXT.md)
- [x] Research and evidence standards established (03_RESEARCH_METHODOLOGY)
- [x] Cumulative dossier exists
- [x] Manifest generated (MANIFEST.json)
- [x] Initial methodology documented (RESEARCH_PLAN.md)

## P02 — RWX Blast Radius official intelligence (2026-11-21)

| Time (UTC) | Protocol | Action | Result |
| --- | --- | --- | --- |
| ~10:00 | P02 | re-fetched SCORING.md uncached | byte-identical to P01 snapshot (sha256 26a9941ca2980d8d) |
| ~10:00 | P02 | fetched status page (first access) | RWX queue 0, p50 54 s |
| ~10:00 | P02 | read pytest subtests docs and pytest-timeout README | S-019, S-020 |
| ~10:02 | P02 | re-fetched track page uncached | 228 teams; final/tie rules verbatim |
| ~10:05 | P02 | read-only inspection of the sqlglot clone (pyproject, tests dir, .gitmodules, sizes) and sample patches/tests.json statistics | 03, 05, 07 facts |
| ~10:07 | P02 | wrote ref_scorer.py + 26 checks | all pass (E-01) |
| ~10:09 | P02 | sensitivity, oracle recomputation, CPU floor | E-02..E-04 |
| ~10:08 | P02 | verified Graham 1969 citation | S-022 |
| ~10:09 | P02 | wrote 08_RWX_OFFICIAL_INTELLIGENCE (13 files + tools); appended D-06..D-13, R-01u, R-02u, R-09..R-15; regenerated MANIFEST | P02 complete |

Boundary compliance: no starter modified, no kit code executed in P02 (score.py, selector.py and `make` not run), the kit not re-downloaded, no hidden answers inferred, no other agent's findings requested.

## P02 acceptance checklist
- [x] Official specification catalogued with IDs (01)
- [x] Scoring formula with variable definitions, boundary conditions, valid/invalid examples, score-sensitive decisions (02)
- [x] Input contract: diff format, renames, tests.json, skipped key (03)
- [x] Output validation checklist with all 8 rule codes + missing_commit/not_utf8 (04)
- [x] Failure semantics: subtests, import failure, timeout, comment-only, safe zero vs unsafe omission (05)
- [x] Allowed vs prohibited boundary and auditability (06)
- [x] Build/runtime implications (07)
- [x] Final evaluation and overfitting (08)
- [x] Requirements traceability (09)
- [x] Unresolved questions and Phase 2 technical questions (10)
- [x] Problem classes, seven modes, 30 skills marked unverified (11)
- [x] Source register (12) + master register appended
- [x] README, DECISIONS, RISKS, EXECUTION_HISTORY, MANIFEST updated; P01 content preserved

## P03 — RWX competitive intelligence (2026-11-21)

| Time (UTC) | Protocol | Action | Result |
| --- | --- | --- | --- |
| 10:14:24 | P03 | curl snapshots: leaderboard, status, track page | SN-1..SN-3; embedded JSON extracted (top 50 + metadata) |
| ~10:15 | P03 | parsed server rows | only 51 rows (top 50 + baseline) → full board is client-rendered |
| 10:16:24 | P03 | sandbox browser DOM read after hydration | 229 rows (228 teams + baseline) = SN-4 |
| ~10:17 | P03 | independent sort, register, statistics | 02 register; 13 displayed-rank swaps, all inside ties |
| ~10:17 | P03 | status parse | 179 series points; RWX 74 scored/h, 3 rejected/h |
| ~10:18 | P03 | web search for public intel | an undated cache (77 teams); generic web search found no entries |
| 10:19:24 | P03 | GitHub repository search API (11 queries, created ≥ 2026-11-20) | 119 repos, 117 relevant |
| 10:19:44 | P03 | README-only fetch and keyword classification | 96 READMEs; no code read or copied |
| 10:20:27 | P03 | second track/status snapshot | 230 teams; no top-50 change in 6 min |
| ~10:22–10:24 | P03 | read key READMEs (excerpts only) | sample-vs-practice pairs; approach landscape |
| ~10:24–10:28 | P03 | wrote folder 09 (13 files), tools, public_repos register; appended D-14..D-18, R-16..R-21, S-023..S-039, IR-040 | P03 complete |

Boundary compliance: no starter modified or executed, no hidden answers inferred, no private resources accessed, no authentication bypassed, no competitor code opened or copied (README text only; stored as hashes), no other agent's findings requested. Track selection not reopened.

## P03 acceptance checklist
- [x] Official RWX leaderboard inspected (leaderboard, track page, status; timestamped snapshots)
- [x] Actual accessible team population recorded (228/228 at 10:16:24; 230 at 10:20:27)
- [x] Score ordering independently checked (page order ≠ rank; 13 tie swaps)
- [x] Score distribution calculated from complete visible data, with coverage disclosed (03)
- [x] Operational statistics (05) kept separate from competitive statistics (03/04)
- [x] Public competitive evidence categorised by evidence class (06, 07, register)
- [x] Score economics independently examined (08, consistent with SCORING.md)
- [x] Final evaluation risks documented (09)
- [x] Competitive opportunities prioritised with Phase 2 experiments (10)
- [x] Red-team questions answered, including the strongest argument against our approach (11)
- [x] Every significant claim traceable (12 + master SOURCE_REGISTER)
- [x] README, SOURCE_REGISTER, DECISIONS, RISKS, EXECUTION_HISTORY, MANIFEST updated; P01/P02 preserved

## P04 — RWX Capability, Resource & Skill-to-Engineering Mapping (2026-11-21)

| Time (UTC) | Protocol | Action | Result |
| --- | --- | --- | --- |
| ~10:30 | P04 | read the P04 instruction; reviewed P01 02_CAPABILITY_CONTEXT (unchanged) | scope: folder 10, files 00–14 |
| 10:35:42 | P04 | GitHub API metadata + README for the 30 listed skill repos | evidence/skill_audit_raw.json; 1 repo archived (GSD → open-gsd/gsd-core) |
| ~10:37–10:42 | P04 | harness repos (Claude Code, Codex, Hermes, DSH, Grok Build, plugins), docs (subagents, hooks, MCP, Docker, GitHub runners), paper DOIs | S-070..S-092, S-096 |
| 10:44 | P04 | E-P4-0 sandbox inventory | x86_64, 2 vCPU, 7.8 GB; no docker |
| ~10:43–10:44 | P04 | E-P4-1 stdlib graph cost on pinned sqlglot (/tmp/br/sq, eb11aec) | 250 modules / 1,155 edges / 2,201 symbols / 74.6 KB / ~1.3 s CPU; deterministic |
| ~10:44 | P04 | E-P4-2 Graphify 0.9.114 AST-only, 2 runs, on a copy | 5,838 nodes / 21,658 edges / 6.9 MB / ~10 s; identical hash |
| ~10:45–10:50 | P04 | wrote folder 10 (00–14, tools, evidence); appended D-19..D-25, R-22..R-31, S-040..S-096, IR-050 | P04 complete |

Problems hit and fixed: `/usr/bin/time` was missing, so a Python `resource` wrapper was used. List-typed fields in skill_audit_raw.json broke the build script; it was fixed. Header timestamps in 01/03/04 were corrected to the actual ~10:45 UTC.

Boundary compliance: no starter modified or executed (kit untouched), no Phase 2 product built, no skill installed on the team Mac or claimed as installed, no paid model or API access claimed, all model capabilities marked UNTESTED, Graphify run only on a copy of public sqlglot, no other agent's findings requested. Track selection not reopened.

## P04 acceptance checklist
- [x] All 9 architecture components mapped to RWX responsibilities (01)
- [x] All 30 skills evaluated individually with source (02; S-040..S-069)
- [x] Available vs unverified distinguished (02, 05; P04 evidence classes)
- [x] Model allocation specified without invented benchmarks (03; E-P4-3)
- [x] Seven agent roles mapped with ownership and hand-offs (04)
- [x] MacBook constraints considered; x86 timing separated (09; D-23)
- [x] Each capability tied to an RWX responsibility + measurable benefit + verification (11)
- [x] Product-time restrictions accounted for (10; D-19, D-20)
- [x] Integration costs and risks documented; 12 additional capabilities ranked (12, 13)
- [x] Phase 2 allocation actionable (14: T0 checks, DAG N1–N12, gates G1–G3)

## P05 — RWX Research Paper Intelligence, Algorithm Discovery & Scientific Integration (2026-11-21)

| Time (UTC) | Protocol | Action | Result |
| --- | --- | --- | --- |
| ≤11:05 | P05 | read the P05 instruction | scope: folder 11, files 00–17; no product build |
| 11:06 | P05 | NameRTS full text (arXiv HTML) read; PDF located; repo cloned to /tmp/p5 (f1acdae), structure/licence/deps inspected | 04; E-P5-0 hashes (clone NOT shipped) |
| 11:07–11:08 | P05 | full texts of 12 more works fetched to /tmp/p5/papers and read at key sections (RH96, RH97, Yoo–Harman, Engström, Ekstazi, Legunsen 16, Shi 19, PyCG, DynaPyt, pytest-rts, testmon, Graham); LRTS page (abstract + refs) | 02–11; E-P5-0_fulltext_hashes.csv (texts not shipped) |
| 11:09 | P05 | Crossref metadata checks for 29 DOIs (3 guessed DOIs not found: two dropped, DyPyBench marked not verified) | E-P5-0_crossref_metadata_check.txt; S-084 DOI alias found → S-084u |
| 11:09 | P05 | GitHub API / PyPI licence checks (NameRTS, PyCG, DynaPyt, BabelRTS, testmon, STARTS, pytest-rts) | 13 |
| 11:10–11:15 | P05 | E-P5-1 census; E-P5-2/2b eager-import and static-vs-dynamic; E-P5-3/3b name fan-out and granularity; E-P5-4 coverage inflation; E-P5-5 scheduling; E-P5-6 NameRTS artefact re-aggregation | evidence/E-P5-1..6 |
| 11:14–11:26 | P05 | wrote folder 11 (00–17, tools, evidence); appended D-26..D-30, R-32..R-37, S-097..S-129 + S-084u, IR-060 | P05 complete |

Problems hit and fixed:
- The coverage table is `context`, not `contexts`.
- Python 3.14 `__annotate__` code objects inflated the E-P5-3 graph. They are now excluded and counted separately.
- E-P5-6 needed a second filename pattern for the BabelRTS result files.
- The first E-P5-5 docstring wrongly claimed that worker timing depends on the 2 cores. It was corrected after re-reading 08/02 (the score uses recorded durations) and the script was re-run.
- Crossref rate-limited a bulk query; individual DOI lookups were used instead.

Boundary compliance:
- No product built and no starter modified or executed. The kit's `sample/tests.json` was read as data only.
- No NameRTS/BabelRTS code was copied or executed.
- Paper-reported numbers are labelled as such everywhere.
- No probabilities invented; every threshold in 09 is exact arithmetic.
- The NameRTS clone and full paper texts are not in the ZIP (hashes only).

Timestamps above are taken from the file modification times in /tmp/p5 and in folder 11.

## P05 acceptance checklist
- [x] Every paper record has title, authors, date, venue, DOI/arXiv, URL, repository, replication package, dataset, code, licence, reproducibility status (01; read depth disclosed)
- [x] Actual full texts read for every claim used; abstract-only and metadata-only works labelled and not used for claims (00 coverage disclosure)
- [x] NameRTS figures presented as paper-reported, not RWX results; aggregation reproduced from released artefacts (04, E-P5-6)
- [x] NameRTS licence, copyright, vendored components, dependencies and data licence inspected; MIT-release question handled separately (13, D-26)
- [x] Java→Python and project→sqlglot transfer questioned with sqlglot measurements (03, 05, 06, 08)
- [x] Coverage ≠ semantic dependency addressed (08 §2)
- [x] Formal guarantees vs statistical estimates separated; calibration and validation specified (09)
- [x] "Eight workers always optimal" tested and refuted; selection, prioritisation, assignment and in-worker ordering separated (10)
- [x] Tiers 1–4 and work types distinguished (01 tier/type columns; 03–11)
- [x] Comparison framework with all 13 columns (12)
- [x] Research-to-engineering translation with all 12 fields per candidate (14)
- [x] Hypotheses, Phase 2 queue with objective pass/fail, and unresolved issues including rule/licence flags (15, 16, 17)

## P06 — Agentic Ecosystem, Harness Engineering & Autonomous Development Architecture (2026-11-21)

| Time (UTC) | Protocol | Action | Result |
| --- | --- | --- | --- |
| ≤12:17 | P06 | read the P06 instruction | scope: folder 12, files 00–18; no product build; no mass install |
| 12:17:52 | P06 | cloned hermes-agent, deepseek-harness, grok-build, claude-code, codex to /tmp/p6 at pinned commits | not shipped; commits in S-149…S-154 |
| 12:18:50–12:18:59 | P06 | E-P6-1 harness code probe; 17 Claude Code doc pages downloaded as Markdown | evidence/E-P6-1; hashes in E-P6-0 |
| 12:21–12:23 | P06 | E-P6-2 probe of the 30 skill repos at pinned commits; 10 papers (PDF + text) downloaded and read at the cited sections | evidence/E-P6-2; E-P6-0 |
| 12:30–12:35 | P06 | E-P6-4 resource probe (worktrees; full sqlglot pytest serial and 2 concurrent) | v1 discarded (`-x` masked results; kept at /tmp/p6, not shipped); v2 = evidence/E-P6-4 |
| 12:36–12:38 | P06 | 30-skill activation matrix generated; taskgraph.py + Phase 2 graph written | 05 CSV; evidence/phase2_taskgraph.json |
| 12:41–12:49 | P06 | wrote 01–04, 06–18 | — |
| 12:48:14 | P06 | E-P6-3 final run (validation, seeded faults, replay, makespan by cap, N4→A5 what-if) | evidence/E-P6-3 |
| 12:49–12:52 | P06 | 00 summary; appended S-130…S-172, D-31…D-41, R-38…R-46, IR-061 via tools/append_ledgers_p06.py (idempotent) | P06 complete |

Problems hit and fixed:
- The first E-P6-4 run used `pytest -x`, which stopped at the first failure and hid the rest of the suite. It was discarded and re-run without `-x`.
- The serial-only failure of `test_generator_memory` was recorded as R-38/U-P6-04, not explained away.
- 01 originally said "see repo" for the Grok Build licence. The LICENSE file was read (Apache-2.0) and the row corrected.
- 01 originally implied that all docs were downloaded as Markdown. It now separates hashed Claude Code downloads from reader-fetched pages.
- D-36 was first drafted with the wrong hook names and was corrected against 06 (guard.py, log_event.py).
- The auto-update question was resolved from the docs: overview.md says Homebrew installs do not auto-update (R-39).

Boundary compliance:
- No harness, model, plugin or skill was installed or run on the team Mac.
- No product was built.
- The kit and starter were not executed. sqlglot was cloned from the pinned checkout /tmp/br/sq into /tmp/p6/res for the test runs; /tmp/br/sq was not modified (its only untracked file is the P05 .coveragerc).
- No majority voting was used as a decision mechanism, and no invented probabilities or benchmarks appear.
- Clones and paper texts are not in the ZIP (only hashes and commits).

## P06 acceptance checklist
- [x] Named environments investigated (Claude Code, Codex, Grok Build, Hermes Agent, DeepSeek Harness), with code read where public (01, E-P6-1)
- [x] Available vs unverified features distinguished by evidence class; all CC behaviour is UNTESTED until T0 (01, 17, 18)
- [x] All 30 repos considered at pinned commits (05 CSV, E-P6-2)
- [x] Routing designed (03)
- [x] Hierarchy responsibilities defined (04)
- [x] Harness specified (07)
- [x] Loops bounded (08: maxTurns, retries, depth 1, circuit breaker)
- [x] Memory and context continuity addressed (09, D-38)
- [x] Graph vs task-queue decision documented and tested (11, D-31, E-P6-3)
- [x] Security addressed (12, D-39, R-40…R-42, R-46)
- [x] Evaluation is measurable (13)
- [x] Dev and product layers separated, with a CI boundary test (14, 15, D-34)
- [x] Implementable on the M4 Pro / 24 GB and by the deadline (16, 17; ≈ 1.25 h infrastructure; E-P6-4 memory budget)

## P07 — Winning Technical Hypotheses & Algorithmic Architecture Design (2026-11-21)

| Time (UTC) | Protocol | Action | Result |
| --- | --- | --- | --- |
| ≤12:52 | P07 | read the P07 instruction | scope: folder 13, files 00–18; no product build |
| 12:53:10 | P07 | re-fetched SCORING.md | sha256 26a9941ca2980d8d…, identical to P02 |
| 12:53:21–12:53:35 | P07 | fetched track page; extracted the top-50 standings | E-P7-0 (S-174/S-175) |
| 12:54–12:58 | P07 | council: 3 designers with different lenses on a dossier-free brief; cross-family spawns (gpt/gemini/grok/opus) errored | evidence/council (S-180; R-51) |
| 12:55:48 | P07 | E-P7-1 tests.json structure | evidence/E-P7-1 |
| ≤12:59–13:00:33 | P07 | E-P7-3 in-box CPU probe; first run contaminated by the sandbox ddtrace plugin, discarded (kept at /tmp/p7, not shipped); E-P7-3b shadowing check | evidence/E-P7-3 |
| 13:01:57 | P07 | E-P7-4 score arithmetic | evidence/E-P7-4 |
| 13:02:41 | P07 | E-P7-2 patch anatomy (re-run with scope profile breakdown) | evidence/E-P7-2 |
| 13:03–13:20 | P07 | verified council code citations in the pinned source; wrote 01–18, CSVs and diagrams; re-checked the brief's §11/§13/§14 wording; NameRTS title erratum (13:10) | — |
| ~13:15 | P07 | rendered all 15 Mermaid blocks with mermaid-cli@11 | 13_ARCHITECTURE_DIAGRAMS/rendered (EV syntax only) |
| ~13:25 | P07 | appended S-173…S-185, D-42…D-48, R-47…R-54, IR-062 via tools/append_ledgers_p07.py (idempotent) | P07 complete |

Problems hit and fixed:
- The first E-P7-3 run was dominated by a sandbox-only ddtrace pytest plugin. It was discarded and re-run with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`.
- E-P7-3b showed that the pytest child had imported the original tree. The S7/S9 numbers are therefore labelled "overhead of unpatched code", not overlay fidelity.
- The first patch-anatomy pass misclassified two comment + fixture commits; it now classifies by all touched files.
- 14 first mislabelled our own combinations with the brief's §11 letters A–G. It was rewritten to evaluate the brief's actual list first.
- The NameRTS title in P05 was wrong (D-48 erratum; P05 untouched).
- A stray literal `13_*` folder created by a shell glob was merged into the real folder and removed.

Boundary compliance:
- No product was built.
- The kit and starter were not executed. Sample data was read as data. Answers were used only in aggregate, with no per-commit failing lists written.
- The pinned checkout /tmp/br/sq was not modified; tests ran on a clone in /tmp/p7/sqc.
- No patch→test or edit-kind→test table was created.
- There are no invented probabilities and no benchmark claims. The council decided nothing by vote.

## P07 acceptance checklist
- [x] Seven or more distinct architectures explored (A–H, 01–08)
- [x] Technical differences explained (01 §3, distinctness note)
- [x] Relationship to the actual score established (01 §1, 10, E-P7-4)
- [x] Python-specific characteristics considered (03 §6b, 05, 08 §9, 11)
- [x] Research accurately represented, original vs ours separated (04, 12 CSV; erratum D-48)
- [x] Safety and uncertainty addressed: formal vs empirical (05 §6, 06)
- [x] Worker scheduling treated separately (07)
- [x] Compliance considered (05 §2, 08 §11, 14 N-6, S-174 quotes)
- [x] At least two hybrids evaluated (14: brief A–G + N-1…N-7)
- [x] Unseen-change risks documented (11)
- [x] Phase 2 experiments specified with all 8 fields (15)
- [x] Self-challenge of the preferred architecture (17 G)
- [x] Traceability (12 CSV, S-173…S-185)

## P08 — Integrated RWX System Architecture & Engineering Blueprint (2026-11-21)

| Time (UTC) | Protocol | Action | Result |
| --- | --- | --- | --- |
| 13:23:40 | P08 | read the P08 instruction | scope: folder 14, files 00–20; no implementation |
| ~13:24 | P08 | read kit README, Dockerfile, selector.py, requirements.lock, Makefile as data (not executed) | S-186…S-189 |
| ~13:27 | P08 | E-P8-1 map format probe | evidence/E-P8-1 (S-192) |
| ~13:28 | P08 | E-P8-2 runtime primitive probe | evidence/E-P8-2 (S-193) |
| ~13:29 | P08 | E-P8-3 packing economics probe | evidence/E-P8-3 (S-194) |
| 13:30 | P08 | generated the Phase 2 DAG; validated with P06 taskgraph.py | E-P8-4, 0 errors (S-195) |
| ~13:31–13:46 | P08 | wrote 02–20, then 01 and 00; fetched Python cmdline and coverage process docs (~13:33) | — |
| ~13:45 | P08 | rendered 9 Mermaid blocks with mermaid-cli@11 | diagrams/*.svg (syntax only) |
| 13:46:05 | P08 | appended S-186…S-195, D-49…D-64, R-55…R-62, IR-063 via tools/append_ledgers_p08.py (idempotent) | P08 complete |

Problems hit and fixed:
- P07's "≈26k unique bitsets" was a line_bits row count; corrected to 6,958 / 2,414 (D-57; P07 untouched).
- P07's T3 cap cost(S) ≤ cost(ALL) never binds under optimal packing; replaced (D-55).
- The first DAG exceeded the available time; K20 (N-2) and K22 (XC-lite) were made optional. A 0.5 h shortfall at cap 3 remains and is recorded (R-62, UE-12).
- DEGRADED_NO_MAPS was simplified to RUN_ALL, because T1 condition 4 needs the fixture map.
- 19 first stated X-04 under --cpus=8; corrected to the kit Makefile flags (2 cores, 4 GB).
- D-51 first omitted that build-time coverage is officially permitted; the rejection is now stated as a design preference, not compliance.
- 15 listed A5 as the Dockerfile owner, conflicting with the DAG (K02 = A7); fixed.

Boundary compliance:
- No product was built; no starter project was modified.
- The kit was read as data only; neither `make sample` nor any kit file was executed (UE-16).
- No patch→test or edit-kind→test table was created.
- No benchmark or rank claims; hours and safety are labelled HYPOTHESIS.
- No consolidated P07 package or other agents' dossiers were received; none are claimed.

## P08 acceptance checklist
- [x] All P07 candidates considered (14/18 §1)
- [x] One primary and one backup justified (14/18, D-49/D-50)
- [x] All product modules defined (14/03, 14/07)
- [x] Interfaces documented (14/07)
- [x] Build-time and runtime separated (14/02, 04, 05, 15)
- [x] Data structures specified (14/08)
- [x] Selection logic described (14/09, 10)
- [x] Scheduling integrated (14/11, 12)
- [x] Safety and fallback defined (14/13)
- [x] Official restrictions incorporated (14/14)
- [x] Agent ownership allocated (14/16)
- [x] Task DAG complete and validated (14/17, E-P8-4)
- [x] Phase 2 can begin without inventing architecture; 16 open decisions with defaults (14/19, 14/20)

## P09 — RWX Proof-of-Work, Benchmark Engineering & Experimental Validation (2026-11-21)

| Time (UTC) | Protocol | Action | Result |
| --- | --- | --- | --- |
| 13:47:14 | P09 | read the P09 instruction | scope: folder 15, files 00-16; experiments designed, not claimed |
| ~13:47-13:48 | P09 | re-read SCORING.md, kit README, score.py and selector.py as data (not executed) | S-196, S-197 |
| 13:48:39 | P09 | E-P9-1 baseline re-implementation | evidence/E-P9-1 (S-198) |
| 13:49:18 | P09 | E-P9-2 scorer conformance corpus (41 cases) | evidence/E-P9-2 + scorer_corpus (S-199) |
| 13:49:48 | P09 | E-P9-3 scheduling benchmark (1,230 sets) | evidence/E-P9-3 (S-200) |
| ~13:50-13:55 | P09 | wrote 01-08; checked sqlglot for lru_cache/@cache (0 uses) | D-75 |
| 13:56:32 | P09 | E-P9-4 hash seed isolation probe | evidence/E-P9-4 (S-201) |
| ~13:56-14:02 | P09 | wrote 09-16 and 00; re-read the P09 brief stage lists to check coverage | — |
| 14:02:54 | P09 | appended S-196..S-201, D-65..D-75, R-63..R-69, IR-064 via tools/append_ledgers_p09.py (idempotent) | P09 complete |

Problems hit and fixed:
- P08 19 reused the ID X-10; the new experiment is X-16 (D-65).
- UE-06's decorator default detects nothing at eb11aec (D-75).
- Brief corrections: 1,614.1 s is the practice baseline, not the 30 samples; "no empty workers" is not an official rule (D-66).
- The first 07 draft failed on an f-string brace; rewritten with a template. Its first k=3 excess range (0.36-2.8 s) was corrected to 0.36-3.46 s after recomputing from E-P9-3.
- 06 D-70 first stated "all three hold" for a two-part rule; rewritten as an either/or.
- 08 had a garbled dependency-footprint row; rewritten.
- 09 rule mapping first misassigned R7/R8 for config, new-file and rename categories; corrected against P08 09 §4. GC-14..16 (inheritance, refactoring, unsupported syntax) were added after re-reading the brief.
- The P09 gate names collided with the P08 milestones G1-G3; renamed AG1-AG7 (D-73).
- The labelling arithmetic showed n = 448 is not reachable in the window; recorded (R-65, D-74).

Boundary compliance:
- No product was built; no starter project was modified.
- The kit was read as data only; neither `make sample` nor score.py was executed (UE-16).
- No patch->test or edit-kind->test table was created; sample answers were used only for aggregate bounds.
- All Phase 2 experiments are PLANNED; ledger rows with placeholders are marked ILLUSTRATIVE.
- The leaderboard was not re-read in P09 (last reading 12:53:21Z, E-P7-0).

## P09 acceptance checklist
- [x] Baseline reproduction specified (15/01, E-P9-1)
- [x] Official scoring represented accurately (15/03, 15/07, E-P9-2)
- [x] Input/output correctness covered (15/02)
- [x] Test-selection safety covered (15/03, 15/04)
- [x] Worker scheduling evaluated independently (15/07, E-P9-3)
- [x] CPU and memory profiling planned (15/08)
- [x] Architectures comparable fairly (15/05, 15/06)
- [x] Ablations defined (15/06)
- [x] Generalization testing defined (15/09)
- [x] Adversarial failure cases documented (15/11)
- [x] Final acceptance gates measurable (15/12)
- [x] Methodology executable locally in Phase 2, except authoritative x86 CPU timing (15/16 §3, R-67)
