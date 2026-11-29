# Primary vs. Backup Architecture Challenge

## 1. Ten Brutal Questions
1. **Is Hybrid 2 unnecessarily complex?** **Yes, for initial bootstrap.** With `~26h` left, building clean-room NameRTS + `sure-attr` pruning before validating Hybrid 1 risks schedule overrun.
2. **Can a simpler system (Hybrid 1) score better?** **Potentially yes** if `EXP-02` already achieves `< 155 s` with `0` misses and lower `cpu_s`.
3. **Does NameRTS actually reduce test execution safely?** **Unproven** on `sqlglot`; [NameRTS](https://arxiv.org/html/2605.25356v1) had `0.4%` commit misses (`+300 s` hazard).
4. **Is `M7` sufficiently conservative?** **Not yet**—must fix enclosing-function coverage, `SharedVariable` exemption, and `getattr` detection.
5. **Is NameRTS worth the work?** Only if `EXP-03` proves `0` misses AND `>= 3.0 s` net score gain over Hybrid 1.
6. **Is a 6-graph framework justified?** **No**—simplify to 3 flat bitset/CSR indexes (`cov`, `import`, `name`).
7. **Is a combined graph better than separate indexes?** **No**—separate bitset indexes combined via `|` are simpler and faster.
8. **Is $k^*$ LPT+1-Swap worthwhile?** $k^*$ LPT is **essential** (`2.0 s/worker` penalty); 1-Swap is optional (`EXP-F10`).
9. **Does it fit the deadline?** **Hybrid 1** fits comfortably; **Hybrid 2** fits only if `T03`/`T04` finish in `<= 4h`.
10. **Could a simpler competitor beat us?** **Yes**—a clean Coverage + Import + LPT team with `0` misses beats a complex NameRTS team with `1` miss (`+300 s`).

## 2. Formal Recommendation: **MODIFY & SIMPLIFY PRIMARY**
- **Shippable Baseline First:** Build **Hybrid 1** (`Test-Body + Enclosing-Function Coverage + Import/Fixture Closure + Hardened M7 Guard + k* LPT`) first.
- **Modified Hybrid 2:** Remove `sure-attr` pruning and `SharedVariable` `N=500` pruning; promote to submission **only** if `EXP-03` passes `0` misses and `>= 3.0 s` improvement.
