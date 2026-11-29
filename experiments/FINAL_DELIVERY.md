# Final delivery — verified hybrid

## Authoritative artifact

`release/RWX_BLAST_RADIUS_FINAL.zip` — SHA-256 `2cb5e35da947bd03d9febaeef91ed66cdc70dea6f74c65441f111a2f69d87467` (sidecar: `release/RWX_BLAST_RADIUS_FINAL.SHA256.txt`).

Exact source snapshot also preserved at `experiments/candidates/v19_exact/` (`src/`, `maps/maps.json.z`).

## Verified result (clean extraction → build → constrained sample)

- 95 unit tests passed from the extracted archive.
- Clean `--no-cache` linux/amd64 build passed.
- 148.440 s simulated, **0 misses**, 6,192 selected tests.
- Three hash seeds (1 / 31337 / 90210) byte-identical; stdout SHA-256 `e26c8ead00de136039d7986e2b3ba4e686d7e3e36b013c33b8b4d56b875faa90` (matches ledger B-024).
- CPU 2.919 s, wall 2.200 s, peak RSS 167.7 MB; stdout 29,098 bytes.
- Archive 946,136 bytes, 36 files, no answers/log/coverage-database/sample data.

Reproduce:

```sh
unzip -q release/RWX_BLAST_RADIUS_FINAL.zip -d /tmp/verify
cd /tmp/verify && python3 -m unittest discover -s tests -v
docker build --no-cache --platform linux/amd64 -t rwx-verify -f Dockerfile .
python3 build/candidate_harness.py --image rwx-verify --skip-build --output-dir /tmp/verify-evidence
```

## Leaderboard check (official track)

Verified at `https://www.joinbuilders.org/buildathon/tracks/blast-radius`: best public practice score 100.9 s (RoboM), with 102.5–103.3 s cluster; scorer `blast-radius-1`; baseline 1614.1 s. The board scores **hidden practice commits**, not the local 30-commit sample, so board scores are not numerically comparable to the local 148.440 s.

## Local hard floor

On the local sample, selecting exactly the failing tests with optimal worker count yields 118.351 s (computed from `evaluation/sample/tests.json` + `answers.json` in the evaluator only). Two commits each require a 21.454 s failing test. Therefore <99.9 s is unreachable on the local sample, regardless of selector quality. No answer data is used by the product.

## Rejected experiment

Runtime test execution is explicitly allowed by the brief ("running sqlglot's tests while you decide is allowed, and you pay for the time"), but measured CPU cost was 51–250 s per commit (e.g. 5y72: 76.8 s CPU to save ~10 s simulated; 2jrq: 250.5 s CPU to save ~8 s). It cannot improve the score and was rejected. Raw data: `experiments/runtime/mutation-validation/spike_results.json`.

## Caveat

The repository root was concurrently rewritten during this work (GraphEngine main path, map rebuilds, transient `NameError` regressions). The verified artifact above is the exact 148.440 s snapshot, not whatever happens to be in root afterwards. External push/submission was not authorized and was not performed.


## P12 multi-agent cycle — final addendum

Seven-agent execution completed with isolated ownership:

- Agent 1 (scoring): independent verifier at `experiments/agents/agent1/verify_score.py`, exact JSON match with `score.py` on 24 fixtures. Confirmed 148.440s baseline, 94.351s oracle, leaderboard 100.9/100.2s on hidden practice commits.
- Agent 2 (scheduling): exact multi-way partition candidate rejected — same 148.440s score, higher CPU (1.294s vs 0.890s). Artifact: `experiments/candidates/agent2-scheduler/`.
- Agent 3 (granularity): conservative line+function union rule ACCEPTED — 148.283s, 0 misses, byte-identical sha `0754d51d…c32`; integrated as v22.
- Agent 7 (red team): CRITICAL CORRECTION — all earlier mutation "0 misses" results were harness artifacts. The driver mutated `/app/sqlglot` in place, forcing FULL fallback (1620 selected). Under scorer-realistic conditions (clean source, patch files only), mutation M01 (postgres `INDEX_OFFSET=1->0`) misses 2 real tests (array_offset #563, presto #617) = 600s penalty. Report: `experiments/agents/agent7/REDTEAM.md`. Earlier mutation claims are retracted.
- Agents 4/5 (graph/research transfer): no new candidate beat the baseline in this cycle; prior graph and research mechanisms are already represented in v19/v22 lineage.

Final verified artifact after v22 integration: `release/RWX_BLAST_RADIUS_FINAL.zip` SHA-256 `6d585c41…368a`, 44 files, 974,101 bytes. Clean extraction: 95 tests pass, clean amd64 build, 148.283s, 0 misses, byte-identical sha `0754d51d…c32` across seeds. The harness's `unit_tests` gate showed false only because another process edited root mid-run; the extracted artifact itself passed all 95 tests.

Open blocker: Agent 7's M01 generalization gap requires a build-time dialect-inheritance/index fix and re-validation before any generalization claim. No push/submission performed.


## P12 v2.0 dialect-map experiment (decision: REJECT)

Agent-7's M01 miss was attacked with a generic build-time fix: augment `dialect_tests` using the existing AST-derived `dialect_usage()` from `build/generate_maps.py` (254 postgres entries vs 8), and remove the `len(dialect_tests[stem]) <= 15` guard that suppressed it. Candidate v23b fixed the gap under scorer-realistic patch-only conditions (M01 selected 350 tests, including both previously missed tests), but regressed the sample to 160.159s (+11.9s), failed 5 current unit tests after integration, and could not be cleanly integrated while another process edits shared files. Decision: REJECT v23b; preserve evidence at `experiments/candidates/v23_dialect_map/`. The M01 generalization gap remains an open correctness risk; do not claim generalization.
