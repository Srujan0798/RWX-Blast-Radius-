# Final P07 Recommendation

- **Primary Architecture:** **Hybrid 2** (Test-Body Coverage + Clean-Room NameRTS + 4-Tier Uncertainty Guard + $k^*$ LPT+1-Swap).
- **Backup Architecture:** **Hybrid 1** (Test-Body Coverage + Import/Fixture Closure + 4-Tier Uncertainty Guard + $k^*$ LPT+1-Swap) if `EXP-02` already breaks `155 s` cleanly.
- **Ready for P08:** Architecture & integration design will lock the exact Phase 2 build scripts, module interfaces, and `make sample` harness.
