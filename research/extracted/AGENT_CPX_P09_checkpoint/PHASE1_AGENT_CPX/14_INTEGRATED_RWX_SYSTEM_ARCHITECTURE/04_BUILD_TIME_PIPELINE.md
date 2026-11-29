# 04 — Build-Time Pipeline (Layer A)
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

## 1. Where Layer A runs: offline, committed maps [AD D-51]
| Option | Facts | Verdict |
| --- | --- | --- |
| **(a) offline build, maps committed as plain files** | README: "Git submodules and Git LFS files are not fetched: clone sqlglot in the `Dockerfile` and commit maps as plain files"; repo ≤ 20 MB (S-186) [VF]. Measured coverage artifact 221 KB compressed (E-P8-1). | **SELECTED** |
| (b) generate maps inside `docker build` | Builds have "4 cores, 8 GB of memory, and 10 minutes" (S-174) [VF]. One coverage pass took 219 s in the P05 sandbox (≈ 103 s plain suite). A shuffled second pass (X-07) and an audit-trace pass would add more. "The final rebuilds every image after the cutoff" (S-186) [VF], so build-time nondeterminism (once-lines, timing) could change the final product after the deadline. | REJECTED as primary [RJ]; it is the reconsideration path if the repo budget is ever exceeded (it is not) |
| (c) ship the coverage DB (SQLite) | 7.4 MB, needs `sqlite3` queries at runtime | REJECTED (size, CPU; 08 §3) |

The Dockerfile still does three build-time things. All are allowed sources ("sqlglot's own repository at the pinned commit", "public package registries", S-186) [VF]:
1. Start `FROM python:3.13-slim@sha256:e48f59cdba69a3cbd9ed2cf0f348d90d45a8d350d98134cf1070bc106ee9ed90`. This is the kit digest, because "its Python and SQLite decide which sqlglot tests run" (kit Dockerfile comment, S-187) [VF].
2. Clone sqlglot at `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` into `/app/sqlglot`, then verify `git rev-parse HEAD` and `source_tree_sha256` from `maps/MANIFEST.json`. **The build fails loudly on mismatch.** It never silently ships a mismatched tree.
3. Copy `selector/` and `maps/`, run `python -m compileall -q /app/selector`, `chmod -R a+rX /app`. The README notes that files must be readable by `nobody`, and a mode-600 map would break the run (S-186) [VF].

The primary image runs **no** `pip install`, because the product is stdlib-only (D-19). The XC variant (K22) would add `pip install -r requirements.lock`, the way the README says the labelling environment was built (S-186).

## 2. Offline build stages (dev repo `build/`, never shipped)
Environment: GitHub-hosted x64 runner (D-23).
- `docker run --platform linux/amd64` of the kit base digest;
- `pip install -r requirements.lock` + `coverage==7.17.4`;
- `PYTHONPATH=<checkout>`, `SKIP_INTEGRATION=0`, `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` only where it does not change the suite (sandbox lesson, P07);
- network on, during the build only.

```mermaid
flowchart LR
  V0[V0 verify: commit sha, base digest, lock sha] --> S1[S1 static: spans, names, def-graph, classes, imports, test structure]
  V0 --> S2[S2 coverage pass 1: per-test contexts, patch=subprocess, concurrency=multiprocessing]
  V0 --> S3[S3 audit trace: open/listdir/scandir per test]
  S2 --> S4[S4 coverage pass 2: shuffled order]
  V0 --> S5[S5 flaky probe: 5 baseline runs]
  S1 & S2 & S3 & S4 & S5 --> P1[P1 derive: function bitsets, file/pkg users, flags, blind list]
  P1 --> P2[P2 pack + MANIFEST + size check]
  P2 --> P3[P3 validate: rebuild hash, query parity, compliance audit]
  P3 --> C[(commit product/maps)]
```

## 3. Artifact catalogue (every generated file)
| File | Purpose | Data structure (08) | Generation process | Inputs | Size: measured / plan | Runtime consumer | Compliance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `maps/MANIFEST.json` | provenance, integrity, compatibility | JSON object (08 §3) | P2 writes sha256 of every artifact + build inputs | all artifacts, lock, digest, commit | < 5 KB (plan) | M1 `check_artifacts` | keyed to the pinned commit; contains no test outcomes |
| `maps/tests_index.json` | defines the map test index (ids in sorted order) | JSON list[str] | P1 from coverage contexts ∪ collected ids | pytest collection at eb11aec | ≈ 100 KB raw (1,620 ids, plan) | M4 → DS-2 translation | ids only (D-09) |
| `maps/cov.bin.z` | per-test line coverage of function bodies | DS-3 + DS-4 | S2 → P1: `numbits` per (file, context) → per-line bitset → dedup | coverage DB pass 1 (+ pass 2 for flags) | **221,463 B** (E-P8-1, all lines; function-body subset ≤ that) | M4 `tests_for_lines`, `tests_for_span` | "Maps built from the pinned commit (coverage …) are allowed" (S-174) [VF] |
| `maps/spans.json.z` | span tree + function-level bitset id per span + flags | DS-5, DS-11 | S1 `ast` walk; P1 joins with cov | pinned tree + cov | plan ≤ 300 KB (3,386 function spans, 2,414 unique bitsets, E-P8-1) | M3, M4 | code-location keyed |
| `maps/names.json.z` | name → reader spans; hub set | DS-6 | S1 `compile` + `dis` per code object; string-constant `getattr` | pinned tree | plan ≤ 1 MB (P05 name graph 1.87 MB uncompressed) | M5 R1b/R2/R5 | NameRTS idea re-implemented (D-26); code-location keyed |
| `maps/defgraph.json.z` | def-dependency graph + class hierarchy + MRO index + registering metaclasses | DS-7, DS-8 | S1 `ast` of class/module bodies, alias resolution | pinned tree | plan ≤ 500 KB | M5 R2/R5 | code-location keyed |
| `maps/imports.json.z` | static import graph (fwd + rev), eager closure, registry paths | adjacency lists | S1 `ast` imports; eager closure from `import sqlglot` in a clean interpreter (`sys.modules` diff) | pinned tree | plan ≤ 100 KB | M5 R4c/R6 | "imports" maps allowed (S-174) [VF] |
| `maps/fixtures.json.z` | path → tests opened; dir → tests listed; source readers; fs scanners | DS-9 | S3 `sys.addaudithook` (`open`, `os.listdir`, `os.scandir`, S-184) inside each test; loader reads excluded | pinned tree, suite | plan ≤ 300 KB | M5 R3; M3 T1 condition 4 | "fixtures" maps allowed (S-174) [VF] |
| `maps/tests.json.z` | test spans per test file, test class hierarchy, conftest scopes | DS-10 | S1 `ast` of `tests/` | pinned tree | plan ≤ 150 KB | M5 R4 | code-location keyed |
| `maps/flags.json.z` | import-time-only spans, memoized, order-dependent (pass1 ≠ pass2), flaky (S5), blind (X-12) | DS-11 | P1 | S2, S4, S5 | plan ≤ 50 KB | M4/M5 | test **identity** flags only. No per-patch or per-edit-kind outcome. |

**Explicitly not generated:**
- any table from a patch, diff or edit kind to tests;
- any mutation-outcome table;
- any learned model (D-08, D-15, D-46).

The synthetic corpus (K15) and its labels stay in the dev repo under `corpus/` and `eval/`. The export allowlist excludes them (D-59), and X-14 tests it.

## 4. Build-time validation (P3, gate for committing maps)
1. **Reproducibility:** S1 and P2 are byte-identical across two runs. For S2, (line, test) agreement must be ≥ 99.9%, and the disagreeing pairs become `order_dependent` flags (K07 acceptance).
2. **Coverage of the suite:** every collected test id either has a context or is in `blind` with a cause. On the P05 DB, 1,614/1,616 contexts matched `tests.json` ids, and 6 sample tests had no context (all subprocess or `setup.py` runners, 0.494 s total) [VF measured].
3. **Query parity:** M4 queries on the packed artifacts equal the builder's in-memory structures for 1,000 random keys.
4. **Size budget:** total `product/maps` ≤ 5 MB. The whole submission repo is checked against 20 MB in CI.
5. **Compliance audit (A2):** a schema check that no artifact key is derived from a patch file or an edit kind. Artifact keys are only paths, qualnames, names, line numbers and test ids.
6. **Permissions:** every file is `0644` and every directory `0755` in git, and the Dockerfile sets `a+rX`.

## 5. Reproducible packaging
The submission commit = `export_submission.py` applied to a tagged main commit. The allowlist is `Dockerfile`, `selector/`, `maps/`, `README.md`, `LICENSE` and `COMPLIANCE.md`. The script writes `EXPORT.json` with the dev commit sha and the file hashes. "Only the final counts", and the final rebuilds every image (S-186) [VF]. Committed maps and a pinned digest make that rebuild deterministic, except for the sqlglot clone, which is checked by hash.
