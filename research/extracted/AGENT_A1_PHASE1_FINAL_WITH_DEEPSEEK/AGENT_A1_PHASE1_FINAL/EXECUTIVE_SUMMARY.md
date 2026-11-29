# Executive summary — Agent A1 Phase 1 final

## Scope

Exclusive target: **RWX — Blast Radius**. The problem is to choose appropriate regression tests for each patch and schedule them across up to eight workers under a strict output/runtime/scoring contract. No track re-selection is included.

## What is known

The current official scoring specification charges the maximum worker load plus 2 seconds per non-empty worker for each commit, adds 300 seconds if a commit omits even one failing test, and adds selector container user+system CPU to simulated cost. Runtime restrictions include no network, 2 CPU, 4 GB RAM, a read-only filesystem, `nobody`, bounded `/tmp`, and hard time/process/output/repository limits. The public challenge expressly permits baseline coverage, import and fixture maps; other richer metadata forms remain unclear. See the official source recheck and source register.

## Final A1 recommendation

**SIMPLIFY PRIMARY — A+E+F.** Generate explicitly permitted baseline maps; parse patches strictly; select by conservative union of positive evidence; widen on uncertainty and full-fallback when the test inventory is valid; schedule virtual workers deterministically and optimize the complete score. Keep AST, symbols and NameRTS-style data as gated experiments only. Backup: simpler package/path-level conservative selection with broad fallback and a minimal scheduler.

## Why

The 300-second per-commit miss penalty makes unsafe narrowing disproportionately costly. Missing baseline coverage cannot establish irrelevance. Python dynamic features create unresolved dependencies. Merging all graph relations without provenance can expand incorrectly or hide important semantics. Extra analysis is valuable only when it improves measured total score after charged CPU and complies with the rules.

## What was completed

The P01–P09 detailed files have been preserved; P10 adds independent analytical attacks and a qualitative FMEA; P11 provides protocol audit, consolidated architecture, source/evidence/risk registers, 7-role operating plan, Phase 2 inspection/baseline runbooks, initial task DAG and submission checklist.

## What was not completed

No official starter/scorer was executed in Phase 1. No official baseline or candidate benchmark exists. P09 is a completed methodology, not experiment execution. P10 is a partially completed analytical red-team; its scenarios were not run, and A2–A7 peer reports were unavailable. P04's 30 skill repositories are an inventory, not an installed set; exact license and compatibility status for each remains to be verified. Phase 2 implementation and final submission are future work.

## Immediate Phase 2 sequence

Inspect starter → freeze contracts → reproduce unchanged official baseline → implement parser/validator → load allowed maps → build A+E+F conservative selector/fallback → verify zero known failing-test omissions → compare schedulers and measure charged CPU → generalization/compliance gates → optional feature ablation → clean-room submission.
