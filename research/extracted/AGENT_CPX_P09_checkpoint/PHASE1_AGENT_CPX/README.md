# PHASE1_AGENT_CPX — Empirical Verification & Proof-of-Work Agent

Dossier version: P09 v1.0 (P01–P08 v1.0 preserved) · created 2026-11-21T09:57Z · P02 update ~10:09Z · P03 ~10:28Z · P04 ~10:50Z · P05 ~11:26Z · P06 ~12:52Z · P07 ~13:25Z · P08 ~13:46Z · P09 ~14:03Z · cumulative across P01–P11 (never replaced, only versioned).

| Item | Value |
| --- | --- |
| Agent ID | CPX (Perplexity Computer) — self-assigned; the P01 template left the ID and specialization blank |
| Specialization | Empirical verification, reproduction and proof-of-work across all three candidate tracks |
| Protocol status | P01 complete (v1.0) · P02 complete (v1.0) · P03 complete (v1.0) · P04 complete (v1.0) · P05 complete (v1.0) · P06 complete (v1.0) · P07 complete (v1.0) · P08 complete (v1.0) · P09 complete (v1.0) · waiting for P10 |
| Track | RWX Blast Radius only (final selection per P02; D-06 supersedes D-02) |
| Hard deadline | Sun 22 Nov 2026 16:00 UTC (21:30 IST), all tracks |

## How to read this dossier
- `00_AGENT_PROFILE/` who I am, what I own, what I do not own.
- `01_OFFICIAL_SOURCES/` the source register, hashes and verbatim snapshots of the official rule files.
- `02_CAPABILITY_CONTEXT/` the nine-part architecture, hardware, and the 30-skill catalogue as supplied.
- `03_RESEARCH_METHODOLOGY/` the plan, the verification rules and the evidence standard.
- `04_INTELLIGENCE_RECORDS/` numbered intelligence records (IR-xxx). Each has an evidence class.
- `05_DECISION_LEDGER/`, `06_RISK_REGISTER/`, `07_PROTOCOL_LOG/` governance.
- `08_RWX_OFFICIAL_INTELLIGENCE/` (P02) RWX specification, exact scoring maths, contracts, compliance, limits, final evaluation, traceability, open questions; `tools/` holds the independent reference scorer and reproducible calculations.
- `09_RWX_COMPETITIVE_INTELLIGENCE/` (P03) timestamped board snapshots, the complete score register, distribution, gaps, submission dynamics, public competitor intelligence (README-level), approach classification, score economics, final-vs-practice risks, ranked opportunities, red team, traceability; `tools/` and `public_repos/` reproduce it.
- `10_RWX_CAPABILITY_AND_RESOURCE_MAPPING/` (P04) nine-part mapping, 30-skill audit, model and agent allocation, harness/plugin/graph/research/hardware maps, dev-vs-product separation, capability matrix, integration costs, resource risks, Phase 2 blueprint; `tools/` and `evidence/` reproduce E-P4-0..2.
- `11_RWX_RESEARCH_AND_ALGORITHM_INTELLIGENCE/` (P05) 28-record research bibliography, RTS foundations, Python RTS, NameRTS deep analysis, dynamic/static/graph/coverage research, risk and safety models, scheduling, prioritisation vs selection, evidence matrix, reproducibility and licence audit, transfer matrix, hypotheses, Phase 2 queue, unresolved questions; `tools/` and `evidence/` reproduce E-P5-0..6.
- `12_AGENTIC_HARNESS_AND_ORCHESTRATION/` (P06) harness ecosystem comparison, nine-part operating architecture, model routing, agent hierarchy, 30-skill activation matrix, tool/plugin registry, harness, bounded loops, memory/context, deterministic control plane, task graph, security, evaluation, dev-time vs product-time boundary, priorities, Phase 2 blueprint, unresolved questions; `tools/` and `evidence/` reproduce E-P6-0..4.
- `13_RWX_WINNING_ARCHITECTURES/` (P07) eight architectures A–H with a reasoned 1–10 matrix, algorithm portfolio A–R (CSV), scoring optimisation against the official formula, generalization, research traceability (CSV), 15 validated-syntax Mermaid diagrams, novel combinations, Phase 2 experiments X-01…X-11, risks, preferred hypothesis CPX-1 with recommendations A–H, unresolved questions; `tools/` and `evidence/` reproduce E-P7-0..4; `evidence/council/` holds the three designer hypotheses.
- `14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/` (P08) integrated engineering blueprint: decision register D-49…D-64, system context, components M0–M10, build and runtime pipelines, data flow, interface contracts, data structures, selection algorithm, graphs, scheduling, budget, fallback, compliance, directory layout, agent ownership, 27-task validated DAG, primary CPX-P and backup CPX-B, Phase 2 blueprint, 16 unresolved decisions; `tools/` and `evidence/` reproduce E-P8-1..4; `diagrams/` holds 9 rendered Mermaid diagrams.
- `15_RWX_EXPERIMENTAL_VALIDATION/` (P09) experiment architecture: baseline reproduction, I/O tests, selection correctness and statistical bounds, safety validation, architecture comparison matrix (CSV), ablations, scheduling benchmarks, CPU/memory profiling, generalization (16 change strata), determinism, 26 adversarial cases, acceptance gates AG1–AG7, priority queue, benchmark ledger schema (CSV), decision rules ER-1…ER-16, Phase 2 runbook; `tools/` and `evidence/` reproduce E-P9-1..4; `evidence/scorer_corpus/` holds 41 scorer test outputs. All Phase 2 experiments are PLANNED.
- `MANIFEST.json` every file with size and SHA-256.

## Three most important P01 findings
1. **Time.** The cutoff for all three tracks is Sun 16:00 UTC, about 30 h after P01. That leaves under 3 h per remaining protocol (P02–P11) if nothing gets built in parallel. See RISK R-01 and DECISION D-03.
2. **Tracks are not exclusive.** The official rules say: "Enter as many tracks as you like. One team can win more than one." The real question is how to split effort across tracks, not which one track to pick. (IR-002)
3. **Eligibility.** Entrants must be current students registered with a school email. Teams have at most two people. All code must be MIT-licensed. If any of these is not met, the whole programme is moot. (IR-002, R-02)

## P02 — most important findings (details: `08_RWX_OFFICIAL_INTELLIGENCE/00_EXECUTIVE_SUMMARY.md`)
1. The score is exactly reproducible from SCORING.md. `tools/ref_scorer.py` implements it and passes 26 boundary checks.
2. One miss (300 s) is more than double the best practice total (131.5 s at ~10:02 UTC). Zero misses on unseen change kinds decides the final.
3. Only the busiest worker's load is charged, so spare capacity on other workers and the 94 zero-millisecond tests are free insurance (D-10).
4. Patch-keyed and edit-kind-keyed tables are prohibited. Mutation tables and trained models are treated as prohibited until the organisers say otherwise (D-08 corrects the pre-P01 blueprint).
5. Inside the final's 1 s tie band the earliest submission wins (D-12).

## P03 — most important findings (details: `09_RWX_COMPETITIVE_INTELLIGENCE/00_EXECUTIVE_SUMMARY.md`)
1. The full board was collected: 228 teams at 10:16:24 UTC (230 at 10:20:27). The page order is not the ranking. Best 131.5 s, median 224.4 s.
2. A score under 300 s means zero practice misses. 146 of 228 teams are there, so the top is decided by precision at zero misses.
3. Public READMEs show that a clean 30-commit sample does not predict hidden results (one team: 139.7 → 1620.7 s).
4. The public field converges on coverage maps + packing + fallbacks. The top-5 approaches are UNKNOWN.
5. Red team: the current design is the consensus design. D-15..D-17 clarify mutation validation and open a gated test of dynamic verification.

## P04 — most important findings (details: `10_RWX_CAPABILITY_AND_RESOURCE_MAPPING/00_EXECUTIVE_SUMMARY.md`)
1. Product = stdlib-only selector + precomputed maps; no development tool, skill or model ships (D-19).
2. 30 skills audited individually: 2 ACTIVATE, 5 ADAPT, 1 REFERENCE, 5 IGNORE, 17 REJECTED (02, D-22).
3. Measured in sandbox: stdlib import/symbol graph ≈ 1.3 s / 75 KB (E-P4-1); Graphify AST graph ≈ 10 s / 6.9 MB with 2,632 INFERRED edges, so dev-time only (E-P4-2, D-20).
4. Claude Code primary + different-family reviewer; 7 agents with path ownership and worktrees; no voting (D-21, D-24, D-25).
5. Mac = correctness; CPU timing only on native x86 (D-23). Phase 2 DAG and gates in 14.

## P05 — most important findings (details: `11_RWX_RESEARCH_AND_ALGORITHM_INTELLIGENCE/00_EXECUTIVE_RESEARCH_SUMMARY.md`)
1. NameRTS (ISSTA 2026, arXiv:2605.25356) is the strongest Python RTS evidence. Its paper-reported 69.90% / 99.6% safe re-aggregate exactly from the released artefacts (E-P5-6). They are not RWX results, and the tool was not run.
2. Measured on sqlglot:
   - the import-time closure covers 27.7% of modules per test file (NameRTS's projects: 83.27%);
   - the static import closure misses lazily loaded dialect modules in 38/60 test files;
   - 28.7% of covered lines belong to no test (import time);
   - unpruned name propagation saturates at about 68% at any granularity.
3. Eight workers is not always optimal. Run-all is best at k = 4 (36.817 s), and k = 8 was optimal in 0/2,400 sampled selections. Use LPT with k chosen per commit (D-28).
4. No third-party RTS code in the product (NameRTS Apache-2.0, BabelRTS GPL-3.0); independent stdlib re-implementation with citation (D-26).
5. Candidate C3 hybrid (coverage backbone + checksums + shared-variable/registry/add-remove rules + fixture map + fallback) is a HYPOTHESIS, gated on 0 misses in blind experiments (D-27, D-29).

## P06 — most important findings (details: `12_AGENTIC_HARNESS_AND_ORCHESTRATION/00_EXECUTIVE_SUMMARY.md`)
1. More agents stop helping at 3. The Phase 2 makespan is 16.0 h at every cap from 3 to 7 (E-P6-3), and moving N4 to A5 reaches the 14.75 h critical path (D-40). Use ≤ 3 workers at depth 1 (D-32).
2. No graph engine is needed. A JSON task graph plus a 168-line stdlib validator caught 6/6 seeded faults deterministically (D-31).
3. One full sqlglot test run peaks at 2.07 GB RSS, so allow ≤ 2 concurrent runs on the Mac (E-P6-4). `test_generator_memory` failed 3/3 serial runs and passed 4/4 concurrent runs; it is nondeterministic (R-38).
4. Tests decide. Debate and voting are not decision mechanisms, and cross-family review is advisory (D-33; papers S-160, S-162, S-163, S-165).
5. Claude Code controls are OFFICIALLY DOCUMENTED but UNTESTED here: there is no public harness source, and the sandbox fails open without `failIfUnavailable`. T0 checks come first. The dev layer never ships (D-34).

## P07 — most important findings (details: `13_RWX_WINNING_ARCHITECTURES/00_EXECUTIVE_SUMMARY.md`)
1. The score is decided by misses, `[]` on harmless commits, heavy-test leakage, fallback rate and CPU, not by dependency-model sophistication. Dropping a 5 ms test pays only if P(fail) < 1.7e-5, and `[]` pays only if P(breaking) < ≈0.7–1.3% (exact, E-P7-4).
2. On the 30 samples, 12 commits are harmless, and 9 of those are real code edits. Coverage and static analysis cannot certify those 9, but running the cheap candidate tests in-box can, and the track page allows it ("allowed and charged"). That is execute-to-certify (H, XC-lite).
3. Measured in-box overhead (0.17–0.48 s/commit, sandbox) exceeds the ≈0.125 s/commit headroom implied by the 130.8 leader, *if* the practice batch resembles the samples (TI). XC must be selective and cheaper, and a pytest child silently imported the unpatched tree (E-P7-3b, D-44).
4. Preferred hypothesis CPX-1 = coverage backbone + rules R1–R8 + T1 no-op (with a source-reading-test condition) + evidence tiers + LPT/k-sweep/slack fill + gated XC-lite (D-42, D-43). Without XC: D + E + F.
5. Errata and discrepancies: the brief's "30 samples / 1,614.1" mixes the sample count with the ≈40-commit practice baseline. The NameRTS title in P05 was wrong (D-48). The council was same-family (R-51).

## P08 — most important findings (details: `14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/00_EXECUTIVE_ARCHITECTURE.md`)
1. PRIMARY = CPX-P: function-level coverage backbone + rules R1–R8 + T1 no-op proof + uncertainty tiers with L1/L2/L3 widening + k-sweep packer; XC-lite off until X-01. BACKUP = CPX-B without the name graph and def BFS. Neither is benchmark-validated (D-49/D-50).
2. Maps are built offline and committed: binary zlib bitsets of 221 KB decode in 0.01 s in the sandbox (E-P8-1). The selector is stdlib-only, single-process and acyclic (D-52/D-53/D-62).
3. Errors never produce invalid output: an internal error gives that commit's RUN_ALL line; a fatal error exits 2 with empty stdout (D-54).
4. Errata to P07, with P07 text preserved: 6,958 / 2,414 unique bitsets, not ≈26k (D-57); the T3 cap never binds and is replaced (D-55).
5. The 27-task Phase 2 DAG validates with 0 errors, but at cap 3 its estimated 21.0 h makespan exceeds the 20.5 h to the freeze by 0.5 h (R-62, UE-12).

## P09 — most important findings (details: `15_RWX_EXPERIMENTAL_VALIDATION/00_EXECUTIVE_SUMMARY.md`)
1. Baseline reproduced with our own code: the starter costs 40.349 s per commit, 1,210.470 s on the 30 samples with 0 misses. Run-all with a k-sweep costs 36.817 s per commit; the oracle costs 94.351 s (E-P9-1). The kit itself was not run (UE-16).
2. ref_scorer agrees with the SCORING.md text on all 40 decidable cases; one edge-case difference from score.py (integer literals > 4,300 digits) is to be fixed (E-P9-2).
3. LPT + k-sweep reached the lower bound on all 1,230 benchmark sets; a fixed k = 8 was never optimal (E-P9-3).
4. Under `python -I` the hash seed is ignored and str-set order varies between runs, so output order must come from sorting (E-P9-4, D-71).
5. Errata, with the original text preserved: X-10 collision → X-16 (D-65); UE-06's decorator detector finds nothing at eb11aec (D-75); "no empty workers" is hygiene, not an official rule (D-66). Labelling throughput makes n = 448 held mutants unrealistic, so XC-lite stays off (D-74, R-65).

## Change log
| Version | Time (UTC) | Change |
| --- | --- | --- |
| P01 v1.0 | 2026-11-21 ~10:00 | initial dossier (sections 00–07) |
| P02 v1.0 | 2026-11-21 ~10:09 | added 08_RWX_OFFICIAL_INTELLIGENCE; appended S-019..S-022 and S-018u to the source register, D-06..D-13, R-01u/R-02u/R-09..R-15; P01 rows untouched |
| P03 v1.0 | 2026-11-21 ~10:28 | added 09_RWX_COMPETITIVE_INTELLIGENCE (13 files + snapshots/tools/public_repos); appended S-023..S-039, D-14..D-18, R-16..R-21, IR-040; P01/P02 rows untouched |
| P04 v1.0 | 2026-11-21 ~10:50 | added 10_RWX_CAPABILITY_AND_RESOURCE_MAPPING (00–14 + tools + evidence); appended S-040..S-096, D-19..D-25, R-22..R-31, IR-050; earlier rows untouched |
| P05 v1.0 | 2026-11-21 ~11:26 | added 11_RWX_RESEARCH_AND_ALGORITHM_INTELLIGENCE (00–17 + tools + evidence); appended S-097..S-129 and S-084u (Yoo & Harman DOI correction), D-26..D-30, R-32..R-37, IR-060; earlier rows untouched |
| P06 v1.0 | 2026-11-21 ~12:52 | added 12_AGENTIC_HARNESS_AND_ORCHESTRATION (00–18 + tools + evidence); appended S-130..S-172, D-31..D-41, R-38..R-46, IR-061; earlier rows untouched |
| P07 v1.0 | 2026-11-21 ~13:25 | added 13_RWX_WINNING_ARCHITECTURES (00–18 + diagrams + tools + evidence + council); appended S-173..S-185, D-42..D-48 (incl. NameRTS title erratum), R-47..R-54, IR-062; earlier rows untouched |
| P08 v1.0 | 2026-11-21 ~13:46 | added 14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE (00–20 + diagrams + tools + evidence); appended S-186..S-195, D-49..D-64 (incl. P07 errata D-55/D-57), R-55..R-62, IR-063; earlier rows untouched |
| P09 v1.0 | 2026-11-21 ~14:03 | added 15_RWX_EXPERIMENTAL_VALIDATION (00–16 + tools + evidence + scorer corpus); appended S-196..S-201, D-65..D-75 (incl. P08 errata D-65/D-75), R-63..R-69, IR-064; earlier rows untouched |
