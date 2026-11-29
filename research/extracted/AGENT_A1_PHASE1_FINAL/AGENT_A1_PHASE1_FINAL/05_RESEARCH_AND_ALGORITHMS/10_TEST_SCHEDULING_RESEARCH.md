# Research Area H — Test Scheduling & Parallel Optimization (`BIB-08`)

- **Problem:** Identical parallel machines $m \in [1..8]$ with linear machine activation cost $2.0\text{ s}$ per active worker: $\min_{k \in 1..8} (\text{makespan}_k + 2k)$.
- **[Graham LPT (1969)](https://epubs.siam.org/doi/10.1137/0117039):** Sort selected tests descending by `tests.json` duration and assign each to the least-loaded worker. Runs in $O(n \log n)$ with worst-case bound $4/3 - 1/(3m)$ (and typically $<1\%$ from optimal when refined by 1-swap/2-swap local search!).
- **Key Insight:** Never fix $k = 8$; evaluate $k = 1..8$ per commit and pick $k^*$ minimizing `makespan_k + 2*k`.
