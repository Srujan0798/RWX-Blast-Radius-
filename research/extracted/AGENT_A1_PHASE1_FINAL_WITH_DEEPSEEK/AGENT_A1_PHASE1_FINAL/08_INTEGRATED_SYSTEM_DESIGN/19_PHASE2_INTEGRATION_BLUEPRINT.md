# P08 — Phase 2 Integration Blueprint

## Gate 0 — Workspace and source of truth
- Extract official starter in a clean directory.
- Inspect README, Dockerfile, `make sample`, scorer, sample patches and answers file.
- Compare bundled scorer with public SCORING.md; log discrepancies.
- Freeze pinned repo commit and versions.
- Create Git repo, main integration branch and isolated worktrees.

**Pass:** reproducible local starter environment; all required assets inspected; no assumed command.

## Gate 1 — Baseline and contract tests
- Run official `make sample` before changing selector.
- Capture score, misses, CPU, wall time, RSS and stdout bytes.
- Build independent output validator.
- Add parser, test inventory, worker array and malformed-input fixtures.

**Pass:** starter score reproduced; validator catches deliberately malformed output.

## Gate 2 — A+E+F baseline candidate
- Generate only coverage/import/fixture maps with provenance.
- Implement path normalization, parser, map lookups, union, fallback, LPT and serializer.
- Do not add AST/name graph yet.

**Pass:** all 30 local commits produce valid output; score and misses recorded; no answer files in product artifacts.

## Gate 3 — Error and safety testing
- Add synthetic malformed diff, path traversal, rename, add/delete, fixture/config, `__init__.py`, dynamic-import marker, comment-only, empty-candidate and stale-metadata cases.
- Validate fallback monotonicity.
- Hold out commits/change kinds during tuning.

**Pass:** unsupported categories follow documented fallback; sample labels never reach runtime.

## Gate 4 — Scheduler and CPU ablation
- Fix selected set and compare k=1..8 LPT, greedy and optional local rebalance.
- Measure actual selector CPU separately from simulated worker objective.
- Confirm no real processes are spawned for virtual workers.

**Pass:** deterministic scheduler returns best tested objective; CPU impact measured.

## Gate 5 — Optional static-analysis permission gate
- Ask organizer about baseline AST/symbol/name maps and per-test dynamic context.
- If unapproved/unresolved, keep feature disabled and omit artifact.
- If approved, implement AST spans first, then name graph; keep pruning disabled.

**Pass:** written permission, artifact provenance audit and independent tests.

## Gate 6 — Architecture ablation
Compare on the same held-out data and official scorer:
- A+E+F
- A+E+F+B (AST gated)
- A+E+F+B+C (name graph gated)
- D2 shadow variant, if considered

Record misses, simulated seconds, CPU seconds, total, wall/RSS and map size. No answer labels enter product.

**Pass:** candidate has no unexplained safety regression and strictly improves total median score, or backup remains.

## Gate 7 — Packaging and clean-room verification
- Linux/amd64 build from clean public repo.
- No runtime network.
- `nobody`, read-only filesystem, 64 MB tmp and process cap.
- Repo ≤20 MB; Docker/image sizes logged.
- Exact JSON stdout and ≤2 MB.
- Three valid executions; median-of-three recorded.
- A7 independent audit; A1 locks commit.

**Pass:** reproducible final commit, clean rebuild, compliance checklist and run manifest.

## Run manifest

Record: commit SHA, image digest, scorer version, metadata manifest hash, test inventory hash, build source versions, simulated seconds, misses, CPU seconds, total, wall, peak RSS, stdout bytes, process count, repo/image bytes and log/checksum paths.
