# Allowed vs Prohibited Intelligence (`SRC-02`)

- **Permitted (`VERIFIED FACT`):**
  - Static or dynamic maps built from the pinned `eb11aec` commit: **coverage maps, import maps, fixture maps**.
  - Running `sqlglot` tests during `docker build` (slower builds) or committing precomputed maps as plain files in git (`<= 20 MB` repo).
  - Running `sqlglot` tests at runtime (charged to CPU seconds).
- **Prohibited (`VERIFIED FACT`):**
  - *"No answers worked out ahead of time and looked up by patch: no table from a patch, or from a kind of edit, to the tests it breaks."*
  - No code sharing between teams; top entries are read by organizers and must be explainable.
- **Auditability Boundary (`INFERENCE`):** Every map stored in the repo must be deterministically reproducible from `sqlglot@eb11aec` alone—never keyed on practice commit IDs, patch hashes, or synthetic edit-type-to-test-ID tables.
