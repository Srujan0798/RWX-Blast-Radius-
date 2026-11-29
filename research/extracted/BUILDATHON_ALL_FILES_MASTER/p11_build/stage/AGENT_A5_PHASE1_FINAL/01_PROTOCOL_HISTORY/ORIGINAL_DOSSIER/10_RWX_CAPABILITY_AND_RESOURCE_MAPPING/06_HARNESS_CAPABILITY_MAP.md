# 06 — HARNESS CAPABILITY MAP

P04 FILE 06 | AGENT A1 | 2026-11-21 | What to incorporate from current agentic environments, mapped to concrete sprint mechanics. Sources: R4 (official docs fetches) + kit evidence (S009).

## 1. Primary harness: Claude Code (RECOMMENDED - USE DIRECTLY)

| Verified capability | Sprint mechanic |
| --- | --- |
| Hooks (deterministic lifecycle actions, official docs: "certain actions always happen rather than relying on the LLM") | Pre-submission gate: on Submit/Stop, run the local checklist (format rules 1-8 from kit SCORING.md, stdout hygiene, map legality grep, ledger append). A failed hook blocks submission - this is how R-005/R-012 mitigations become machinery, not intentions |
| Skills (SKILL.md, load-on-use) | Sprint playbooks: replay-harness operation, mutant-set authoring, map-regeneration procedure, audit-derivation checklist. One skill per recurring procedure; no giant CLAUDE.md |
| Subagents (isolated context, own permissions) | AG-5/AG-6/AG-7 specialists run as subagents with scoped briefs; council members as independent subagents for Mode 1 |
| Headless `-p --output-format stream-json` (+ Agent SDK) | The eval-loop driver: batch-run selector variants, parse stream, append BENCHMARK_LEDGER rows - fully scriptable |
| Model aliases / routing config | Implements 03_MODEL_ALLOCATION_MATRIX.md routing without code |
| Permissions/settings JSON | Unattended runs with allowlists; no interactive prompts inside the loop |

## 2. Ideas incorporated from other ecosystems (no installation)

- **Aider (design reference):** `--message` one-shot + Python API + automatic git commit
  per edit -> our eval loop is a batch of one-shot invocations with fixed inputs,
  git-tagged configurations, and ledger rows per run (no interactive drift).
- **Hermes Agent (idea):** self-improving skill loop -> after each experiment cycle,
  update the selection-rule playbook skill with what the mutants taught; version it.
- **Codex CLI (idea):** layered config hooks (user/project/session) -> keep our gates in
  the PROJECT layer so every agent/invocation inherits them identically.
- **OpenHands SDK (idea):** event-streamed agent architecture -> our ledger rows are the
  event log; replayable.
- **MCP:** none needed initially; git/filesystem are CLI-covered. Add only if a real
  integration gap appears (e.g., hosted results tracker).

## 3. Outer deterministic loop: `just`/Make taskfile

```
just bootstrap   # T0 env checks: docker amd64 smoke, uv sync, CI green
just maps        # build-time map generation from pinned commit (AG-5)
just replay      # selector image -> RUN_FLAGS run -> kit score.py -> ledger row
just mutants     # replay vs ~50 synthetic patches (>=10 kinds) -> miss count
just gate        # miss==0 AND validity==1 AND cpu<=budget, else block
just package     # freeze Dockerfile (digest-pinned base), strip cache mounts
just submit      # guarded: requires just gate green + AG-4 sign-off recorded
```

## 4. The replay-eval harness (measurement backbone, AG-7)

1. Inputs: pinned sqlglot @ eb11aec, sample tests.json + answers.json (S009), the
   candidate selector image.
2. Run: `docker run` with the scorer's exact RUN_FLAGS (kit Makefile) on 30 commits;
   score with the kit's score.py (verified identical arithmetic to the server,
   SCORING.md header).
3. Extend: same run against ~50 synthetic patches covering >=10 change kinds
   (rename/delete/mode changes, import-only edits, conftest/fixture edits, dialect
   files, comment-only, multi-region...) - the unseen-kind insurance (R-008).
4. Record: BENCHMARK_LEDGER row = config id, git sha, simulated s, CPU s, misses,
   validity, per-kind miss breakdown.
5. Gates: `just gate` requires miss=0 on BOTH sets before a config can be submitted;
   selection among passing configs by worst-case (mutant) robustness, not sample score.

## 5. Determinism, error recovery, tracing, evaluation, refinement

- **Determinism:** fixed seeds/temperature-free mechanics; identical input -> identical
  output (validated by running the replay twice and diffing).
- **Error recovery:** every failed gate appends a ledger row with cause; no silent
  retries; submission slots never used for debugging (R-005).
- **Tracing:** stdout/stderr captured per replay; py-spy/cProfile profiles archived for
  CPU-thrift work (the decision CPU is score).
- **Evaluation:** the ledger IS the evaluation history; comparisons only between
  ledger rows (no memory-based claims).
- **Continuous refinement:** the Hermes-style loop in 2) above; playbook version bumps
  recorded in DECISIONS.

## 6. Harness verdicts on remaining ecosystems

USE DIRECTLY: Claude Code, just/Make, GitHub Actions, uv, Docker Desktop+Rosetta,
kit score.py. INCORPORATE IDEAS: Aider, Hermes, Codex, OpenHands, MCP (selective).
SKIP: Gemini CLI (mid-migration), Grok community CLI, Prefect/Dagster, OpenHands as
infrastructure, DeepSeek as harness (it has none; endpoint = cheap model backend only).

## 7. Local trust policy (from R7)

All scorer flags are standard Engine features (doc-verified, including --tmpfs counting
against --memory), so the full loop is expected to work on the Mac - after a 30-minute
smoke checklist (file 09). Local numbers RANK candidate optimizations; only the official
scorer / practice feedback sets absolute expectations (R-004).
