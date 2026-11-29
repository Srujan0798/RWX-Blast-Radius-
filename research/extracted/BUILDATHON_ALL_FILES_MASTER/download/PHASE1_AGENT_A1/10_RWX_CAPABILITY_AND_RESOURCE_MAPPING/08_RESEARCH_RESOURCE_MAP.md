# 08 — RESEARCH RESOURCE MAP

P04 FILE 08 | AGENT A1 | 2026-11-21 | Research -> engineering decision mapping. All citations verified by direct fetch (Crossref / Semantic Scholar / OpenAlex / arXiv / PyPI / official docs) by investigation R5 this cycle. Three P02 pointer-only claims are CORRECTED below (V4: conflicts logged, not averaged).

## 1. Citation corrections carried into the record (vs P02/S017 pointers)

| P02 pointer (S017) | P04 verified fact | Consequence |
| --- | --- | --- |
| Ekstazi = "Selective Regression Testing at Scale" (ICSE 2015) | Actual ISSTA 2015 paper: Gligoric, Eloussi, Marinov, **"Practical regression test selection with dynamic file dependencies"**, pp. 211-222, doi:10.1145/2771783.2771784; + demo paper "Ekstazi: Lightweight Test Selection", ICSE 2015, doi:10.1109/icse.2015.230 | Cite the verified titles; tool repo github.com/gliga/ekstazi |
| STARTS = "Elbaum et al. 2020 static+dynamic framework" | Actual: Legunsen, Shi, Marinov, **"STARTS: STAtic regression test selection"**, ASE 2017, pp. 949-954, doi:10.1109/ase.2017.8115710 (static RTS; the "Elbaum 2020" title is UNVERIFIED/likely confabulated) | Static-vs-dynamic framing retained; attribution fixed |
| Meta = "Heron et al., ICSE-SEIP 2018" | Actual: Machalica, Samylkin, Porth, Chandra, **"Predictive Test Selection"**, ICSE-SEIP 2019, pp. 91-100, doi:10.1109/icse-seip.2019.00018 (+ Engineering at Meta blog 2018-11-21) | Cite Machalica et al. 2019 |

## 2. Verified mechanism -> RWX decision table

| Source (verified) | Core mechanism | RWX engineering decision |
| --- | --- | --- |
| Rothermel & Harrold, safe RTS (TOSEM'97, doi:10.1145/248233.248262; framework ICSE'94) | Safe = provably selects every test that could expose faults, via CFG/edge marking on old-version paths | We cannot afford per-test CFG machinery at run time; a file-level transitive-closure SUPERSET is the implementable stand-in for safety; 1998 study (TSE, doi:10.1109/32.689399): coverage-based suites select better - supports G2 primacy |
| Ekstazi (ISSTA'15) | Track each test's dynamic file-dependency set; select tests whose set intersects changed files; no VCS integration needed; 32% avg end-to-end reduction (54% long suites) on 615 revisions/32 projects | The G1+G2+G3 design IS Ekstazi at build time with our permitted maps; coarse granularity + tiny bookkeeping beats fine granularity (decision: file-level primary) |
| STARTS (ASE'17) | Static RTS from type-dependency graph transitive closure; 35.2% tests selected, 81% of full runtime; no instrumentation | Static import closure = our conservative BACKSTOP for lines the old suite never covered (brand-new code in patched files); hybrid design (Zhang ICSE'18, doi:10.1145/3180155.3180198, title/venue verified) |
| Machalica et al., Predictive Test Selection (ICSE-SEIP'19) | Probabilistic model from historical (change,test,outcome) tuples; 2x infra cost cut, >95% individual failures, >99.9% faulty changes caught | NOT TRANSFERABLE: we have no failure history on a pinned commit, and a learned patch->tests mapping would brush the banned-table rule; transferable idea only: the safety budget (99.9% ~ our 300 s math) |
| Graham (BSTJ 1966; SIAM J Appl Math 1969, doi:10.1137/0117039) | List scheduling 2-1/m; LPT 4/3-1/(3m) worst-case makespan | LPT with m=8 => ~1.29x OPT; 28.8 s max test dominates ideal ~13 s balance -> LPT near-optimal; try k=1..8 exhaustively (near-free) |
| Weiser slicing (TSE'84, doi:10.1109/tse.1984.5010248 - see flag below); Horwitz-Reps-Binkley (PLDI'88, doi:10.1145/53990.53994) | Slice = reachability on dependence graphs | Python SDG impractical; PyCG recall 69.9% disqualifies as safety net -> slicing/PyCG = build-time refinement only (G4) |
| Li et al., CIA survey (STVR 2012, doi:10.1002/stvr.1475); Bohner-Arnold (ICSM'93, doi:10.1109/icsm.1993.366933) | CIA taxonomy: static/dynamic/history-based impact | Our pipeline = static CIA: diff -> changed entities -> impact map -> tests; keeps all expensive steps at build time |
| Zhang et al., Regression mutation testing (ISSTA'12, doi:10.1145/2338965.2336793); mutmut 3.8.1 / cosmic-ray 8.9.0 (PyPI verified) | Mutants to cheapen mutation testing; tools exist | OPTIONAL build-time self-audit: verify mutants of changed files are killed by selected tests; never per-patch at run time (CPU) |
| coverage.py docs (v7.17.4, official) | SQLite data files; --parallel-mode + combine; dynamic_context = test_function | The G2 construction recipe (one instrumented suite run -> per-test file/arc map) |

Flag: Weiser's widely-cited ICSE'81 original has no verifiable DOI record in the
databases reachable this cycle; cite the TSE 1984 version (doi:10.1109/tse.1984.5010248,
verified).

## 3. How research becomes an engineering decision (the pipeline)

citation -> mechanism -> permitted-artifact check (rules) -> map/graph (file 07) ->
replay experiment -> BENCHMARK_LEDGER row -> RULE_PROVENANCE.md entry (rule, citation,
experiment id, thresholds) -> audit-ready derivation chain. No rule ships without all
links present; this is the audit-survival requirement ("top entries are read") turned
into an artifact.

## 4. Open research questions queued for P05+ (not blocking Phase 2 start)

- PDF-level reading of Ekstazi/STARTS for any file-dependency edge cases (e.g., resource
  files, dynamic imports) worth mirroring in G5.
- Hybrid RTS (Zhang ICSE'18) details for the backstop design when coverage has no arc
  for a changed line.
- Any published work on selection under makespan+per-machine-cost objectives (ours adds
  the 2 s/worker term; literature treats plain makespan).
