# Phase 2 Minimal Experiment Queue

1. **EXP-01 (Baseline Reproduction):** Official `make sample` on `linux/amd64` -> Pass: exact `1614.1 s`, `0` misses.
2. **EXP-02 (Hybrid 1 Safety Floor):** Test-body `coverage.py` + import/fixture closure + $k^*$ LPT -> Pass: `0` misses, `< 200 s`.
3. **EXP-03 (Hybrid 2 NameRTS Integration):** Add NameRTS bitset propagation -> Pass: `0` misses, `< 150 s`, selector CPU `< 1.0 s`.
4. **EXP-04 (Worker Scheduling Ablation):** Compare $k^*$ LPT+1-swap vs fixed $k=3, 8$ -> Pass: lower simulated CI seconds, `< 5 ms/commit`.
5. **EXP-05 (Unseen-Change Adversarial Stress Test):** 30+ synthetic patches (comments, decorators, `__init__.py`, dialect registries) -> Pass: `0` misses.
