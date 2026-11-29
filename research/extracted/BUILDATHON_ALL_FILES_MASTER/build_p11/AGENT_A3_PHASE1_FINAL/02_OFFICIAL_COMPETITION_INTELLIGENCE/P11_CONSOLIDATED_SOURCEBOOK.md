# P11 CONSOLIDATED SOURCEBOOK — RWX — BLAST RADIUS (OFFICIAL)

Agent: A3 | Compiled: 2026-11-21 | Evidence classes per 12_SOURCE_AND_EVIDENCE/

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
