# Experimental Decision & Rejection Rules

1. **Zero-Miss Veto:** Any architecture or optimization with `MISSED_TEST_COUNT > 0` on any practice or holdout commit is **immediately rejected or gated behind Tier 3/4 escalation**.
2. **Primary vs. Backup Switchover:**
   - Adopt **Hybrid 2** (`EXP-E06`) iff `MISSED_TEST_COUNT == 0` AND `OFFICIAL_SCORE(Hybrid 2) <= OFFICIAL_SCORE(Hybrid 1) - 3.0 s` AND Layer A build `< 8m`.
   - Otherwise switch to **Hybrid 1** (`EXP-E05`) as the lower-risk submission.
3. **Ablation Pruning Rule:** Remove any component in `EXP-F01..F12` whose removal improves or changes `OFFICIAL_SCORE` by `< 0.5 s` without increasing `MISSED_TEST_COUNT`.
4. **Worker Count Rule:** Use dynamic $k^* \in [1..8]$ LPT+1-Swap (`EXP-G08`) unless fixed `k` ties within `0.2 s` with lower `cpu_s`.
