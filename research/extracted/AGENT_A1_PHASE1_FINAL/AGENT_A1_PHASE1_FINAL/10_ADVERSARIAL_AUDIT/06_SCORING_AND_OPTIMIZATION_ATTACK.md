# Adversarial Attack E — Scoring & Mathematical Optimization

Official formula (`VERIFIED`): $\text{Score} = L_{\max}(k) + 2k + 300 \cdot \text{missed\_commit} + \text{cpu\_s}$.

## Scenarios Where "Optimization" Worsens Official Score
1. **Aggressive Pruning (`missed_commit` trap):** Cutting `20 s` of `L_max` while introducing a `5%` risk of 1 missed commit has expected cost `+15.0 s` (`0.05 * 300`) — and worst-case `+280.0 s`!
2. **Over-Parallelization (`k=8` on small sets):** If 4 selected tests take `[10s, 2s, 2s, 1s]`, `k=2` gives `10 + 4 = 14 s`, whereas `k=8` (capped at `k=4`) gives `10 + 8 = 18 s` (`+4.0 s` worse).
3. **CPU-Heavy Runtime Analysis (`cpu_s` trap):** If `M4`/`M5` spends `3.0 s` of `cpu_s` doing multi-hop AST/graph parsing to save `1.5 s` of `L_max`, total score increases by `+1.5 s`!
4. **Stale/Wrong Durations in `M8`:** If `tests.json` durations are noisy or missing, LPT+1-Swap optimizes against inaccurate weights; 1-Swap adds CPU with diminishing returns (`<0.1 s` gain).
