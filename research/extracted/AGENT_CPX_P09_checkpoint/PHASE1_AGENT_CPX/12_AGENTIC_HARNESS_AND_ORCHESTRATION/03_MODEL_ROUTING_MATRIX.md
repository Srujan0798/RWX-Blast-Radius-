# 03 — Model routing matrix
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

This file extends P04 file 03, which is preserved. The tier→model mapping is still a **HYPOTHESIS**, to be calibrated by E-P4-3 at T0. Model access on the team Mac is **UNTESTED** (R-26). No benchmark numbers are used.

## Classification rule (deterministic, applied by A1 when creating a task card)
1. **Mechanical (M):** the output is fully specified and checkable by a script → **no model; a script does it.**
2. **Medium execution (E):** the change is bounded (files listed in the `outputs` field) and an acceptance test exists before work starts.
3. **Specialist (S):** a domain judgement is needed (Python AST/pytest semantics, scheduling, performance), and the test can be written but not fully in advance.
4. **High (H):** an error costs ≥ 1 expected miss (300 s), or compliance or architecture is at stake, or there is no executable oracle.

Ties go to the **lower** tier with a stricter test. A task that cannot get a test at any tier is H plus council (02).

## Routing table
CC model aliases are documented as `sonnet`/`opus`/`haiku`/`fable`/full ID/`inherit` (S-130, S-142); which ones the team's plan allows is UNTESTED.

| Tier | Task classes (protocol §6) | Default model (CC alias) | Reviewer | Output contract | Context budget (estimates) | Escalation |
| --- | --- | --- | --- | --- | --- | --- |
| H | architecture, research synthesis, hard debugging, algorithm decisions, adversarial analysis, final review | `opus` for A1. Reviewer: GPT-family via Codex (different family, S-162, S-165) | other family + human at G1–G3 | decision record: claim → evidence ID → test/rule → status | full repo map + relevant docs; summaries ≤ 2,000 tokens back to A1 (S-157 reports 1,000–2,000) | unresolved after 1 review round → UNRESOLVED list + human |
| S | Python AST map builders, test-impact analysis, packer design, CPU profiling, security audit | `sonnet` (opus for design reviews, P04) | A2 checklist + deterministic test | diff in own worktree + test file + 5-line summary | task card ≤ 1,500 tokens + only the files in `inputs`; skill bodies < 5,000 tokens (S-136) | 2 failed acceptance runs → move up to H for diagnosis only, then back down |
| E | bounded code edits, test generation, docs, reports, data prep | `sonnet`, or the cheapest model that passes E-P4-3 | acceptance test + A2 spot check | diff + test result line (`N passed`) | card + listed files | 3 failures (retry budget) → `escalated` → S owner |
| M | formatting, file/schema validation, transforms, repetitive runs | **script** (`taskgraph.py`, `eval/run.py`, `ruff`/`python -m json.tool`) | exit code | exit code + JSON | 0 tokens | script error → E task to fix the script |

## Reassignment policy
- A task moves between agents only through the task graph (status `failed` → `ready` with a new owner, changed by A1). Never by an agent handing off informally.
- A model is demoted for a task class after **2 first-pass acceptance failures out of 3** in the reliability ledger (13). It is promoted only by E-P4-3 evidence.
- "Cheap worker, strong orchestrator" is the documented Hermes Kanban pattern (S-149) and the Anthropic Research pattern (Opus lead + Sonnet subagents beat single Opus by 90.2 % **on their internal research eval**, S-156). This is not RWX evidence; it is used only as a starting hypothesis.

## Concrete RWX routing examples
| RWX task (DAG node) | Tier | Owner → model | Why | Acceptance oracle |
| --- | --- | --- | --- | --- |
| Interpret whether a coverage map keyed to code locations is "patch lookup" (08/06) | H | A1 opus → reviewer Codex (GPT family) | compliance; no executable oracle | written rule citation; human sign-off |
| Choose C3 hybrid fallback thresholds (D-29) | H | A1 + A4 | ≥ 1 miss at stake | held-out corpus, 0 misses (N8/G1) |
| Static import/symbol/fixture map builder (N3) | S | A3 sonnet | AST semantics | byte-identical rebuild, ≤ 2 s CPU (E-P4-1 method) |
| LPT + fill packer (N7) | S→E | A4 sonnet | algorithm is known (D-28); code is bounded | equals brute force for n ≤ 10 |
| Corpus mutant generator (N5) | S (catalogue) / E (generation) | A6 | catalogue needs judgement; generation is mechanical | ≥ 200 mutants, ≥ 12 kinds; double-label agreement |
| I/O parser/validator (N15) | E | A7 sonnet / cheapest passing | spec-following | golden I/O tests |
| README / COMPLIANCE.md | E | A7 | writing | A2 reads COMPLIANCE.md |
| Run scorer, CPU timing (N10) | M | A5 **script** on GH Actions x64 | numbers must come from scripts | median of 5 recorded |
| Validate taskgraph.json, events.jsonl | M | **script** | schema | `taskgraph.py` exit 0 |
| Diagnose a mislabelled mutant (flaky test, R-38) | S→H | A6 → A1 | could poison ground truth | re-label 3×, identical |

## Context-budget rules (from official guidance, applied)
- Keep CLAUDE.md < 200 lines (S-133). Keep project skills < 500 lines / < 5,000 tokens (S-136).
- Subagents return condensed summaries, not traces (S-157). Raw logs go to files; agents read them with `head`/`tail`/`rg` (just-in-time retrieval, S-157).
- Use `pytest -q -rf` for test output. A full sqlglot run prints ~1,621 test results (E-P6-4), so never stream verbose output into context.
