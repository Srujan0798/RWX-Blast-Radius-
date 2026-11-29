# P08 — Phase 2 Implementation Task DAG

```mermaid
flowchart TD
  T00[Inspect official starter/scorer] --> T01[Reproduce baseline]
  T00 --> T02[Freeze contracts + inventory]
  T02 --> T03[Build allowed import/fixture maps]
  T02 --> T04[Build coverage map]
  T03 --> T05[Map manifest/provenance validator]
  T04 --> T05
  T02 --> T06[Patch parser + contract tests]
  T05 --> T07[Runtime environment loader]
  T06 --> T08[Change facts + path normalization]
  T07 --> T08
  T05 --> T09[Baseline evidence lookup]
  T08 --> T09
  T09 --> T10[Risk/fallback controller]
  T10 --> T11[Selector A+E]
  T02 --> T12[Scheduler LPT sweep]
  T11 --> T13[Output validation/serializer]
  T12 --> T13
  T01 --> T14[Local scorer + metrics harness]
  T13 --> T14
  T14 --> T15[Held-out ablation and miss analysis]
  T15 --> T16[Optional AST/name gate, if approved]
  T16 --> T17[Compare primary vs backup]
  T15 --> T17
  T17 --> T18[Performance and amd64 profiling]
  T18 --> T19[Compliance clean-room build]
  T19 --> T20[Final commit lock]
```

## Task contracts

| ID | Task | Owner | Dependencies | Model tier | Deliverable / acceptance |
|---|---|---|---|---|---|
| T00 | Inspect official starter, README, scorer and Dockerfile | A1+A2+A7 | none | High + specialist | Exact commands/files verified; bundled scorer compared with public SCORING.md |
| T01 | Reproduce starter baseline | A6; A7 witnesses | T00 | Specialist | Valid local sample run; simulated score, CPU, wall/RSS captured |
| T02 | Freeze contracts and inventory | A1+A2 | T00 | High | Typed tests.json, patch, output contracts and test fixtures approved |
| T03 | Generate import/fixture maps | A3 | T02 | Specialist | Provenance-tagged maps, tests and size checks |
| T04 | Generate coverage map | A3 | T02 | Specialist | Complete baseline coverage map and generation logs within build limit |
| T05 | Metadata manifest/validator | A3+A2 | T03,T04 | Medium/specialist | Hash/schema/source mismatches detected; fallback tested |
| T06 | Patch parser | A2 | T02 | Specialist | Unified-diff edge fixtures; malformed/rename/add/delete handling |
| T07 | Runtime environment loader | A2 | T02,T05 | Medium | All commits/tests loaded; test-number/duration invariants verified |
| T08 | Change facts/risk flags | A2+A5 | T06,T07 | Specialist | Normalized paths/hunks and flags with unit tests |
| T09 | Baseline evidence lookup | A3+A5 | T05,T08 | Specialist | Coverage/import/fixture union candidates; deterministic |
| T10 | Risk/fallback controller | A5 | T08,T09 | High/specialist | Monotone widening; each flag has tests |
| T11 | Selector A+E | A5 | T10,T07 | High/specialist | Valid unique IDs; all-tests fallback verified |
| T12 | Scheduler LPT sweep | A6 | T02 | Specialist | For fixed test set, objective minimized among tested k=1..8; deterministic |
| T13 | Serializer/output validator | A2+A7 | T11,T12 | Specialist | Exact fields, every commit, no duplicates, ≤8 workers, clean stdout |
| T14 | Local scorer/metrics harness | A6+A7 | T01,T13 | Specialist | Reproducible score decomposition and CPU record |
| T15 | Held-out ablation and miss analysis | A5+A7 | T14 | High | Holdout by commit/change kind; labels never in runtime |
| T16 | Optional AST/name analysis | A4 | permission + T15 | High specialist | Only if permitted; index with size/cost/safety metrics |
| T17 | Candidate comparison | A1+A5+A6+A7 | T15,T16 | High | G-Lite vs A+E+F vs optional variant with official score |
| T18 | Performance and amd64 profile | A6 | T17 | Specialist | Build/runtime caps, RSS, CPU, wall, repo/image size pass |
| T19 | Compliance clean-room build | A7 | T18 | High reviewer | No answer lookup; no runtime network; license/provenance audit |
| T20 | Final commit lock | A1 | T19 | High | Exact public commit chosen, rebuildable and retained |

## Parallel work

After T02, T03/T04/T06/T12 can progress in parallel with isolated ownership. T08 onward follows dependency gates. A4's optional static-analysis task must not block A+E+F baseline.

## Critical path

T00 → T01/T02 → T03+T04+T05 and T06+T07 → T08 → T09 → T10 → T11 → T13 → T14 → T15 → T17 → T18 → T19 → T20.

## Retry policy

One implementer retry after the reviewer provides the exact failing acceptance case. If still failing, escalate to senior specialist. No retry bypasses tests, compliance approval or integration lock.
