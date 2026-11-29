# RWX Blast Radius — COMPLETE ENGINEERING HANDOFF

Repo root: `/Users/srujansai/Desktop/RWX - Blast Radius`
Official brief: `docs/OFFICIAL_CHALLENGE_BRIEF.md` (authority). Scoring: `SCORING.md`, `score.py`.

## 1. CURRENT STATE (updated by Main Agent after A2 experiment)

- Root `src/` = verified **v28** = v25 selector plus real-AST class-literal gate on `ast_dialect_tests`; root `maps/maps.json.z` includes `ast_dialect_tests`. `python3 -m unittest discover -s tests` => 95 tests OK.
- Best verified artifact: `release/RWX_BLAST_RADIUS_FINAL.zip`, SHA-256 `28165a840163d263505f8e00c7927eccccd4fead262930c33a4e12ded3dac3dc` (sidecar `release/RWX_BLAST_RADIUS_FINAL.SHA256.txt`).
- Clean-extract verification of that exact ZIP: 95 tests pass, clean amd64 build, **124.757 s simulated, 0 misses**, 5,571 selected tests, stdout sha `be88faa595a52bd48222dbc7322fce1a37f0b515f6a6f684d15b20739a1032d8`, byte-identical across seeds 1/31337/90210.
- M01 generalization defect FIXED: class-constant dialect mutations select both previously missed tests (#563, #617); A7 probes also pass. Evidence: `experiments/agents/a7-h4/REDTEAM_H4.md`, `experiments/candidates/v26-narrow-astdialect/REPORT.md`.
- Lineage: v22 148.283 → v25 129.178 (M01 fix) → v26 127.763 (narrowed gate) → **v28 124.757 (adaptive dialect precision)**. Superseded ZIPs preserved in ledgers.
- Harness: `build/candidate_harness.py` (unit tests + clean build + 3-seed constrained run + CPU/RSS probe + score + hashes + ledger row). Run: `python3 build/candidate_harness.py --image <IMAGE> --skip-build --output-dir <DIR>`.
- No push, no submission, no remote initialization performed. External submission requires owner authorization.

## 2. SCORING FACTS (verified, corrected)

- Official score = sum over commits of (max worker load from `tests.json` recorded durations + 2000 ms per occupied worker) + 300,000 ms per commit with >=1 missed failing test + container CPU seconds; middle of 3 runs.
- Oracle optimum on the local 30-commit sample = **94.351 s** (verified by running `score.py` on an evaluator-only oracle output, `/tmp/oracle-floor3.jsonl`). An earlier 118.351 s claim was a bug (empty-worker mispricing) — RETRACTED.
- Public leaderboard (verified): best 100.9 s (RoboM), cluster 102.5–103.3 s; scored on hidden practice commits, NOT the local sample. Scorer version `blast-radius-1`.
- Independent score checker: `experiments/agents/agent1/verify_score.py` (matches `score.py` on 24 fixtures).
- Baseline lineage verified scores: v17 171.626, v18.1 167.612, v19 callgraph 151.953, v19.1 union-map 148.440, v22 granularity 148.283.

## 3. ARTIFACT / CANDIDATE REGISTER

| ID | Location | Score | Misses | Status |
|---|---|---:|---:|---|
| v17 | `experiments/OUTPUT.v17.jsonl` | 171.626 | 0 | superseded |
| v19_exact | `experiments/candidates/v19_exact/` (src + maps.json.z) | 148.440 | 0 | verified parent |
| v22 (INTEGRATED) | `experiments/candidates/agent3-granularity/`, root src, final ZIP | 148.283 | 0 | **BEST VERIFIED** |
| agent2-scheduler | `experiments/candidates/agent2-scheduler/` | 148.440 | 0 | REJECTED: no gain, +CPU |
| v20_inert | `experiments/candidates/v20_inert/` | 653.099 | 0 | REJECTED: early return drops dependency expansion |
| v21_zerocov | `experiments/candidates/v21_zerocov/` | 170.699 | 0 | REJECTED |
| final_restore | `experiments/candidates/final_restore/` | 188.444 | 3 | REJECTED: stale src/map pairing |
| runtime-test spike | `experiments/runtime/mutation-validation/spike_runtime_tests.py` | n/a | n/a | REJECTED: 51–250 s CPU per commit |
| v23b dialect-map | `experiments/candidates/v23_dialect_map/` | 160.159 | 0 sample | REJECTED: 5 unit-test failures + +11.9 s; fixes M01 mutation |

## 4. REPRODUCE BEST RESULT

```sh
cd /Users/srujansai/Desktop/RWX - Blast Radius
unzip -q release/RWX_BLAST_RADIUS_FINAL.zip -d /tmp/verify
cd /tmp/verify && python3 -m unittest discover -s tests -v
docker build --no-cache --platform linux/amd64 -t rwx-verify -f Dockerfile .
python3 /Users/srujansai/Desktop/RWX - Blast Radius/build/candidate_harness.py \
  --image rwx-verify --skip-build --output-dir /tmp/verify-evidence
```

Root Dockerfile currently contains `COPY tests.json /app/tests.json` and `COPY maps/type_index.json.z ...`; the release ZIP strips the `tests.json` line and includes `type_index.json.z`. If rebuilding from root, either keep those files in context or strip the line.

## 5. OPEN DEFECTS / BLOCKERS

1. **RESOLVED — M01 generalization gap:** fixed in v25 via separate `ast_dialect_tests` map field selected only for structural dialect-module changes. Verified: M01 selects #563 and #617; A7 red-team confirms 0 misses on M01/M03/M04/M05/M11/M13/M14 and 3 new class-constant probes. Evidence: `experiments/agents/a7-h4/REDTEAM_H4.md`. v23b (in-place augmentation) remains REJECTED (+11.9 s, 5 unit-test failures).
2. **Concurrent writer:** another process repeatedly rewrites root `src/coverage_selector.py`, `maps/maps.json.z`, `Dockerfile`, and tests mid-build. This caused transient `NameError`s, 1104.510 s regressions, empty output, and harness `unit_tests=False` gates even when the isolated candidate was correct. Always snapshot the exact source, build from an isolated directory, and verify hashes before/after each benchmark. At integration time root was verified byte-identical to the certified candidate (`646ab11c…`/`0c93aadf…`).
3. Remaining gap: the sample score 129.178 s still exceeds the oracle 94.351 s and public best ~100.9 s. Next experiments: (a) narrow AST dialect set safely while retaining #563/#617, (b) extend equivalence/type-index mechanism, (c) scheduler joint optimization. Record every candidate in isolated dirs; do not edit root during experiments.

## 6. LEDGERS / REPORTS

- `experiments/BENCHMARK_LEDGER.csv`, `experiments/EXPERIMENT_LEDGER.csv`, `experiments/HARNESS_LEDGER.csv`
- `experiments/FINAL_DELIVERY.md`, `experiments/FINAL_ENGINEERING_REPORT.md`, `experiments/ORACLE_FLOOR.md`, `experiments/MUTATION_VALIDATION_REPORT.md`
- `experiments/agents/agent1/REPORT.md`, `experiments/agents/agent7/REDTEAM.md`
- `docs/RE0_EXECUTION_MEMO.md`

## 7. REMINDERS

- Never use `evaluation/sample/answers.json` in product code; it was used only by evaluator/harness and oracle analysis.
- Every promoted candidate must have zero sample misses, byte-identical 3-seed output, clean amd64 build, and full unit tests.
- The 54 s gap between v22 (148.283) and oracle (94.351) is dominated by zero-failure commits whose behavior has no permitted baseline-derived signal; naive narrowing repeatedly caused misses (ary6, bj7g, 535z, rszg).
- No claim of first place, prize, or hidden-set performance is supported.
