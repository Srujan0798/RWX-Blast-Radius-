# 12 — Empirical Evidence Matrix and Comparison Framework (P05 v1.0)

## 1. Evidence strength per claim
| Claim | Source | Class | Setting | Re-checked by me? |
| --- | --- | --- | --- | --- |
| Selecting all modification-traversing tests is safe (controlled RT) | B02 | formal theorem | any language | proof read |
| No algorithm computes inclusiveness/precision in general | B01 | formal | any | read |
| LPT ≤ (4/3 − 1/(3m)) OPT | B24 | formal theorem | scheduling | read; E-P5-5 worst 1.0556 on small instances |
| Ekstazi −32% / −54% end-to-end | B05 | PAPER-REPORTED | Java, 32 projects | no |
| Class-level static ≈ Ekstazi; method-level static poor | B06 | PAPER-REPORTED | Java, 22 projects | no |
| Reflection is the only observed static-RTS unsafety cause | B08 | PAPER-REPORTED | Java, 24 projects | no |
| NameRTS TestR 69.90%, SafeR 99.6% | B12 | PAPER-REPORTED | Python, 10 projects, 500 commits | **re-aggregated from artefacts: 69.91%, 498/500 (E-P5-6)** |
| EkstaP 7.42%, BabelRTS 28.36% / 76.6% safe | B12 | PAPER-REPORTED | same | **re-aggregated: identical (E-P5-6)** |
| Eager import 83.27% / 80.92% | B12 | PAPER-REPORTED | B12's projects | sqlglot measured instead: 27.7% / 0% (E-P5-2) |
| CF pruning is the dominant precision mechanism | B12 RQ3 | PAPER-REPORTED | same | consistent: unpruned propagation saturates at ~68% on sqlglot (E-P5-3/3b) |
| pytest-rts missed faults 0–2% (file) / 16–24% (line) | B14 | PAPER-REPORTED | Python, 3 projects, mutation-based | no |
| PyCG 99.2% precision / 69.9% recall | B16 | PAPER-REPORTED | PyCG benchmark | no |
| DynaPyt overhead 1.2×–16× | B17 | PAPER-REPORTED | Python | no |
| Faster-recently-failed TCP is best | B22 | PAPER-REPORTED (abstract) | Java CI, LRTS | no |
| sqlglot: static closure misses import-time modules in 38/60 test files | E-P5-2b | MEASURED | sqlglot eb11aec, py3.14.8 sandbox | reproducible script |
| sqlglot: 28.7% of covered lines in no test context | E-P5-4 | MEASURED | cov.db (P04 run) | reproducible script |
| 8 workers never optimal in 2,400 random selections; run-all best k = 4 | E-P5-5 | MEASURED + formal relaxation | public sample durations | reproducible script |

## 2. Comparison framework (P05 columns)
Scales: Safety ∈ {formal, empirical-high, empirical-low, unsafe-known}. Precision and Overhead ∈ {low, med, high} relative to the other rows. Python applicability ∈ {native, adaptable, poor}. RWX compliance per 08/06. Expected value is my judgement (INFERENCE), to be replaced by Phase 2 measurements.

| Method | Granularity | Analysis | Input | Safety | Precision | Overhead | Scalability | Reproducibility | Python applicability | RWX compliance | Integration effort | Expected value |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Retest-all | suite | none | none | formal (trivial) | none | none | trivial | exact | native | yes | none | baseline 36.8 s/commit |
| DejaVu CFG walk (B02) | edge/statement | dynamic traces + CFG diff | traces of P, P′ CFG | formal (controlled RT) | high | high (trace storage, CFG diff) | O(\|T\|·n·n′) | no package | adaptable (bytecode CFG) | A1+A5 | high | low-medium (cost vs benefit unclear) |
| Ekstazi / EkstaziP (B05, B12) | file | dynamic | file deps per test | empirical-high (500/500 in B12) | low on Python (7.42%) | low | high | tool + artefact | native (EkstaziP) | A1/A2 | low | low (eager import) |
| Class/module static (B06, BabelRTS) | file/class | static | import/use graph | unsafe-known in Python (76.6% in B12; E-P5-2b) | med | very low | high | tool (GPL for BabelRTS) | adaptable | A2/A4 | low | low alone; useful as a component |
| Method-level static (B06, PyCG) | function | static call graph | AST | unsafe-known (recall ~70%) | med | low | med | tool | adaptable | A4 | med | low alone |
| Line coverage (B14) | line | dynamic | coverage map | unsafe-known on sqlglot (28.7% unattributed) | high (2.9% per random line) | build-time only | high | tool | native | A1 | low | medium as a component |
| Block checksums (B15 testmon) | block | dynamic + checksum | coverage + AST | empirical-unknown | high | low | high | tool (MIT) | native | A1/A5 | low-med | medium-high as a component |
| NameRTS (B12) | test file | hybrid name graph + runtime names + CF pruning | bytecode, import graph, AN[t], probes | empirical-high (99.6%) | high (69.9%) | ~10% of RunAll | high | artefact re-aggregates | native | adaptation needed (run-time parts → build time) | high (re-implementation) | high as design input; transfer unproven |
| Hybrid C3 (ours, HYPOTHESIS) | test ID | coverage backbone + name rules for shared/registry state | cov map, element graph, registry map | target: formal relative to model | target: high | build-time + <1 s selection (unmeasured) | high | own scripts | native | A1–A5 | med-high | to be measured (E-P5-Q1/Q2) |
| LPT + per-commit k (B24) | assignment | combinatorial | durations | n/a | n/a | negligible | high | exact | native | yes | trivial | certain gain vs fixed k (E-P5-5) |
| History-based TCP (B22) | ordering | history | failure history | n/a | n/a | low | high | Zenodo artefact | native | not usable (no history; order irrelevant) | — | none |
| Learned selection (B23) | test | ML | labelled history | statistical | high | med | high | proprietary | native | P5 → not shipped | — | none for product |
