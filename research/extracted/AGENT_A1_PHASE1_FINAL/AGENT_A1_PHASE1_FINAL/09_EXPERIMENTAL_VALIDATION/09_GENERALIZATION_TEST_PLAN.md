# Validation Stage I — Generalization & Unseen-Change Testing

Status: **`PLANNED`**. Prevents overfitting to the `~30` sample commits and enforces zero patch-to-failure lookup tables.

## 1. Generalization Suites
1. **Leave-One-Change-Category-Out (LOCO):** Group sample commits by `EditKind` (function edit, class method, import change, shared variable, inheritance, refactoring, multi-file, deletion, rename, new module, cross-module, unsupported syntax); verify zero category-specific hardcoding.
2. **Offline `sqlglot@eb11aec` Historical/Synthetic Mutation Suite (Offline Research Only):** Generate synthetic structural patches on `eb11aec` (renamed dialect files, deleted helper functions, modified `Parser` class attributes, new dialect modules, cross-module imports) and verify `pytest` ground-truth failures are 100% captured by `S_c`. *(Clearly marked **offline research only** — never bundled in submission.)*
3. **Holdout Split:** Tune any `M7` heuristic thresholds on `50%` of practice commits; evaluate frozen parameters on the remaining `50%` holdout.
