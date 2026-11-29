# Official Starter Inspection Checklist (First 30 Minutes of Phase 2)

Inspect immediately upon extracting `blast-radius-sample.tar.gz` and `SCORING.md`:
1. **`SCORING.md` & `README.md`:** Confirm exact `cpu_s` formula (user+sys vs wall), rounding (`round` vs `ceil` to `0.1 s`), tie-break behavior, and submission CLI/git rules.
2. **`Dockerfile` & Dependency Files:** Lock exact Python version, base image, installed packages, and whether `sqlglot` is installed pure-Python or `sqlglot[c]`.
3. **Starter Code & Official Evaluator (`Makefile` / `make sample`):** Inspect how starter partitions all tests across 3 workers and how `make sample` invokes the container.
4. **`/data/tests.json`:** Record exact JSON keys (`id` type `int`/`str`, `path`/`file`, `nodeid`, `duration` unit), total test count, and missing/zero duration edge cases.
5. **`/data/commits/*.patch` & Sample Ground Truth:** Record commit count, patch sizes, edit categories, and official failing test labels (for local `Stage C` evaluation only — **never** embed in product).
