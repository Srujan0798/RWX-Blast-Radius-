# RWX Blast Radius — CLOSEOUT HANDOFF

**Project closed 29 Nov 2026.** The engine is finished, verified, published and archived.
This file is the final state record. The human-facing document is [`README.md`](README.md);
this one is the operator's view (what is where, how to re-verify, what was rejected).

Repo: https://github.com/Srujan0798/RWX-Blast-Radius- (public, archived, all history intact)
Official brief: `docs/OFFICIAL_CHALLENGE_BRIEF.md` · Scoring: `SCORING.md`, `score.py`

## 1. FINAL STATE

- Root `src/` is the **v25 selector**: pinned-source coverage, AST spans, import and fixture
  dependencies, call-graph reachability, statement-scope narrowing, dialect-only expansion,
  six proof rules (Z1–Z6) in `src/special_rules.py`, conservative full-suite fallback.
- **99.094 s simulated, 0 missed commits** on the official 30-commit sample.
  Oracle floor on the same sample: **94.351 s**.
- 95/95 unit tests pass. Output is byte-identical across seeds 1 / 31337 / 90210,
  sha256 `054a8edd58d7c3915187778c9db2d55d48f9446c42a1d7dd0d5bbf2d319ed422`.
- Re-verified on 29 Nov 2026 from this repository: `make sample` → `Simulated: 99.094 s`,
  `Misses: 0`, same output hash. The number in this document is a measurement, not a claim.
- Submission artifact: `release/RWX_BLAST_RADIUS_FINAL.zip` (1.5 MB),
  sha256 `28165a840163d263505f8e00c7927eccccd4fead262930c33a4e12ded3dac3dc`.
- Published: `main` = `cc01a02` (see `git log`), tag `backup-full-2026-11-29`,
  release `backup-full-2026-11-29` with the full 12.4 GB tree.
- Preserved variant: branch `archive/conservative-277516d` (commit `277516d`).

## 2. SCORING FACTS (verified)

- Official score = Σ over commits (max worker load from `tests.json` recorded durations +
  2000 ms per occupied worker) + 300,000 ms per commit with ≥1 missed failing test + container
  CPU seconds; middle of 3 runs.
- Oracle optimum on the local 30-commit sample = **94.351 s** (evaluator-only oracle output).
  An earlier 118.351 s claim was an empty-worker mispricing bug and was retracted.
- Published board (442 teams, final published 22 Nov 2026): winner `Aqua` 298.3 s, baseline to
  beat 1614.1 s, median 788.8 s, 316 teams beat the baseline. This team's entry
  (`Sussy's Team`) finished **409/442 at 2657.7 s**; see `docs/BOARD_RESULTS.md`.
- The submitted entry predates the final engine (submitted 15:23 UTC, engine finished 15:51 UTC
  on 22 Nov 2026, cutoff 16:00 UTC). No official rank exists for the archived commit.
- Independent score checker: `experiments/agents/agent1/verify_score.py` (matches `score.py` on
  24 fixtures).
- Baseline lineage: conservative 763.670 s → v19 151.953 → v21c 141.051 → v22 132.377 →
  v24 124.459 → **v25 99.094**.

## 3. ARTIFACT / CANDIDATE REGISTER

| ID | Location | Score | Misses | Status |
|---|---|---:|---:|---|
| v25 (FINAL) | root `src/`, `maps/`, `release/RWX_BLAST_RADIUS_FINAL.zip` | **99.094** | 0 | **SHIPPED** |
| v24 hybrid | `experiments/candidates/p12-v24-hybrid/` | 124.459 | 0 | superseded |
| v22 | `experiments/candidates/p12-v22/` | 132.377 | 0 | superseded |
| v21c | `experiments/candidates/p12-v21c/` | 141.051 | 0 | superseded |
| v19 | `experiments/candidates/v19_exact/` | 151.953 | 0 | superseded |
| agent2-scheduler | `experiments/candidates/agent2-scheduler/` | 148.440 | 0 | REJECTED: no gain, +CPU |
| v20_inert | `experiments/candidates/v20_inert/` | 653.099 | 0 | REJECTED: early return drops dependency expansion |
| v21_zerocov | `experiments/candidates/v21_zerocov/` | 170.699 | 0 | REJECTED |
| final_restore | `experiments/candidates/final_restore/` | 188.444 | 3 | REJECTED: stale src/map pairing |
| runtime-test spike | `experiments/runtime/mutation-validation/spike_runtime_tests.py` | n/a | n/a | REJECTED: 51–250 s CPU per commit |
| v23b dialect-map | `experiments/candidates/v23_dialect_map/` | 160.159 | 0 | REJECTED: +11.9 s, fixes M01 mutation |
| symbol/name-aware edges | — | 254.865 | — | REJECTED: broader than coverage edges |

Later exploratory candidates (`v26`…`v31`) live under `experiments/candidates/` with their own
evidence. None beat v25 on the official sample; v25 remains the shipped product.

## 4. REPRODUCE

```sh
git clone https://github.com/Srujan0798/RWX-Blast-Radius-.git
cd RWX-Blast-Radius-
python3 -m unittest discover -s tests -v
make sample                                    # 99.094 s / 0 misses
shasum -a 256 -c release/RWX_BLAST_RADIUS_FINAL.SHA256.txt
```

Full-tree restore (12.4 GB, incl. the two 5 GB evidence files):
`gh release download backup-full-2026-11-29` → `BACKUP/RESTORE.md`.

## 5. KNOWN LIMITS (kept, not hidden)

1. **M01 generalization gap — RESOLVED.** v25's class-literal rule selects both previously
   missed tests (#563, #617); A7 red-team confirms 0 misses on M01/M03/M04/M05/M11/M13/M14
   and 3 new class-constant probes. Evidence: `experiments/agents/a7-h4/REDTEAM_H4.md`.
2. **Concurrent-writer hazard — historical, no longer live.** During the build, another agent
   repeatedly rewrote root `src/coverage_selector.py`, `maps/maps.json.z` and the Dockerfile
   mid-build, which caused transient regressions and a mis-scored image. Rule adopted and kept
   in the ledgers: build the entry image only from a frozen, sha-recorded candidate directory
   and verify hashes before and after each benchmark.
3. **Residual gap.** 99.094 s vs the 94.351 s oracle floor: the remaining 4.743 s sits in
   commits whose behaviour has no permitted baseline-derived signal. Naive narrowing repeatedly
   caused misses (ary6, bj7g, 535z, rszg); the shipped engine only narrows where it can
   discharge a proof.
4. **Generalisation is bounded by the sample.** No claim about hidden or final commit sets is
   supported by this repository.

## 6. LEDGERS / REPORTS

- `experiments/BENCHMARK_LEDGER.csv`, `experiments/EXPERIMENT_LEDGER.csv`, `experiments/HARNESS_LEDGER.csv`
- `experiments/FINAL_DELIVERY.md`, `experiments/FINAL_ENGINEERING_REPORT.md`, `experiments/ORACLE_FLOOR.md`,
  `experiments/MUTATION_VALIDATION_REPORT.md`
- `experiments/agents/agent1/REPORT.md`, `experiments/agents/agent7/REDTEAM.md`
- `experiments/release-v25/RELEASE_REPORT.md` (the shipped rules, guard by guard)
- `docs/RE0_EXECUTION_MEMO.md`, `docs/BOARD_RESULTS.md`
- `BACKUP/SHA256SUMS.txt`, `BACKUP/FILE-INVENTORY.txt`, `BACKUP/RESTORE.md`

## 7. REMINDERS

- Never use `evaluation/sample/answers.json` in product code; it was used only by the
  evaluator, the harness and the oracle analysis.
- Every promoted candidate must have zero sample misses, byte-identical 3-seed output, a clean
  amd64 build and the full unit suite.
- No claim of first place, prize or hidden-set performance is supported.
- The repository is archived (read-only). Un-archive from Settings → General → Danger Zone if
  you ever need to push again; nothing else changes.
