# P09 Executive Summary — RWX Proof-of-Work & Experimental Validation

**Protocol:** P09 (RWX Proof-of-Work, Benchmark Engineering & Experimental Validation, v1.0)  
**Target Track:** [RWX — Blast Radius](https://www.joinbuilders.org/buildathon/tracks/blast-radius) (`VERIFIED`)  
**Phase Boundary:** **Phase 1 Planning Only.** No official sample archives have been downloaded or executed, no failing-test labels or runtime measurements have been fabricated, and all experiments below carry status **`PLANNED`**.

## 1. Validation Philosophy
1. **Falsification First:** Every component in P08 (**Hybrid 2** primary, **Hybrid 1** backup) must earn its complexity against the official scoring function:
   $$\text{Score} = \text{busiest\_worker\_test\_s} + 2 \cdot \text{num\_workers} + 300 \cdot \text{missed\_commit} + \text{cpu\_s}$$
   (middle of 3 runs, rounded to `0.1 s`, `VERIFIED`).
2. **Strict Metric Separation:** Wall-clock time, simulated test execution time, `cpu_s`, and peak RSS are tracked separately; local M4 Pro (ARM64) timings never substitute for `linux/amd64` container measurements.
3. **Zero-Miss Priority:** Because `missed_commit` adds `+300.0 s` (`>2x` the `#1` leaderboard score of `136.1 s` at `15:02 IST`), P0 correctness and safety gates strictly block P2/P3 micro-optimizations.

## 2. Standardized Experiment Spec Schema
Every experiment in `15_RWX_EXPERIMENTAL_VALIDATION/` uses the governance fields:
`EXPERIMENT_ID`, `ARCHITECTURE`, `HYPOTHESIS`, `INPUT`, `CONFIGURATION`, `PROCEDURE`, `EXPECTED_OUTPUT`, `METRICS`, `RESULT` (`PLANNED`), `INTERPRETATION`, `DECISION`, `SOURCE_OR_COMMIT`, `REPRODUCTION_COMMAND`.
