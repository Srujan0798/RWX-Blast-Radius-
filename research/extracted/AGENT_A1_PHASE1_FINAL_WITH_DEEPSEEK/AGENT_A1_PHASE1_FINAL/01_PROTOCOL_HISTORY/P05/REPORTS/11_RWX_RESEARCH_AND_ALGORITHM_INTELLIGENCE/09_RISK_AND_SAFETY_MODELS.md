# Risk and Safety Models for RWX

## 1. The penalty structure

For each commit, a 300-second penalty applies if at least one failing test is omitted. It is a per-commit indicator, not a 300-second charge per missed test. This discontinuity makes “almost all failing tests selected” potentially much worse than “all failing tests selected.”

Let:
- `S_i` be selected test IDs for commit i.
- `F_i` be the unknown set of failing test IDs under the modified commit.
- `miss_i = 1` if `F_i` is not a subset of `S_i`, else 0.
- `M_i` be the maximum selected worker load in seconds (zero if no workers).
- `k_i` be the number of nonempty workers.
- `CPU` be total process CPU seconds.

The documented score structure is:

`Score = Σ_i [ M_i + 2 k_i + 300 × miss_i ] + CPU`

Durations are rounded to integer milliseconds for worker-load calculation, then the load is converted to seconds as specified. The exact aggregate is evaluated three times and the middle score is reported rounded to one decimal; all runs must be valid.

## 2. Expected-cost framing (hypothesis)

Define `p_i(S_i) = P(F_i is not a subset of S_i)` for the distribution of unseen commits. Then a planning model is:

`E[Cost_i] = E[M_i] + 2 E[k_i] + 300 p_i(S_i) + E[CPU_i]`.

This is a decision model, not a known probability estimate. Do not invent `p_i`. Calibrate only with legitimate training/validation partitions of the sample set and remain cautious about hidden-distribution shift.

For a proposed additional test, the inclusion decision's expected benefit can be described as:

`Benefit ≈ 300 × (p_before − p_after) − ΔM − 2Δk − ΔCPU`.

Include the test if the risk reduction plausibly outweighs its incremental cost. The difficulty is estimating the change in miss probability; a static confidence score is not a true probability until calibrated.

## 3. Safe over-approximation vs aggressive pruning

A candidate selector should have confidence classes:
- **Direct evidence:** change intersects test-covered/structurally linked code.
- **Strong inferred relation:** dependency/definition/use/import/fixture path links changed code to test.
- **Ambiguous relation:** dynamic name, callback, reflective access, decorator registry, global/shared state, unresolved import.
- **Unsupported parse or artifact:** diff/parser mismatch, missing metadata, unknown file mapping.

Include direct/strong relations. For ambiguous or unsupported classes, widen to a coarse test/file scope or full suite according to validation. Do not use a high-confidence label without a measured or formal basis.

## 4. Conservative fallback policy candidates

Potential fallback triggers:
- Patch does not parse or hunk cannot map to base source.
- Binary/rename/delete behavior not modeled.
- Dynamic imports or reflective names cannot be resolved.
- Decorator/registration/dispatch mechanism changed.
- Shared state or global binding changed.
- Project plugin/test collection configuration changed.
- Baseline metadata is missing or inconsistent.

The fallback may select all tests, all tests associated with the containing package, or a broader import closure. Compare these policies using the official scorer. The safest fallback is not necessarily the cheapest; its value depends on how often it triggers and the commit penalty.

## 5. Calibration and anti-overfit

Use allowed sample answers only as a local evaluation oracle, never as embedded patch-to-failure mappings. Separate sample commits into design/tuning and held-out validation groups before trying thresholds. Track missed failing test IDs, not merely test files or aggregate score. Do not tune on final hidden data or attempt to infer hidden patch answers.

## 6. Critical caveat

Zero observed misses on a small public sample is necessary evidence for a candidate but does not prove zero miss probability on unseen changes. Use structural fallback, review dynamic language edge cases and retain the distinction between empirical safety and a formal guarantee.
