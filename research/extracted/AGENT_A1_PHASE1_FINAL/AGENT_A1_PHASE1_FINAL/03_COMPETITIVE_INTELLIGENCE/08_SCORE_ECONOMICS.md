# Score Economics (`SRC-02`)

1. **Optimal Worker Count $k^*$:** Each added worker costs `2.0 s`. For a commit whose selected tests total $T$ seconds, $k$ workers yield $\approx T/k + 2k$. Minimizing over $k$: $k^* \approx \sqrt{T/2}$. Thus for $T = 8\text{ s}$, $k^* = 2$ (`8 s`), whereas $k = 8$ costs `17 s` (`+9 s` wasted!).
2. **Miss Asymmetry:** Saving `10 s` across 30 commits saves `10 s`; missing **1** commit adds **`+300.0 s`**. Expected value strongly favors conservative inclusion on uncertain edges.
3. **CPU Budget:** Selector CPU time adds `1:1` to the final score. A sub-second Python/Rust selector adds `< 1.0 s` vs `10–30 s` for heavy AST/pytest probing.
