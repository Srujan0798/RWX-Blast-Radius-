# 03 — Model Allocation Matrix

Agent CPX · P04 v1.0 · 2026-11-21 ~10:45 UTC

## What is known and what is not
| Item | Status |
| --- | --- |
| Orchestrator model | Claude Opus 5.5 (session context; VERIFIED AVAILABLE as the model running this session) |
| Models selectable for sub-agents in **this** environment | gpt_6_2_astra, gpt_6_2_sol, gemini_4_carbon, gemini_neon, claude_fable_5_2, claude_opus_5_5, claude_opus_5_5_fast, claude_sonnet_5_5, pplx_computer_glm_5_3_1009, kimi_k3, grok_4_7, deepseek_v4_pro_0813. Source: the accepted-id list of the agent-spawn tool. **Listed ≠ tested**: none has been run on an RWX task (UNTESTED). |
| Models/APIs on the **team Mac** (Claude Code, Codex, Grok Build, etc.) | UNKNOWN. P01 says "cloud/API models for heavy reasoning". No subscription or key was shown to me. I do not assume any paid access. |
| Relative quality of these models on our tasks | UNKNOWN. I use no public benchmark numbers (P04 rule). The allocation uses **task requirements**, and the choice inside each tier is settled by experiment E-P4-3. |

## Allocation principle
Spend top-tier reasoning only where an error costs **≥ one miss (300 s) or a compliance failure**. Use cheaper or faster tiers for work whose output is checked mechanically by a test. Every agent output that touches the product is reviewed by **a different model family** or by an automated test. Review is never a vote (V2 rule): conflicts are settled by running the experiment.

## Matrix

| Task (RWX) | Complexity | Required intelligence | Tool use | Context need | Frequency | Tier | Review requirement |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Compliance interpretation of new map types vs 08/06 (A/P/G rows) | High | rule reading, adversarial | read only | medium (rules + design) | ~3× (G1–G3) | Top (senior) | second model family + human sign-off |
| Decision-layer design: include rules, fallback-on-unknown (D-11), uncertainty handling | High | causal reasoning about Python semantics (imports, class bodies, decorators, module constants) | read + run held-out eval | high (sqlglot structure + maps) | 2–4 iterations | Top | held-out corpus result (E-P3-1); council G2 |
| Mutant-kind catalogue for held-out corpus (change kinds not in practice) | High | creative + adversarial | read code | high | 1–2× | Top, ≥2 families independently | union of kinds; each kind justified by a code location |
| Packer / scheduler (fill-to-max-load, D-10; exact over worker counts, O-7) | Medium | algorithmic | code + unit tests | low | 1–2× | Mid | property tests vs brute force on small cases (13 §additional) |
| Map builder code (import, symbol, fixture, coverage → test) | Medium | Python AST, pytest internals | code + run | medium | 1× + fixes | Mid | E-P4-1-style determinism check + spot audit vs Graphify (E-P4-2) |
| Labeller harness (apply patch in temp tree, run real suite, record failures) | Medium | systems, pytest flags | code + run | medium | 1× | Mid | re-label 10 % of mutants twice; identical results |
| Output validator and stdout contract (08/04 checklist) | Low–Medium | spec following | code + tests | low | 1× | Mid/Fast | 11-point checklist tests |
| Mutant generation execution (apply catalogue at scale) | Low | mechanical | scripts | low | many | Fast | labeller output is the check |
| Log triage of labelling failures (timeouts, collection errors) | Low | pattern matching | read logs | medium (logs) | many | Fast | escalate unknown patterns to Mid |
| Docs: README, COMPLIANCE.md, build provenance | Low | precise writing | write | low | 2× | Mid/Fast | compliance reviewer (Top) reads COMPLIANCE.md |
| Benchmark ops: run scorer, CPU timing on native x86 | Low | mechanical | run | low | per candidate | Fast or plain script | numbers come from scripts, not models |
| Final-commit choice (G3) | High | judgement under uncertainty | read results | medium | 1× | Top + council | evidence table; no vote |

## Tier → candidate models (UNTESTED; pick by E-P4-3)
| Tier | Candidates available in this environment | Default if E-P4-3 is not run |
| --- | --- | --- |
| Top (senior) | claude_opus_5_5, gpt_6_2_sol / gpt_6_2_astra, gemini_4_carbon, grok_4_7, deepseek_v4_pro_0813, kimi_k3 | claude_opus_5_5 as orchestrator. **One non-Anthropic model as an independent reviewer**, to get family diversity. |
| Mid (specialist/coding) | claude_sonnet_5_5, claude_opus_5_5_fast, gemini_neon, pplx_computer_glm_5_3_1009 | claude_sonnet_5_5 |
| Fast (execution) | claude_opus_5_5_fast, gemini_neon, claude_fable_5_2 | the fastest listed model that passes the task's acceptance test |

Model names alone say nothing about tier. The tier mapping above is a **HYPOTHESIS** to be checked by E-P4-3.

## E-P4-3 — model calibration (proposed, Phase 2, ≤ 45 min)
- **Tasks (objective oracles):** (1) write the packer for 6 worker counts; property-test against brute force. (2) Given 5 sqlglot edits, list the affected test files; oracle = real labelling. (3) Classify 6 techniques against 08/06; oracle = the table we already have.
- **Procedure:** the same prompt and the same files go to 2–3 candidates per tier, without sharing answers.
- **Metric:** task pass rate, then wall time. Token cost if visible.
- **Decision rule:** within a tier, choose the cheapest model that passes all 3. Ties go to model-family diversity across the senior roles.
- **Limit:** one sample per task is noisy. This is a screen, not a benchmark, and no generalisation is claimed.

## Anti-patterns rejected
- Majority vote across models (V2 rule).
- Routing by brand reputation or public leaderboards (P04 rule: no invented or assumed benchmarks).
- Letting any model write numbers into the dossier. Numbers come only from scripts.
