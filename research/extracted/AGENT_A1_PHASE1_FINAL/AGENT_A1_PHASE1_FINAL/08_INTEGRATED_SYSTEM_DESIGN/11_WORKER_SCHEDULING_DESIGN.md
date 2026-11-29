# Worker Scheduling Architecture (`M8`)

## 1. Objective Alignment
From `VERIFIED` RWX scoring (`blast-radius-1`):
$$S(k) = \max_{w \in [1..k]} L_w + 2 \cdot k + \text{cpu\_s}(k)$$
Adding a worker saves makespan only if $\Delta L_{\max} > 2.0\text{ s} + \Delta \text{cpu\_s}$. Therefore, **maximum parallelism ($k=8$) is NOT always optimal** (`VERIFIED`).

## 2. Method Comparison
| Method | Makespan Quality | CPU Cost | Complexity | Decision |
| --- | --- | --- | --- | --- |
| Round-Robin | Poor (ignores durations) | Negligible | `O(n)` | `REJECTED` |
| Fixed `k=3` or `k=8` | Suboptimal for small/skewed sets | Low | `O(n log n)` | `REJECTED` |
| **Graham LPT + 1-Swap over $k^* \in [1..8]$** | Near-optimal ([Graham 1969](https://epubs.siam.org/doi/10.1137/0117039) `4/3 - 1/3k` bound + local swap) | `< 2 ms/commit` | `O(k_max * n log n)` | **`ARCHITECTURAL DECISION`** |
| Exact MILP / DP | Optimal | High CPU (`cpu_s` penalty) | Exponential / solver dep | `REJECTED` |

## 3. Algorithm
1. If `len(selected_tests) == 0`: return `workers = []` (`0` worker overhead).
2. Sort selected tests descending by recorded duration $d_i$ from `tests.json` (fallback: median duration if missing).
3. For each $k \in [1 .. \min(8, |T|)]$:
   - Run min-heap LPT assignment.
   - Run up to `50` bounded 1-Swap / move iterations between the heaviest worker and lightest worker if it strictly reduces $L_{\max}$.
   - Evaluate $J(k) = L_{\max}(k) + 2.0 \cdot k$.
4. Pick $k^* = \arg\min_k J(k)$ (breaking ties toward smaller $k$ to save worker startup `cpu_s`).
