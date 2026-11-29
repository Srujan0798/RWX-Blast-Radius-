# 11 — Architecture Scorecard

## Weighted framework

The revised P07 protocol specifies:

| Criterion | Weight |
|---|---:|
| Failure-detection safety | 30% |
| Expected reduction in simulated test execution | 25% |
| Runtime and CPU efficiency | 15% |
| Generalization to unseen changes | 15% |
| Implementation feasibility | 10% |
| Auditability and compliance | 5% |

Scores are 1–10 engineering judgments based on current research and specifications. They are not benchmark measurements, not competition scores and not win probabilities.

## Score matrix

| Architecture | Safety | Reduction | CPU/runtime | Generalization | Feasibility | Audit/compliance | Weighted /10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| A — Conservative maps | 8 | 3 | 9 | 7 | 9 | 9 | 6.90 |
| B — AST/symbol impact | 6 | 7 | 7 | 6 | 6 | 7 | 6.45 |
| C — Name graph | 6 | 9 | 7 | 6 | 5 | 6 | 6.80 |
| D1 — Safety union hybrid | 9 | 7 | 7 | 8 | 7 | 9 | 7.85 |
| D2 — Selective corroboration | 6 | 9 | 8 | 6 | 5 | 7 | 7.00 |
| E — Uncertainty controller | 9 | 6 | 8 | 9 | 8 | 9 | 8.00 |
| F — Scheduler layer only | 10* | 8* | 9 | 9 | 9 | 10 | 9.10* |
| G — Full incremental hybrid | 8 | 9 | 8 | 8 | 5 | 7 | 7.90 |
| G-Lite — staged conservative hybrid | 9 | 8 | 8 | 9 | 8 | 9 | **8.50** |

Weighted score: `Σ(weight × criterion_score) / 100`.

\*F is an orthogonal scheduling layer, not a standalone selector. Safety 10 means it preserves the input selected set and introduces no selection omissions by itself; reduction 8 is conditional on improving the schedule. Its score must not be compared with standalone selectors as if it identifies failing tests.

## Rationale

### A
High auditability and feasibility; limited selectivity because coarse file/import/coverage maps can select many tests.

### B
AST can identify changed elements and reduce file-level over-selection, but dynamic semantics and incomplete resolution limit safety.

### C
NameRTS demonstrates promising Python-specific precision but its reported metric is affected test files, not RWX failing tests; pruning and runtime metadata are concerns.

### D1
Union of independent positive sources supports safety and unseen-change resilience, but may grow candidate sets and cost.

### D2
Potentially highest selection precision, but corroboration/intersection can be unsafe when one evidence source is incomplete.

### E
Categorical uncertainty widening has a strong safety posture without invented probabilities. Its performance depends on how often broad fallbacks occur.

### F
Scheduling is a low-complexity score lever after selection, but does not improve fault detection.

### G
Highest theoretical integration potential among full architectures, but too much complexity unless ablations show each layer earns its cost.

### G-Lite
Best balance in current engineering judgment: staged complexity, safety-oriented union, explicit fallback and separate scheduler. Must still pass Phase 2 experiments.

## Decision

Primary: G-Lite, staged from A → D1/E → B/C only if evidence supports → F.  
Backup: A + E + F.  
Selective experimental variant: D2, never default until held-out safety is demonstrated.
