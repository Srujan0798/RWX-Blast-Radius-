# Test Prioritization vs Test Selection

## 1. Definitions

- **Selection** removes tests from the execution set for a particular change.
- **Prioritization** reorders tests within the chosen set to expose failures earlier.
- **Minimization** removes redundant tests from a suite under a specified adequacy criterion.

## 2. ISSTA 2024 long-running suites study

The 2024 ISSTA study “Revisiting Test-Case Prioritization on Long-Running Test Suites” introduces LRTS, reporting 21,255 CI builds and 57,437 test-suite runs across 10 open-source projects (2020–2023), with mean suite duration around 6.5 hours. It compares 59 prioritization techniques and reports that prioritizing faster tests that recently failed performs particularly well on that dataset.

This is a prioritization result, not a regression-test subset-selection result. It targets earlier failure discovery during long CI runs.

## 3. RWX applicability

The official RWX score is based on total selected test duration, worker makespan, per-worker cost, CPU time and missed-failure penalty. The specification does not define a benefit for detecting failures earlier in a worker's execution order. If every selected test is still charged by recorded duration, reordering the same worker's tests should not improve the mathematical score.

Prioritization may become relevant only if the actual scorer uses early termination, if order changes CPU/resource behavior, or if a worker execution protocol has a verified ordering effect. These possibilities are not established by the documented scoring equation.

## 4. Decision

**Low priority for RWX.** Focus on safe test-set selection and worker assignment. Do not import historical-failure ranking techniques unless Phase 2 demonstrates an effect under the actual scorer and the data source is permitted. RWX prohibits patch-to-failing-test answer lookups; historical data must not become an impermissible patch-answer table.
