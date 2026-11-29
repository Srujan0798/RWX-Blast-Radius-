# Phase 2 Integration Blueprint

1. **Bootstrap (`0–1h`):** Download `blast-radius-sample.tar.gz`, `SCORING.md`, and `rules.md` locally on M4 Pro; run `make sample` starter baseline (`1614.1 s` check); resolve all items in `20_UNRESOLVED_ENGINEERING_DECISIONS.md`.
2. **Core Implementation (`1–6h`):** Execute `T02`–`T11` across parallel worktrees (`A2`, `A3`, `A4`, `A5`) under `A1` contract enforcement.
3. **Ablation & Falsification (`6–9h`):**
   - `EXP-01`: Starter baseline (`1614.1 s`) vs Tier-3 File/Import + $k^*$ LPT.
   - `EXP-02`: **Hybrid 1** (Test-Body Coverage + Import/Fixture + Guard + $k^*$ LPT).
   - `EXP-03`: **Hybrid 2** (Hybrid 1 + Clean-room NameRTS).
   - `EXP-04`: $k^*$ LPT+1-Swap worker sweep calibration.
   - `EXP-05`: Adversarial unseen-edit stress test (comments, renames, `conftest.py`, dynamic imports).
4. **Docker Parity & Submission (`9h+` before `2026-11-22T21:30+05:30`):** Build `--platform linux/amd64` container, verify `< 20 MB` repo, 0-network, RO disk, `64 MB /tmp`, and submit within the `1 sub/hr` limit.
