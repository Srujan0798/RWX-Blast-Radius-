# Architecture Family F — Score-Aware Worker Scheduling

- **Separate Optimization:** Given $S_c$, evaluate $k \in \{1..8\}$ using Graham LPT (descending $d_i$, min-load bin) + 1-swap refinement between busiest and lightest bins.
- **Decision Rule:** $k^* = \arg\min_{k \in 1..8} (\text{makespan}_k + 2.0 \cdot k)$; drop empty workers; emit `workers: []` if $S_c = \emptyset$.
- **Why Not Fixed $k=8$:** For total selected test time $T = 6\text{ s}$, $k=2$ costs `~7 s` vs `~16.75 s` for $k=8$.
