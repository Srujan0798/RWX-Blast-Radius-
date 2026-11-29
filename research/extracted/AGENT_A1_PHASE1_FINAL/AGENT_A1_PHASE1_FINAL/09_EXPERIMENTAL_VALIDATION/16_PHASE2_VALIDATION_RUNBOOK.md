# Phase 2 Local Validation Runbook

1. **Step 1 (Bootstrap & Baseline):** Fetch `blast-radius-sample.tar.gz` and `SCORING.md` on M4 Pro; run `EXP-A01` (`make sample`) inside `--platform linux/amd64` Docker; verify `1,614.1 s` and lock `tests.json` schema.
2. **Step 2 (P0 Contract & Adversarial Suite):** Run `pytest tests/` covering Stage B (`B-IN/MD/OUT`) and Stage K (`ADV-01..20`); require `100%` pass before scoring any selector.
3. **Step 3 (P1 Architecture & Scheduling Runs):** Execute `EXP-E01..E06` and `EXP-G01..G08` 3x each in `linux/amd64`; log every run into `14_BENCHMARK_LEDGER_SCHEMA.csv`.
4. **Step 4 (Ablation & Generalization):** Run `EXP-F01..F12` and Stage I LOCO/offline `eb11aec` mutation tests; apply `15_EXPERIMENTAL_DECISION_RULES.md` to lock **Hybrid 2** or **Hybrid 1**.
5. **Step 5 (Gates 1–7 & Submission):** Verify repo `< 20 MB`, MIT `LICENSE`, `EXP-J01` 5x determinism, and submit (`<= 1 sub/hr`) before `2026-11-22T21:30+05:30`.
