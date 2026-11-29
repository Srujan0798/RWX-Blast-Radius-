# Approach Classification Matrix (Theoretical & Inferred)

| Category | Status | Generalization Risk | Theoretical Potential |
| --- | --- | --- | --- |
| A–B. File / Import Mapping | `INFERRED` (likely baseline teams ~200–300 s) | Low miss risk if transitive | Moderate (`sqlglot` dialect files are large) |
| C. Coverage-Driven Selection | `INFERRED` (likely top-20 teams ~160–200 s) | Medium if new code paths added | High when paired with import graph |
| D–F. AST / Symbol / Name Graphs | `HYPOTHESIS` (likely top-5 `<152 s`) | Low if conservative fallback on dynamic/init | **Very High** (cuts intra-file false positives) |
| G. Program Slicing | `HYPOTHESIS` | High complexity in Python | Diminishing returns vs NameRTS |
| H. Dynamic Test Execution at Runtime | `VERIFIED` (explicitly allowed, charged to CPU) | Low miss risk | Useful only for ambiguous >2s commits |
| K–L. Runtime-Aware + LPT Scheduling | `INFERRED` (essential for `<150 s`) | Zero miss risk | **High** (optimizes `max_w + 2*k`) |
