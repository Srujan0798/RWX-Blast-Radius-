# Regression-Test Selection Foundations

## 1. Distinguish three different operations

- **Test-suite minimization:** remove redundant test cases while preserving a chosen adequacy criterion for a fixed program/version. It is not inherently change-aware.
- **Regression-test selection (RTS):** for a particular change, choose a subset that is relevant to the modified behavior. Safety is central: tests that can reveal regression faults should not be omitted under the technique's assumptions.
- **Test-case prioritization (TCP):** reorder an existing selected suite to expose faults earlier or optimize a time-dependent objective. Prioritization does not necessarily reduce the selected set.

The Yoo–Harman survey treats these as related but distinct research problems. RWX is primarily an RTS/set-selection problem followed by a worker assignment/scheduling problem. It is not conventional TCP: the scorer uses total assigned test duration through worker makespan and does not define a reward for detecting a failure earlier in a worker's sequence.

## 2. Safe RTS and modification traversal

Rothermel and Harrold's 1997 technique compares control-flow graphs of an original and modified program, identifies modified nodes, and selects tests whose execution paths traverse relevant modified nodes. The paper develops safety reasoning under controlled-regression-testing assumptions: if a test reveals a fault in the modified program, the technique aims to ensure it is included when a relevant modification is traversed.

This is a useful intellectual foundation: select by an over-approximation of semantic impact, not by a memorized patch label. But its assumptions and representation do not transfer automatically to dynamic Python. Dynamic imports, reflection, callbacks, monkey patching, shared state, decorators and runtime dispatch complicate complete static dependency capture.

A formal guarantee is only as strong as its model and assumptions. A graph that omits a real dynamic edge can produce an unsafe selection even if graph reachability is implemented perfectly.

## 3. Empirical evidence cautions against a universal winner

Systematic reviews by Engström et al. found that RTS results depend on technique, system, test suite and experimental setting; the evidence does not establish one universally superior method. Thus a paper's headline reduction should not be selected without testing against sqlglot, its exact test suite and RWX's scorer.

The correct Phase 2 comparison is not “which paper reports the greatest average skipping?” It is “which method yields the lowest valid RWX score on the official sample while retaining acceptable generalization evidence?”

## 4. Relevance to RWX

RWX rewards a safe reduced set and low worker makespan, but penalizes a commit with any omitted failing test by 300 seconds. Therefore:

1. Correctness/safety dominates marginal test skipping where uncertainty is high.
2. An over-approximation may be rational even if it includes extra tests.
3. The selection unit is tests/test IDs, not just source files.
4. Coverage and dependency graphs provide evidence but do not automatically prove semantic irrelevance.
5. Scheduling is a separate optimization after the set is chosen.

## 5. Research translation

Use the foundational literature to define an explicit safety claim for any proposed selector:

- What code model is analyzed?
- What dependency types are represented?
- Which Python constructs are outside the model?
- How are unknown edges handled?
- What conditions cause conservative widening?
- What experiment measures missed failing tests?

Do not describe a heuristic as “safe” unless the guarantee and assumptions are established. Otherwise call it empirically evaluated or conservative, with measured limitations.
