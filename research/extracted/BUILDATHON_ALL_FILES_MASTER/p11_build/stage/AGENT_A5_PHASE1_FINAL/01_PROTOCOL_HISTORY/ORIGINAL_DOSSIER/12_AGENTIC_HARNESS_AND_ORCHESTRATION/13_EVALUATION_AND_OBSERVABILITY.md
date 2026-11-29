# 13 — EVALUATION AND OBSERVABILITY

P06 FILE 13 | AGENT A1 | 2026-11-21 | Protocol Section 9 executed: measurable evaluation for every
engineering iteration, acceptance machinery, reviewer procedure, regression detection, failure
classification, and the learning rule (the harness learns which workflows are RELIABLE - it does not
blindly reinforce prior actions).

## 1. Metrics (protocol list -> collection mechanism)

| Metric | Mechanism | Store / cadence |
| --- | --- | --- |
| Task completion rate | event log TASK_COMPLETED vs CREATED per phase | per phase boundary |
| First-pass correctness | acceptance predicate result on first attempt (retry count recorded) | event log field |
| Regression rate | mutant suite + sample replay diffs between configs | BENCHMARK_LEDGER per config |
| Review rejection rate | AG-4 objections / gated artifacts | review minutes rollup |
| Agent execution time | event timestamps per task | event log |
| Context/token consumption | OTel claude_code.token.usage (+cost.usage) per lane/session; /usage interim | OTLP file (P2) + run captures |
| Model/tool failure rate | OTel api_error events; gate FAIL events; tool_result outcomes | event log + OTel |
| Test coverage | pytest/coverage on decision-path code | CI artifact per merge |
| Benchmark score | BENCHMARK_LEDGER simulated s + official feedback triplets | ledger (source of truth) |
| Resource consumption | Docker stats + CPU seconds per replay (the score component) | ledger row |
| Integration success | CI required-check outcomes per merge | GitHub + event log |

## 2. Automated acceptance (what "done" means, mechanically)

- Every task closes on a predicate: script gate (just gate / graph-check / manifest / placeholder
  scan) or AG-4 written pass for judgment artifacts. No self-reported completion.
- The submission gate g4/g5 is the hardest gate: validity=1 AND miss=0 on sample AND mutants AND
  CPU<=budget AND package freeze checks AND derivation-chain review - all machine or signed checks
  (file 10 Section 1). A submission without g5 green is structurally impossible via just submit.

## 3. Independent reviewer agents (procedure)

- AG-4 reviews artifacts with the delegation contract in hand: checks criteria list item-by-item,
  writes objection or pass WITH the checked criteria; never reviews own authorship (independence rule).
- For open-ended artifacts (red-team reports, research syntheses), the Anthropic-verified judge
  configuration is adopted: a SINGLE LLM-judge call scoring 0.0-1.0 against an explicit rubric
  (factual accuracy, citation accuracy, completeness, source quality, tool efficiency) proved most
  consistent vs multi-judge setups (S042); binary graders for machine-checkable sub-criteria; rubric
  calibrated against the orchestrator's own review (human calibration loop, per Anthropic evals
  guidance S046).
- Guard-file pattern for autonomy (verified, S046): status/milestone JSON with a passes boolean the
  agent MUST update, tests marked unacceptable-to-edit - used in replay run manifests so a candidate
  cannot grade itself.

## 4. Continuous integration and regression detection

- CI (amd64 native x64, free): build from nothing + RUN_FLAGS smoke + determinism (byte-identical x3)
  + size gate + pytest + graph-check + placeholder scan; required checks on the integration branch.
- Regression detection: any config change replays the FULL mutant set (not just sample); a config is
  only comparable via ledger rows (never memory); per-kind miss breakdown catches silent recall loss
  even when aggregate score improves.
- Benchmark comparison: configs ranked by WORST-CASE mutant robustness first, sample score second
  (R-008 discipline), CPU third; submission candidates must improve the frontier on this ordering.

## 5. Trace analysis and failure classification

| Class (local) | Definition | Typical evidence |
| --- | --- | --- |
| VALIDITY | output format/JSON lines/BOM/size violations | g3 format checks |
| RECALL | missed failing test (the +300 s class) | mutant per-kind breakdown |
| CPU | decision path above budget | py-spy/cProfile archives |
| PARSE | patch parser misses shapes | unidiff vs hand-rolled A/B table |
| PARITY | local vs CI/official scorer divergence | C-01-class recon |
| AGENT | protocol/process failure | MAST categories: system design / inter-agent misalignment / task verification (arXiv 2503.13657 - verified taxonomy; mapped in review minutes) |

Every INCIDENT event records class + cause + fix-or-mitigation; the weekly-equivalent rollup (here:
phase boundary) feeds the playbook.

## 6. Learning rule (reliability, not blind reinforcement)

1. A workflow change is ADOPTED only with evidence: >= 2 consecutive gate-clean runs or a classified
   failure it demonstrably removes; else it stays experimental.
2. Playbook bumps are versioned + logged (file 07 Section 5); a bump that regresses any gate is
   reverted and the trigger re-classified.
3. Council value measurement (Mode 1 obligation): per session record - (a) delta between independent
   drafts (substantive / cosmetic / none), (b) disagreement resolution + reason, (c) any downstream
   gate failure attributable to the adopted design. Summary lands in EXECUTION_HISTORY at phase
   boundaries. A council session that yields no substantive delta twice consecutively triggers a
   scope review (fewer sessions) - token budget defense (R-024).
4. Degenerate-council caveat: with a single model family, independent drafts measure CONTEXT
   isolation value, not cross-vendor diversity (diversity evidence is directional only - S042);
   results are labeled accordingly and never extrapolated to cross-vendor claims.

## 7. Observability stack (concrete)

- Headless runs: stream-json captures per run id (scripts/runs/<run_id>/) - the tool-call record and
  result costs.
- Sessions: transcripts (plaintext; retention tuned; scrub before handoff) + /usage interim.
- OTel (P2 collector): metrics claude_code.session.count / token.usage / cost.usage / lines_of_code /
  commit.count / active_time.total; events user_prompt / tool_decision / tool_result / compaction /
  subagent_completed / hook_execution_* / api_error / safety_event. Enabling vars set in USER/managed
  settings (repo settings cannot set exporter vars - verified); OTel_* vars are not passed to
  subprocesses (verified) - lane-level attribution comes from the event log, not env inheritance.
- GenAI semantic conventions: pre-stable ("Development" status, relocated repo) - used as orientation
  only, never as a stable contract (S044).

## 8. Reporting cadence

| When | What | Where |
| --- | --- | --- |
| Every gate | GATE_RESULT event (+INCIDENT if FAIL) | event log |
| Lane session end | memory checkpoint + ledger proposals | files 09 Section 5 |
| Phase boundary (T0..T6) | metrics rollup + council measurement + ledger merges + EXECUTION_HISTORY entry | dossier |
| Submission | SUBMISSION event + feedback triplet + board delta | ledger + 09_/05 successor |
| P07/P10 boundaries | failure-class rollups feed those protocols | cross-refs |
