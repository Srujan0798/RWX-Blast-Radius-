# Validation Stage J — Determinism & Reproducibility

Status: **`PLANNED`**.
- **Repeatability Check (`EXP-J01`):** Run the full runtime container `5x` sequentially on identical `/data` inputs; assert byte-for-byte identical `stdout` JSONL (`sha256` match across all 5 runs).
- **Determinism Enforcements:**
  - `PYTHONHASHSEED=0` in `Dockerfile`.
  - Sorted patch enumeration (`sorted(commits_dir.glob("*.patch"))`), sorted bitset iteration, deterministic tie-breaking by `test_id` in `M8` LPT.
  - Pinned `pip` package versions and pinned `sqlglot@eb11aec` SHA in `Dockerfile`.
  - Reproducible Docker build check (`--platform linux/amd64`) + `meta_manifest.json` SHA-256 verification.
