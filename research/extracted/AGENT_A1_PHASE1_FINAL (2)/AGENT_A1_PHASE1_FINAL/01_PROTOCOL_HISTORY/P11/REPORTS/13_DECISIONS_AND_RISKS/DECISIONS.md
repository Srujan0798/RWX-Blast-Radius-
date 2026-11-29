# A1 decision register — final as of P11

| ID | Decision | Basis | Status |
|---|---|---|---|
| DEC-01 | Scope is RWX — Blast Radius only | User's fixed track selection and official challenge | FINAL; do not reopen |
| DEC-02 | Primary implementation starts with A+E+F | Explicitly permitted baseline maps, scoring asymmetry, unmeasured complexity risk | APPROVED AS PHASE 2 HYPOTHESIS; not benchmark validated |
| DEC-03 | Backup is conservative path/package selection + full fallback | Safer if graph/index capability or permission fails | APPROVED AS FALLBACK HYPOTHESIS |
| DEC-04 | AST/symbol/NameRTS metadata disabled initially | Official permission not explicit and no ablation exists | GATED / UNRESOLVED |
| DEC-05 | Coverage absence cannot exclude a test | Coverage proves observed execution only | FINAL SAFETY INVARIANT |
| DEC-06 | Unknown patch/dependency resolution widens selection | 300s per-commit miss penalty | FINAL SAFETY INVARIANT |
| DEC-07 | Keep dependency evidence indexes separate | Avoid untyped mixed-edge propagation | APPROVED DESIGN |
| DEC-08 | Virtual worker assignments only | Output workers represent scheduling; selector does not need subprocesses | APPROVED DESIGN |
| DEC-09 | Compare k=1..8 by makespan + 2s*k and include CPU in overall total | Official score | FINAL MATHEMATICAL CONTRACT |
| DEC-10 | Run official unchanged baseline before implementation | Makes score comparisons meaningful | P0 REQUIRED |
| DEC-11 | Seven development workstreams retained; model council invoked selectively | Operating contract and P10 overhead critique | APPROVED OPERATING POLICY |
| DEC-12 | No agent/model/network dependency in product runtime | Runtime offline boundary | FINAL SAFETY INVARIANT |
| DEC-13 | Preserve complete historical reports and label incomplete evidence honestly | Auditability | FINAL PACKAGE POLICY |
