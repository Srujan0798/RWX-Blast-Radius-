# 06 — PUBLIC COMPETITOR INTELLIGENCE

P03 FILE 06 | AGENT A1 | 2026-11-21 | Sources: S022 (GitHub census + READMEs, archived under snapshots/competitor_repos/), S018 (scores), S023 (Friday board) | Classes: PUBLICLY DOCUMENTED / INFERRED / UNKNOWN as marked

## Compliance note (protocol Section 8)

Only public artifacts were inspected: the GitHub search API and raw.githubusercontent.com README files of public repositories. No private repository, private account, restricted platform area, or authentication bypass was touched. No competitor code was copied or reused. Team→repo attributions below are stated only where the repo itself names the team (README text) or the username matches a board team name exactly; weaker attributions are marked probable/UNKNOWN.

## Census (VERIFIED counts, GitHub search API 2026-11-21T09:50Z)

- Search `blast-radius pushed:>2026-11-19`: **263 repos**; after filtering non-competition projects (unrelated "blast radius" tools, pre-existing repos): **236 competition-relevant**, essentially all created/pushed Nov 20–22.
- Language: Python 192 (81%), TypeScript 11, Rust 6, Go 3, none/other 24. Consistent with the sqlglot (Python) substrate.
- Description keyword incidence (of 236): "coverage" 16 (7%), "scheduling" 14 (6%), "worker" 11 (5%), "graph" 10 (4%), "map/precompute" 7 (3%), "impact" 5 (2%), AI/LLM 19 (8% — mostly marketing noise in unrelated repos). **Descriptions understate map-based coverage approaches; READMEs show nearly all serious entries are coverage-map based.**

## Identified teams: score ↔ repo ↔ documented approach

| Team (board) | Score / rank (09:52Z) | Repo (S022) | Documented approach (README) | Class |
| --- | --- | --- | --- | --- |
| Undertaker | 164.5 / 14 | StrikerX99/undertakers-blast-radius-v5 (+v1, v4) | Coverage maps (lines, fixtures, source reads, dict-value reads, recorded comparison operands); comparison re-evaluation on recorded operands; runtime fork probe runs small candidate groups, only completed passing tests removable; scheduler tries 1–8 workers scoring partitions in integer ms; map partitioned by source file for fast load | PUBLICLY DOCUMENTED |
| Anthony Teti | 175.5 / 26 | anthonyteti/buildathon-blast-radius | Two-run line coverage (with/without pre-import to separate module-body vs test execution; lazy-loading attribution); file reads + dir listings; dialect-class instantiation per test; static import graph; per-test CPU measured and scaled to recorded seconds | PUBLICLY DOCUMENTED |
| ERror 404 | 174.5 / 24 | (probable) arnav-goel05/rwx-blast-radius | See Error_404 row; the repo README names "Error_404 team entry"; board has BOTH spellings with different scores — two distinct teams or one team's two rows; DQ-rule watch item (same repo/commit ⇒ later submission disqualified) | PUBLICLY DOCUMENTED (repo), UNKNOWN (mapping) |
| Error_404 | 185.6 / 49 | arnav-goel05/rwx-blast-radius | Coverage profiles (lines + fixtures + optimizer-pool attribution incl. serialization); unidiff parsing; operand-bounded comparison evaluation; 1–8 worker makespan search; profiles generated on macOS arm64 / Py3.13 (platform-risk footnote in their own README) | PUBLICLY DOCUMENTED |
| Kieran Brennan | 197.0 / 69 | kieranbrennan1/blast-radius | sys.monitoring per-test isolated runs (lines, classes used, data files); AST old/new comparison (comment edits select nothing); `fastverify.py` runtime probe: run cheap candidates against patched code, drop passing ones; `func.__code__` bytecode swap for function-body-only edits; ~2.4 s/commit decision budget; "never an invalid run" all-tests fallback | PUBLICLY DOCUMENTED |
| Argus | 204.9 / 86 | zaehuncho/argus-blast-radius | README fetched; details not yet deep-read | PUBLICLY DOCUMENTED (repo), UNKNOWN (approach) |
| crypto-kidz | 205.2 / 87 | youssef-jeddi/crypto-kidz-blastRadius | sys.monitoring maps incl. PY_START (one-line lambdas), subprocess tracing via sitecustomize, imports incl. lazy loads, import-time execution, def-use for constants, per-subtest coverage for 3 heavy tests; `is`/`==` no-op swaps select nothing beyond source readers | PUBLICLY DOCUMENTED |
| 2696 | 216.4 / 102 | aghanem007/blast-radius | Offline map (~0.8 MB map.json.gz): per-test coverage contexts, files opened, classes used; comment-only→nothing, function-body→statement tests, class-level→class/subclass users, fixtures→openers, import-risk→everything; prerun.py warm fork probe | PUBLICLY DOCUMENTED |
| Fog of War | 245.2 / 121 | vs-githjk/fog-of-war (README 404 on main/master at fetch) | UNKNOWN | UNKNOWN |
| Eagle Eye | 304.4 / 146 | shanmukha-here/eagle-eye-blast-radius | Clean-base coverage + compile-validity check; comparison identity-vs-equality via observed operand types; patched-module import probe in bounded interpreter; explicit compliance statement: "No patch inputs, test durations, patch identifiers or failure labels are used" | PUBLICLY DOCUMENTED |
| dou186f | 503.2 / 171 | dou186f/blast-radius-dou186f | README is the UNMODIFIED starter README; actual selector unknown (score implies modification) | UNKNOWN |
| Billion | 578.4 / 185 | youngestbillionaire/billions | Not yet deep-read | UNKNOWN |
| Asymmetrical | 1,598.4 / 218 | AsymmetricalPBJ/Build26-Asymmetrical-RWX | README = unmodified starter README ("runs every test on every commit… scores badly"); consistent with a run-everything entry near baseline | PUBLICLY DOCUMENTED |
| SophiaOmri | 153.7 / 8 | sophiayuanproj/RWX---Blast-Radius (probable, username match) | Not yet deep-read | PROBABLE, approach UNKNOWN |

**No repo could be attributed to the top-4 teams (`67` 131.5, `1212` 136.1, `fortnite pirate token` 138.1, `ND` 144.9).** Their identities, repositories, and methods are UNKNOWN (they may have pushed after our census, or under names that do not match). Their scores are VERIFIED; any claim about their architecture would be speculation and is not made.

## The most consequential single public document: shrapnel's validation table

Repo `tfeng12753/shrapnel` (unmapped to a board name) publishes container-verified measurements under the official scoring configuration:

| Configuration | Simulated s (30 sample commits) | Misses | Verified |
| --- | --- | --- | --- |
| Full suite on every patch | 1,104.510 | 0 | container |
| Conservative Python selection | 651.870 | 0 | container |
| Targeted + child-process guard (earlier map) | 470.062 | 0 | container |
| Targeted + inline-pool map (default) | **166.316** | 0 | container (CPU 1.4–1.9 s/run) |
| Default + comparison relations | 115.907 | 0 | local only |
| Relations + probe budget 8 | **113.877** | 0 | local only, non-default |

Class: PUBLICLY DOCUMENTED (their claims), independently UNVERIFIED by us. Implications (INFERRED):
1. Third calibration point for C-01: full-suite-in-container = 1,104.5 s vs kit-LPT reproduction 1,210.5 s vs board baseline 1,614.1 s. The board baseline is specific to the starter's naive 3-worker split; none of these numbers contradict each other once the split and CPU accounting differ. C-01's practical impact stays nil.
2. A documented, miss-free **166.3 s** exists in the public record — matching our observed top-25 band. The architecture class is proven to reach the frontier's vicinity.
3. A documented **113.9 s** local result exists below today's best (131.5). If it container-scores as published and generalizes, the final frontier may be well below 131.5. This is the single most important open risk in the competitive picture.
4. Their stated target is "<100 s"; their config gating is chosen by **held-out mutant evaluation** (VALIDATION.md) — i.e., strong teams are explicitly engineering for the unseen-commit final, not for the sample board.

## General technical approaches observed across READMEs (all PUBLICLY DOCUMENTED)

1. **Offline map building at Docker build time** from the pinned sqlglot commit (explicitly allowed by the rules: "You may install sqlglot and run its tests during the build to make coverage or import maps"). Maps committed as JSON/gzip (0.8 MB scale), partitioned for fast load.
2. **Per-test tracing upgrades**: sys.monitoring with PY_START/PY_RETURN (catches one-line lambdas), subprocess tracing via sitecustomize, in-process pool attribution (pickling round-trips), setup/teardown attribution, import-time execution recording (lazy dialects), fixture file/dir reads, class instantiation, def-use for constants, per-subtest coverage for heavy tests.
3. **Patch classification**: AST old/new equality (comments/docstrings/formatting → select nothing), statement-level mapping, class-level vs function-body rules, fixture-change rules, import-risk → full suite, pytest config → full suite.
4. **Operand/relation narrowing** for comparisons: record operand types/values per comparison at the pinned commit; at patch time re-evaluate `is`/`==`/literal changes against recorded operands; widen when unknown.
5. **Runtime probes (dynamic pruning)**: fork a warm interpreter, apply patch, run small candidate groups, drop only tests observed to pass; guarded by expected-saving > CPU-cost and by time budgets (~2.4 s/commit observed in one README).
6. **Scheduling**: try all worker counts 1–8, LPT packing, integer-ms scoring, lower-bound pruning; spare-capacity top-ups.
7. **Engineering hygiene**: committed maps (builds in seconds vs minutes), map fingerprints, "never an invalid run" fallbacks, stderr logging, benchmark harnesses replicating official restrictions (cgroups, pids, network-off).

Source quality: READMEs are self-reported; scores self-consistent where stated; shrapnel's table is the only one with container-verified numbers. All attributions and scores cross-checked against the full standings snapshot. Confidence per row is in the table above.
