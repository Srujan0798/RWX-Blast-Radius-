# 05 — DYNAMIC DEPENDENCY RESEARCH (RESEARCH AREA C)

P05 FILE 05 | AGENT A1 | 2026-11-21 | Sources: R006–R011, R019, R022. Ekstazi/STARTS/DeFlaker read in full from author-hosted PDFs.

## 1. Ekstazi — the file-dependency memoization pattern (ISSTA 2015, FULL TEXT)

Gligoric, Eloussi, Marinov, "Practical Regression Test Selection with Dynamic File Dependencies", ISSTA 2015, pp. 211–222, DOI 10.1145/2771783.2771784. Full PDF: users.ece.utexas.edu/~gligoric/papers/GligoricETAL15Ekstazi.pdf. Tool: github.com/gliga/ekstazi (ekstazi.org resolves there; Apache-2.0). Demo paper: "Ekstazi: Lightweight Test Selection", ICSE 2015, DOI 10.1109/icse.2015.230 [both FULL TEXT]. Correction logged: TravisEze13/Ekstazi does not exist (404).

### 1.1 Mechanism (precise)

Three phases A/E/C. Per test entity (class or method), the **C(ollect)** phase records the set of FILES the entity uses during execution:
- explicit file access — instrumentation monitors standard java.io open methods, tracking reads AND writes AND attempted opens of non-existent files (so later file creation invalidates);
- implicit access — classfiles: `java.lang.Class` objects loaded by a test and where each was loaded from, with "smart checksums" (hash parsed classfile bytes ignoring debug info);
- directories tracked; deps collected in constructors/setUp are appended to each test method.

**Cache**: one dependency file per test entity storing file names + per-file checksums. **A phase** = pure checksum equality check — "does not even need to analyze the old revision". New entities (no cache entry) are ALWAYS selected; first run selects everything. Options include `forcefailing` (re-run last-failing tests) — a failure-history lookup, i.e., exactly the pattern RWX bans; we note it to exclude it.

### 1.2 Safety, assumptions, cost

- No formal proof of Ekstazi itself ("we leave it as future work"); safety "follows directly from" the proven safety of class-dependency RTS and file-dependency partial builds; the underlying line is file-dependency memoization under determinism (they cite machine-verifiable proofs from Memoize/Fabricate/Christakis et al.). [FULL TEXT]
- The paper's granularity argument: **method-level dependency granularity is unsafe** (a new overriding method or changed field changes outcomes without the method executing) unless fields are also collected or revisions compared expensively — **classes/files are the safe cheap point**. [FULL TEXT §4.5–4.6]
- Gap: deps come only from OBSERVED runs; a flaky test's alternate dependency set is invisible; selection guarantee holds for the captured run. [FULL TEXT]
- Overhead: implied A+C ≈ 15% of full-suite runtime (AEC 68% vs AE 53% of RetestAll); worst cold-cache C phase ≈ 8× suite time (CommonsMath first run); two-pass (AE then offline C) supported. [FULL TEXT]

### 1.3 Evidence

615 revisions, 32 open-source Java projects, ~5M LoC, 83–641,534 test methods, RetestAll 8–2,565 s. Selection ratio 5–38% of entities. **End-to-end time 32% lower than RetestAll on average; 54% lower for long-running suites** (offline mode 47%/66%). vs FaultTracer (fine-grained ECFG-edge dynamic RTS): Ekstazi selects more (m% 14 vs 5) but end-to-end 76% vs 279% — "FaultTracer is even slower than RetestAll". Class-selection granularity beats method-selection end-to-end (Fig. 8). Apache CXF production: 2.74× faster over 189 revisions (54 h vs 148 h). Adopted in Apache Camel, Commons Math, CXF. [FULL TEXT]

### 1.4 RWX transfer (H-01)

This is the direct template: **per-test file-coverage sets + content hashes captured at baseline (build time, FREE), runtime = hash the files the patch touches (paths are given in the patch), select tests whose captured file set intersects.** No VCS diff of source needed at runtime; no failure history; artifact ≪ 20 MB. Python recipe: coverage.py `dynamic_context=test_function` per-test file/arc maps → per-test {file: content-hash} at pin. Mandatory safety rules adopted from Ekstazi: (a) tests with no baseline record are ALWAYS selected; (b) attempted opens/nonexistent-file semantics → treat file-set membership conservatively (add directory-level defaults for resource files). Ekstazi's `forcefailing`-style option is excluded (banned pattern).

## 2. STARTS — the zero-instrumentation static pattern (ASE 2017, FULL TEXT)

Legunsen, **August** Shi, Marinov, "STARTS: STAtic regression test selection", ASE 2017, pp. 949–954, DOI 10.1109/ASE.2017.8115710. Full PDF: cs.cornell.edu/~legunsen/pubs/LegunsenETAL17STARTS.pdf. Repo: github.com/TestingResearchIllinois/starts — license **NCSA** (per pom.xml/README; not Apache/MIT — IP-audit item).

Mechanism: class-level static RTS. Type-dependency graph (TDG): node = type; edge τ→τ′ if τ directly uses or inherits τ′; dependencies read in bulk from **constant pools** via `jdeps`; per-test-class transitive closure via yasgl (1.4 s for 41,960 nodes / 509,946 edges); changed types = per-type checksums of compiled classfiles (Ekstazi's checksum, chosen because timestamps are unreliable); impacted iff the test class reaches a changed type; storage inverted (type→tests map) because static deps are huge supersets. [FULL TEXT]

Safety: conservative on static edges → imprecise but safe; **unsafe only when a test→changed-type path exists solely via reflection** (the FSE'16 follow-up: "reflection was the only cause of unsafety of SRTS when compared with Ekstazi"). [FULL TEXT]

Evidence: 32 Maven projects; selects 4.4–84.7% (avg 35.2%); end-to-end 81.0% of RetestAll offline / 87.6% online; long-running subset 40.5% selected / 68.2% offline. [FULL TEXT]

RWX transfer (H-08): a Python STARTS analog — static import/name graph over the pin + reverse file→test index — is the **backstop for tests that have no baseline coverage record** (never executed, dynamically imported, newly added since the map) and a cheap cross-check on coverage misses. Python's reflection analogs to guard: dynamic imports, string-based module loading, module __getattr__, runtime rebinding (file 03 §1.3).

## 3. Static vs dynamic vs hybrid: what actually exists (citation hygiene)

- The claimed "A Comparison of Static, Dynamic, and Hybrid Regression Test Selection" (FSE 2018) **DOES NOT EXIST** — negative result verified against Crossref, Semantic Scholar, and Gligoric's complete publication list. [R3 investigation]
- The real comparative record: **Legunsen, Hariri, Shi, Lu, Zhang, Marinov, "An Extensive Study of Static Regression Test Selection in Modern Software Evolution", FSE 2016, pp. 583–594, DOI 10.1145/2950290.2950361** [METADATA + truncated abstract; no FSE 2019 extension exists — the "FSE 2019" version is a conflation; the OOPSLA 2019 "Reflection-aware static regression test selection" (DOI 10.1145/3360613) is a distinct paper]. Findings at abstract level: static RTS comparable in time, less precise than Ekstazi; safety studied at modern scale. Detailed numbers remain UNVERIFIED (full text closed) — flagged in file 12/17.
- **HyRTS** — Lingming Zhang, "Hybrid regression test selection", ICSE 2018, DOI 10.1145/3180155.3180198 [ABSTRACT via OpenAlex; ACM PDF Cloudflare-blocked]: the hybrid is ACROSS GRANULARITIES (method-level + file-level), motivated by the finding that file-level RTS can have LOWER overall testing time than finer-grained method-level RTS. Evidence: 2,707 revisions / 32 projects / >124M LoC. Full mechanism UNVERIFIED (paywalled).
- Adjacent verified records (Gligoric-page bibtex): Zhang et al. AST 2022 (analysis-based ∩ learning-based RTS, 10 projects); Greca et al. AST 2022 "Fastazi" (Ekstazi + FAST-L prioritization: first failure ~2× faster in median, 12 Java projects); Liu et al. FineRTS ISSTA 2023 (29 semantics-modifying change kinds refine Ekstazi+STARTS; 1,150 versions / 23 projects). [METADATA/bibtex]

RWX pattern adopted (H-06): coarse file-level selection refined by a finer mechanism ONLY where the coarse map is ambiguous — validated by HyRTS at scale and by Ekstazi's own coarse-beats-fine end-to-end results; consistent with our 2 s/worker + 300 s/miss economics.

## 4. DeFlaker — differential coverage, read in reverse (ICSE 2018, FULL TEXT)

CORRECTED CITATION (V4, logged D-026): Bell, **Legunsen, Hilton, Eloussi, Yung, Marinov**, "DeFlaker: Automatically Detecting Flaky Tests", **ICSE 2018**, DOI **10.1145/3180155.3180164**. (An internal pointer had "Bell/Kaiser/Mokhov, ISSTA 2018, 10.1145/3213846.3213874" — that DOI resolves to PerfFuzz; no such ISSTA paper exists. Deployment was TravisCI, not Google.) Full PDF via jonbell.net/publications/deflaker. Repo github.com/gmu-swe/deflaker.

Mechanism: git diff → changed locations classified (statement-level tracking / class-level tracking where statement-level is unsafe / none); per-test coverage of changed code dumped via surefire/failsafe extension; "marks as flaky any newly failing test that did not execute any of the changes"; also reports "diff has gone untested". Assumption: under determinism, executing changed code is NECESSARY for a change-caused failure. [FULL TEXT]

Evidence: live TravisCI on 96 Java projects; 87 previously unknown flaky tests in 10 projects; historical: 1,874 flaky of 4,846 failures, 1.5% false-alarm, 95.5% recall vs Maven rerun 23%. Overhead 4.5–4.6% avg vs JaCoCo per-test 32.9% / default 58.2%, Ekstazi 39.0%, Clover 79.0%. Granularity finding: hybrid statement+class changed-coverage detects ~11 percentage points more real events than class-level alone (88% vs 77%) — i.e., even class-level changed-coverage misses ~23% of real change-caused events. [FULL TEXT]

RWX transfer: (a) DeFlaker is a TRIAGE device, not a selector — we cannot drop a failing-looking test without risking the 300 s penalty; (b) its numbers QUANTIFY the coverage-superset gap: ~23% of real change-caused events can escape class-level changed-coverage — this is the empirical basis for keeping a static superset BEHIND the coverage map (H-01 + H-08 layered); (c) its 4.6% overhead figure shows per-test coverage instrumentation is affordable when it matters. [FULL TEXT]

## 5. Hybrid dynamic+static synthesis for RWX

Layered design (hypotheses; experiments in file 16):
1. **L1 coverage identity** (Ekstazi-style per-test file sets + hashes) — primary selector; safe for observed-run behavior.
2. **L2 name-graph superset** (NameRTS static core + STARTS analog) — backstop for uncovered/new/dynamic paths; over-approximate by construction.
3. **L3 conservative expansion triggers** — dynamic imports, getattr/`__getattr__` registries, shared-variable writes, fixture/conftest changes → expand to affected modules or, worst case, full suite.
4. **No-impact gate** — empty plan only when L1∪L2∪L3 all empty AND calibrated P(miss) threshold satisfied (file 09).

Trade-off table (file vs finer granularity, from full-text evidence):

| Axis | File-level (Ekstazi) | Function/line-level (testmon/HyRTS) | Name-graph (NameRTS) |
| --- | --- | --- | --- |
| Safety under determinism | High (captured superset) | Unsafe alone (new methods don't execute old lines) | High if unpruned (over-approximate) |
| Precision on collapsed imports | Low (7.42% skipping) | High where coverage exists | Medium (66.65% precision) |
| Cost at runtime | O(changed files) hash lookups | Block checksums + matching | Reachability over small graph |
| Cost at build | One instrumented suite run | Same | Same + static extraction |
| RWX fit | Primary | Refinement only | Backstop + refinement |

## 6. Conclusion list

1. File-dependency memoization is the only pattern with production-scale evidence of being both safe-enough and cheap-enough end-to-end. [R006]
2. Coarse granularity wins end-to-end; finer granularity buys precision that our scoring barely pays for. [R006, R010, R011]
3. Every dynamic technique needs a static backstop for the never-observed. [R008, R009, R012]
4. Coverage-based logic alone has a measured ~23% escape rate at class granularity — never stand alone. [R011]
5. Banned-pattern guardrails (failure-history reruns) appear INSIDE the classic tools (Ekstazi's forcefailing, pytest --lf); our design excludes them by construction. [R006, R021]
