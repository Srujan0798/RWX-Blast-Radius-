# Agent 3 — Conservative Granularity Candidate (agent3-granularity)

## Decision

**ACCEPT** — all harness gates pass, zero misses, byte-identical seeds, and the score improves slightly (148.283 s vs 148.440 s baseline). The improvement is marginal (0.157 s, ~0.11%) so this should be treated as a small, safe tightening rather than a performance breakthrough.

## Snapshot and scope

- Source of truth copied into this candidate: `experiments/candidates/v19_exact/src/` and `experiments/candidates/v19_exact/maps/` (verified 148.440 s, 0 misses). Copied `tests.json` was NOT copied into the image (Dockerfile `COPY tests.json` line removed).
- Only files created/modified by this agent live under `experiments/candidates/agent3-granularity/`. No root `src/`, `maps/`, `Dockerfile`, `Makefile`, `tests/`, or `release/` file was modified.
- Root `Dockerfile` was concurrently changed by another worker during this experiment to add `COPY maps/type_index.json.z ...`; that line is not in this candidate because the v19_exact snapshot has no `type_index.json.z` and the task specified only removing the `COPY tests.json` line from the baseline-era Dockerfile.

## Exact change to `src/coverage_selector.py`

In `CoverageSelector._select_source`, for **non-structural** source edits only:

1. Compute `function_coverage` = tests covering the enclosing function span(s) of every changed line (whole-function coverage).
2. **Carve-out (unchanged behavior, conservative):** if the changed path is `sqlglot/serde.py`, or is under `sqlglot/parsers/`, `sqlglot/generators/`, or `sqlglot/optimizer/`, keep whole-function coverage (falling back to whole-file if function coverage is empty). This protects the dynamic fixture subtests needed by `ary6` (parsers/bigquery.py) and `bj7g` (generators/clickhouse.py).
3. **Narrowing rule (eligible files only):** for non-structural edits outside the carve-out, select the **union** of (a) line coverage at the changed lines and (b) `function_coverage`. If (a) is empty, fall back to whole-file coverage (`item["file"]`).
4. Structural edits and serde still select whole-file coverage. Importers (`_importer_coverage`), optimizer fixture rules, dialect tests, source readers, and fixture rules are untouched.

Unified diff against `v19_exact`:

```diff
@@ -131,19 +131,36 @@
-        if structural or path == "sqlglot/serde.py":
-            selected.update(item["file"])
-        else:
-            local: set[int] = set()
-            for line in sorted(line_numbers):
-                local.update(self.line_maps[path].get(line, []))
-                for span in item["spans"]:
-                    if span[4] == "function" and span[1] <= line <= span[3]:
-                        local.update(item["functions"].get(span[0], []))
-                        break
-            selected.update(local or item["file"])
-
-        parts = Path(path).parts
+        parts = Path(path).parts
+        narrowing_excluded = (
+            path == "sqlglot/serde.py"
+            or (
+                len(parts) >= 2
+                and parts[0] == "sqlglot"
+                and parts[1] in {"parsers", "generators", "optimizer"}
+            )
+        )
+        if structural or path == "sqlglot/serde.py":
+            selected.update(item["file"])
+        else:
+            function_coverage: set[int] = set()
+            for line in sorted(line_numbers):
+                for span in item["spans"]:
+                    if span[4] == "function" and span[1] <= line <= span[3]:
+                        function_coverage.update(item["functions"].get(span[0], []))
+                        break
+            if narrowing_excluded:
+                selected.update(function_coverage or item["file"])
+            else:
+                line_coverage: set[int] = set()
+                for line in sorted(line_numbers):
+                    line_coverage.update(self.line_maps[path].get(line, []))
+                if not line_coverage:
+                    selected.update(item["file"])
+                else:
+                    selected.update(line_coverage)
+                    selected.update(function_coverage)
+
         is_optimizer = len(parts) > 1 and parts[0] == "sqlglot" and parts[1] == "optimizer"
```

Effect: only `fryt` (non-structural edit in `sqlglot/parsers/dremio.py`) changes selection: 4 → 1 tests, 2.173 s → 2.016 s. `ary6`, `bj7g`, and all other commits are byte-for-byte unchanged.

## Dockerfile

Created `experiments/candidates/agent3-granularity/Dockerfile` from the v19-era root Dockerfile with `COPY tests.json /app/tests.json` removed. Contains `COPY src/ /app/src/` and `COPY maps/maps.json.z /app/maps/maps.json.z`, the pinned `python:3.13-slim@sha256:e48f59...` base, pinned sqlglot clone at `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`, AST graph generation, and the original `CMD`.

## Commands executed

```bash
cd "/Users/srujansai/Desktop/RWX - Blast Radius/experiments/candidates"
mkdir -p agent3-granularity
cp -R v19_exact/src agent3-granularity/src
cp -R v19_exact/maps agent3-granularity/maps
rm -rf agent3-granularity/src/__pycache__

cd agent3-granularity
docker build --platform linux/amd64 --no-cache -t rwx-agent3-granularity .

cd "/Users/srujansai/Desktop/RWX - Blast Radius"
python3 build/candidate_harness.py \
  --image rwx-agent3-granularity \
  --output-dir experiments/candidates/agent3-granularity/harness \
  --skip-build \
  --benchmark-id A3-CONSERVATIVE-GRANULARITY \
  --source-revision v19_exact \
  --architecture-version v19.1 \
  --hash-seeds 1 31337 90210

python3 experiments/candidates/agent3-granularity/local_analysis.py \
  --src experiments/candidates/agent3-granularity/src
```

`--skip-build` is required because `build/candidate_harness.py` builds with `docker build .` at the repo root; using it would build the root (concurrently modified) source instead of this isolated candidate. The image was built externally with identical `--platform linux/amd64 --no-cache` flags from the candidate directory. The local analysis script mirrors the harness's selector/scheduler/scoring and reproduced both baseline (148.440 s) and candidate (148.283 s) exactly.

## Measured result (Docker, constrained amd64)

| Metric | Candidate | Baseline v19_exact | Delta |
|---|---|---|---|
| Simulated score | **148.283 s** | 148.440 s | **-0.157 s** |
| Misses | **0** | 0 | 0 |
| Selected tests (harness) | 6189 | 6192 | -3 |
| stdout sha256 | `0754d51de1df29552ca437fbb8f84421816bc0006c8e996cc312859d62e6fc32` | `e26c8ead00de136039d7986e2b3ba4e686d7e3e36b013c33b8b4d56b875faa90` | differs (expected) |
| Byte-identical across seeds 1 / 31337 / 90210 | yes (all three `0754d51d…`) | yes | yes |
| Unit tests | 95 passed | 95 passed | 0 |
| CPU (rusage probe) | 1.739 s | 0.890 s | +0.849 s |
| Peak RSS | 168.3 MB | 166.3 MB | +2.0 MB |
| Status | `VERIFIED_ZERO_MISS` | `VERIFIED_ZERO_MISS` | — |

All harness gates passed: `build`, `byte_identical`, `probe_ok`, `stdout_under_2mb`, `unit_tests`, `valid_output`, `zero_misses`.

## Artifact hashes

- `Dockerfile`: `000126d21efda351568580388aced88e47a7a7b1806b63f913a8044f4376d665`
- `src/coverage_selector.py`: `c801cc7478549f0b335e7cfa2abcbce3214318fe8f33072918116df4af0d564f`
- `maps/maps.json.z`: `3f82d3136c913b7e5a560d8af423f1c05e74619ba07dd4feb300ecac5bc01661` (same as baseline)
- Built image ID: `sha256:9f53eb9887bad02ac50be6891d02ecd6a8d5b4593f593d5edf51c0e5a00f010d`
- Full harness evidence: `experiments/candidates/agent3-granularity/harness/harness_result.json`

## Risks and limitations

- No mutation testing was run (`mutation=not_run`); zero misses means against the provided sample answers only. `ary6`/`bj7g` safety follows from retaining whole-function coverage in the carve-out dirs, not from a new real-suite mutation run.
- The 0.157 s gain is below meaningful runtime-noise thresholds; accept only on correctness/safety grounds, not as a proven speedup.
- Runtime probes (`cpu_seconds`, `peak_memory_mb`) are in-container rusage readings, not server-scorer measurements.
