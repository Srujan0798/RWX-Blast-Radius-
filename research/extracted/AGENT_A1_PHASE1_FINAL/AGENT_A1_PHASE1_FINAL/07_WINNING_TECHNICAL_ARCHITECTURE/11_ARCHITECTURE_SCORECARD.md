# Competitive Architecture Scorecard (Section 12 Weights)

Weights: Safety `30%` · Test Reduction `25%` · CPU/Runtime `15%` · Unseen Generalization `15%` · Feasibility `10%` · Auditability `5%`. *(Engineering judgments 1–10, not competition predictions.)*

| Architecture | Safety (30%) | Reduction (25%) | CPU (15%) | Gen. (15%) | Feas. (10%) | Audit (5%) | Weighted (/10) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Hybrid 2 (Cov + NameRTS + Guard + k* LPT)** | 9 (2.70) | 9 (2.25) | 9 (1.35) | 9 (1.35) | 7 (0.70) | 10 (0.50) | **8.85** |
| **Hybrid 1 (Cov + Import + Guard + k* LPT)** | 9 (2.70) | 7 (1.75) | 9 (1.35) | 9 (1.35) | 9 (0.90) | 10 (0.50) | **8.55** |
| **Arch C (NameRTS + k* LPT)** | 8 (2.40) | 9 (2.25) | 8 (1.20) | 8 (1.20) | 7 (0.70) | 10 (0.50) | **8.25** |
| **Arch A (Conservative File/Import)** | 9 (2.70) | 3 (0.75) | 10 (1.50) | 9 (1.35) | 10 (1.00) | 10 (0.50) | **7.80** |
| **Arch B (Static AST Only)** | 5 (1.50) | 7 (1.75) | 9 (1.35) | 6 (0.90) | 8 (0.80) | 10 (0.50) | **6.80** |

*Why high precision can still lose:* Missing a single failing test adds `+300.0 s`, wiping out `~20x` worth of precision gains.
