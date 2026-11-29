# Evaluation and Observability

## Evaluation hierarchy

The harness must distinguish worker success from actual engineering success.

| Level | Metric | Example | Acceptance authority |
|---|---|---|---|
| Task | Task completion and contract compliance | Output files exist with required schema | Orchestrator |
| Code | Correctness and regression | Targeted tests, full tests, static checks | Test suite |
| Agent | First-pass acceptance, revision count, tool failure, elapsed time | How often an agent returns a usable patch | Orchestrator ledger |
| Integration | Merge success, full harness pass, output validity | Main branch stays green | A1 + official validators |
| Product | Official simulated CI seconds, misses, CPU seconds, memory, wall time | RWX scorer result and components | Official scorer |

## Per-task measurements

- task ID, attempt ID, agent ID and reviewer;
- provider/model identifier if known (do not infer model tier from name);
- input artifact hashes and base Git SHA;
- selected skills/tools and versions;
- start/end timestamps and duration;
- command name, exit status and output artifact path;
- acceptance tests and results;
- retry/escalation count;
- tokens/cost only where provider reports them reliably;
- code diff statistics and merge status.

## Benchmark run manifest

For product experiments, record: exact commit, container image digest, scorer version, test/commit dataset identity, command, run count, wall time, CPU user+system time, peak memory, simulated score, misses/penalty count, worker distribution, stdout validation, and environment architecture.

No claim of improvement without repeatable apples-to-apples runs against a pinned baseline.

## Tracing

Start with small JSONL event logs. OpenTelemetry GenAI semantic conventions provide a useful common vocabulary for model and tool-call spans, but avoid shipping a tracing stack if it delays implementation. Add OTel only if its setup cost is justified and sensitive content is redacted.

Recommended spans: `agent.task`, `llm.request`, `tool.call`, `command.exec`, `test.run`, `review`, `merge`, `benchmark.run`.

Recommended attributes: task ID, agent role, model provider/name where available, operation, tool name, duration, status, retry index, input/output hash, git SHA. Do not log API secrets or raw sensitive tool arguments.

## Evaluation rules

- A model's self-report is not a test result.
- Tests are executed by deterministic commands outside the model's narrative.
- The official scorer determines product score.
- Reviewer must not be the same agent instance that produced the patch.
- If measurements vary, report distribution/median and investigate machine contention.
- Do not optimize developer-agent metrics at the expense of the actual RWX score.
