# Phase 2 Experiment Queue (Objective Pass/Fail Gates)

1. **EXP-01 (Baseline & `tests.json` Audit):** Unpack `blast-radius-sample.tar.gz`, run `make sample` (`1614.1 s`), inspect test count & duration distribution. *Pass:* Reproduces `1614.1 s`.
2. **EXP-02 (Coverage + Import Map Floor):** Build `eb11aec` per-test `coverage.py` + import map; run selector on 30 samples. *Pass:* `0` missed commits, `< 220 s` simulated CI.
3. **EXP-03 (NameRTS Symbol Graph):** Add clean-room AST/bytecode symbol propagation + context pruning (`non-attr`/`sure-attr`). *Pass:* `0` missed commits, `< 160 s` simulated CI.
4. **EXP-04 ($k^*$ LPT + Local Swap):** Add optimal worker count $k^* \in [1..8]$ packing. *Pass:* `0` misses, `< 145 s` simulated CI.
5. **EXP-05 (Adversarial Unseen Suite):** Test 30+ synthetic patches (comments, decorators, `__init__.py`, dialect registries). *Pass:* `0` misses across all synthetic traps.
