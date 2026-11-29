# 14 — PHASE 2 RESOURCE BLUEPRINT

P04 FILE 14 | AGENT A1 | 2026-11-21 | Actionable allocation of verified resources to Phase 2. Clock: ~29 h to displayed cutoff (16:00 UTC Nov 22; R-019 margin -> aim final submission by ~14:00 UTC). Timeboxes are wall-clock for the MacBook lanes running in parallel.

## T0 — Bootstrap (hours 0-1; blockers first)

- Mac env: Docker Desktop settings (Apple VMM + Rosetta ON, VM 8 GB, disk cap), uv,
  just, Claude Code + 3 skills (Superpowers / Matt Pocock / Ponytail) + anthropics
  skills, permissions allowlist, auto-update pinning. Owner: AG-7.
- Repo scaffold: git repo, MIT license, uv lock, Dockerfile (digest-pinned base),
  GH Actions workflow (amd64 build + RUN_FLAGS smoke + determinism + size gate).
  Owner: AG-7.
- Run the 30-min smoke checklist (09 file section 5). Gate: all five checks green.
- sandbox lane (A1): intelligence refresh + ledger upkeep on demand.

## T1 — Measurement backbone (hours 1-3)

- Port kit score.py + sample set into `just replay`; verify harness reproduces the
  archived starter baseline (~1210.5 s local reproduction; C-01 stays logged, not
  averaged). Owner: AG-7.
- unidiff vs hand-rolled parser A/B on 30 sample patches + exotic shapes; decide
  product parser (default unidiff unless it chokes). Owner: AG-6. Gate: parser table
  recorded in DECISIONS.

## T2 — Maps (hours 2-6, parallel with T1 tail)

- G2 coverage map: coverage.py instrumented suite run (dynamic_context), combine,
  inversion to file->tests. Owner: AG-5.
- G1 import graph + closure (grimp), G5 fixture map. Owner: AG-5.
- RULE_PROVENANCE.md started: every artifact = derivation chain + legality citation.
- Freeze the MAP CONTRACT (formats, keys, fallback semantics) -> unblocks AG-6.
  Gate: map vs full-suite replay miss=0 on sample.

## T3 — Selector v1 + scheduling (hours 4-9)

- Decision program: parse -> changed files -> G3 selection (coverage primary,
  import-closure backstop, fail-safe for blind spots) -> no-op detection -> LPT
  k-sweep -> emit. Owner: AG-6.
- CPU thrift pass: py-spy profile; lazy map load; no subprocesses. Owner: AG-6/AG-7.
- Gate: `just gate` green (validity + miss=0 + CPU budget) on sample.

## T4 — Refinements, evidence-gated (hours 9-15)

- One refinement at a time, each replayed: heavy-test floor handling (14 tests >=1 s =
  76.2% of suite seconds), fixture-rule tightening, import-time attribution (P03
  opportunities #9/#10), operand-narrowing only if G4 proves safe.
- Council session #2/#3: policy thresholds + audit boundary.
- Gate: every change keeps miss=0 on BOTH sample and current mutant set.

## T5 — Adversarial validation + freeze (hours 15-21)

- Mutant harness complete: ~50 synthetic patches, >=10 change kinds (rename, delete,
  mode change, new-file, conftest, import-only, dialect file, comment-only,
  multi-region, whitespace-only). Owner: AG-6/AG-7.
- Selection among passing configs by WORST-CASE mutant robustness (never sample-score
  greed) - final-eval risk discipline (R-008).
- Package freeze: Dockerfile final (no cache mounts), maps byte-identical rebuild in
  CI, 20 MB audit, stdout hygiene check, derivation-chain review (AG-4).

## T6 — Submission ladder (hours 21-29; per D-016)

- Land the defensible submission EARLY once `just gate` + AG-4 sign-off are green
  (target <= hour 23).
- Keep optimizing in a SEPARATE entry; deliberate final-entry choice by robustness;
  reserve the last hours for the final entry only (target final submit ~hours 26-27;
  absolute deadline margin per R-019).
- Record every feedback triplet (simulated s, CPU s, miss count) in the ledger; miss
  count != 0 on any submission -> immediate rollback to last miss-free config for the
  final entry.

## Council session plan (Mode 1; premium tier, adjudicated)

1. T0/T1: parser + packaging decisions. 2. T3: selection-policy thresholds.
3. T4: unseen-kind rule set. 4. T5: final-entry choice + audit-boundary red-team.

## What P04 hands to Phase 2 (ready-to-use)

- 02 CSV: activation shortlist with install paths; 05 file: whitelist/banlist;
- 06 file: harness mechanics + gates; 07 file: graph specs; 08 file: citations for
  RULE_PROVENANCE; 09 file: budgets + smoke checklist; 10 file: compliance controls;
- 11 CSV: requirement-by-requirement assignments with verification methods;
- 12 file: timeboxes; 13 file: risk register; AG-1..AG-7 role definitions.

## Non-goals (unchanged)

No product implementation in P04. No leaderboard claims beyond P03's record. No skill
installed yet - installation happens at T0 with smoke tests and ledger entries.
