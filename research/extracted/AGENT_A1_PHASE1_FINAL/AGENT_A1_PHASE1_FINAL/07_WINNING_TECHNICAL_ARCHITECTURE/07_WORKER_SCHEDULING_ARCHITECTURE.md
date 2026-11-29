# Architecture F — Score-Aware Worker Scheduling

- **Objective (`VERIFIED FACT`):** For selected test set $S$ with durations $d_i$ from `/data/tests.json`, minimize $\text{cost}(k) = \max_{w=1..k} \sum_{i \in w} d_i + 2.0 \cdot k$ over $k \in \{1..8\}$ (or `workers: []` if $S = \emptyset$).
- **Algorithm:**
  1. Sort $S$ descending by $d_i$ ([Graham LPT, 1969](https://epubs.siam.org/doi/10.1137/0117039), $O(|S| \log |S|)$).
  2. For each $k \in \{1..8\}$, run LPT greedy assignment to min-load worker, then apply bounded 1-swap / 2-swap makespan refinement between busiest and lightest workers.
  3. Select $k^* = \arg\min_k (\text{makespan}_k + 2k)$ and drop any empty worker.
- **CPU Cost:** `< 1 ms` per commit in Python (`TECHNICAL INFERENCE`).
