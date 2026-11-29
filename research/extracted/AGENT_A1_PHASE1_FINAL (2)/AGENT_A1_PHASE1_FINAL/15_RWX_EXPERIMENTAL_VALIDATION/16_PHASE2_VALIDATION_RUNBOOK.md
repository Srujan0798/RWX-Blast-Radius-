# Phase 2 Validation Runbook

This is the execution order after the central team supplies the official starter kit. All commands below are templates; inspect the actual README/Makefile before using them and substitute only commands confirmed by the starter.

## Preparation

1. Extract official P08/P09 cumulative archive and official starter into separate workspaces.
2. Hash starter archive and all inputs.
3. Read starter docs, `Makefile`, Dockerfile, scorer and answer file.
4. Freeze versions and source commits.
5. Create main integration branch and isolated worktrees for implementation agents.
6. Create `experiments/` outside the submission build context for answer labels, raw logs and analysis.

## Run 1 — Untouched baseline

- Build and execute official starter sample command.
- Repeat three times.
- Capture stdout, stderr, exit status, simulated cost, misses from official sample answers, CPU, wall, RSS, pids, repository/image/stdout bytes.
- Verify official score arithmetic independently.
- Save baseline run manifest.

**Gate:** do not change selector until baseline is trusted.

## Run 2 — Contract harness

- Run official sample.
- Validate every output line with an independent contract validator.
- Run synthetic output edge cases from `02_INPUT_OUTPUT_TEST_PLAN.md`.
- Verify strict stdout separation and 2 MB bound.

**Gate:** zero contract failures.

## Run 3 — A+E+F candidate

- Generate permitted baseline maps only (coverage, imports, fixtures) with documented provenance.
- Keep sample answer file outside product build context.
- Implement simplest conservative selector and risk fallback in a separate branch.
- Use LPT and sweep k=1..8; no real test-worker subprocesses.
- Run three repeats and official sample evaluation.

**Gate:** zero sample misses, valid outputs, lower total than starter baseline, resource compliance. If fails, debug or retain starter.

## Run 4 — Safety and holdout

- Freeze tuning split before evaluation.
- Execute labeled holdout commits.
- Execute synthetic structural catalogue.
- Verify fallback monotonicity.
- Record exact misses and failure paths.

**Gate:** zero unexplained held-out misses and no policy violations.

## Run 5 — Scheduler and profiling

- Freeze selection output.
- Compare k=1..8 and deterministic LPT variants.
- Profile CPU, memory, wall and stage time in linux/amd64 constrained runtime.
- Compare total score after CPU charge.

**Gate:** retain only measured scheduler wins.

## Run 6 — Optional AST/name graph

- Resolve compliance question before generating richer baseline metadata.
- Add AST and name graph in isolated feature branches.
- Use exact same inputs and evaluator.
- Run feature ablations.

**Gate:** written permission or clear official permission, no new misses, measurable total-score gain, size/runtime compliance. Otherwise disable.

## Run 7 — Clean-room candidate selection

- Compare baseline, A+E+F, and gated extensions on identical data and environment.
- Freeze final configuration.
- Rebuild from clean public repo using only allowed source locations.
- Verify public repository contains every submitted commit.
- Perform independent code, compliance and packaging review.
- Run three valid executions and archive all logs/manifests.

## Run manifest

For every run store: experiment ID, commit SHA, image digest, scorer version, metadata manifest hash, test inventory hash, input hashes, build source versions, simulated seconds, worker surcharge, missed IDs/commits, CPU seconds, total, wall, peak memory, stdout bytes, process peak, repo/image sizes, validation gate results, timestamp, reproduction command, log paths and checksums.

## Stop conditions

Stop and revert to last known-good candidate on: any unexplained miss, scorer mismatch, non-compliant metadata, invalid output, nondeterministic selection, build failure, runtime timeout, memory/process overrun, network dependency, repository >20 MB or output >2 MB.
