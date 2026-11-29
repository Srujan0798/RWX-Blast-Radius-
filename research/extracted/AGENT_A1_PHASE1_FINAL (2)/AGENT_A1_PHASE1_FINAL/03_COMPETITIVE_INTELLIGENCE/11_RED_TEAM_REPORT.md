# P03 — Red-Team Report

## Strongest case against our expected approach

A sophisticated graph or AST system can lose to a simple selector if it consumes too much CPU, misses dynamic/indirect dependencies, or overfits the pinned sample. The score combines missed-commit penalties, maximum worker load, worker overhead and aggregate container CPU. A higher-recall test set may be safer but cost more CI time; a small test set may look efficient but a single omitted failing test adds 300 seconds. This is a constrained decision problem, not a mandate to maximize graph complexity.

## Critical challenges

1. **Practice score is not the prize metric.** The final is unseen; a solution tuned to 30 sample commits may fail on entirely new edit shapes.
2. **The leader score is only a total.** It does not reveal missed commits, CPU seconds, selected tests, worker allocation or algorithm family.
3. **The visible page is partial.** 218 teams are reported, but only 50 score-bearing rows were exposed in the text extraction; score statistics must be scoped correctly.
4. **A 300-second miss penalty changes optimization.** Reducing selected tests has a high downside if recall is imperfect.
5. **More agents do not solve product semantics.** Public chat already includes participants discussing model orchestration. Our advantage must come from verified impact analysis and scheduling, not the model count.
6. **Parallelism can increase CPU.** A makespan reduction may be erased by two-second worker costs and container CPU time.
7. **No public competitor code was verified.** Any assertion that the leader uses Graphify, AST analysis, dynamic coverage or a specific harness would be fabricated.
8. **Tie-breaking matters.** A final score within one second behind the best may be ordered by earlier submission time; a late marginal improvement inside the tie band could still rank behind an earlier entry.

## Red-team questions for Phase 2

- Does the chosen impact model achieve zero false negatives on all 30 sample patches?
- Which categories of edits are not well represented in the sample?
- Does the map represent decorators, dynamic imports, generated code, fixture indirection, plugin registration and cross-module behavior?
- What is the CPU cost of building the candidate set compared with the CI time saved?
- Can a no-op / comment-only patch be safely classified? Official description says a comment-only change is not promised harmless; do not hardcode that it cannot fail.
- Are test durations sufficiently skewed that balanced worker count matters more than simple round-robin?
- Does the exact local scorer agree with server-reported simulated seconds after accounting for CPU time?
- Can a clean public rebuild restore the exact submitted commit after cutoff?

## Red-team conclusion

No current evidence establishes that our proposed graph/harness architecture will outperform the leaderboard. The opportunity is credible because official rules permit useful baseline-derived maps and the scoring function is explicit, but only a local proof of zero misses and superior total score can support a winning claim.
