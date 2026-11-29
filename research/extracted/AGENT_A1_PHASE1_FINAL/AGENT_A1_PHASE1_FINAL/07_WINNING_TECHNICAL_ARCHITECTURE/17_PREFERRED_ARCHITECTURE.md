# Preferred Architecture — Arch G (Incremental Hybrid Intelligence)

- **Selection:** **Arch G** (`eb11aec` Test-Body Coverage + NameRTS Bytecode/AST Graph + Fixture/Import Closure + 4-Tier Uncertainty Guard + $k^*$ LPT+1-Swap Packer).
- **Strongest Counterargument:** Complexity budget (~27h left) — if `EXP-02` (Coverage + Import + LPT) already hits `< 155 s` with `0` misses, adding full NameRTS `dis.hasname` critical-function pruning could add implementation risk for `< 15 s` gain.
- **Reconsideration Trigger:** If `EXP-02` achieves `< 155 s` and `EXP-03` introduces *any* miss or exceeds `2.0 s` selector CPU, revert to `Arch D + Arch F` (Test-Body Coverage + AST Diff + `k*` LPT) + `Arch E` guards.
