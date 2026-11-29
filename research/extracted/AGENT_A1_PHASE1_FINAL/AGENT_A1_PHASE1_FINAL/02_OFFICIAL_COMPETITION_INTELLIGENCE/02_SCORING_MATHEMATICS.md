# Scoring Mathematics (`SRC-02` + Protocol Spec)

## Mathematical Formulation (`VERIFIED FACT` / `UNRESOLVED` for rounding edge)
For a batch of commits $C$:
$$S_{\text{run}} = \left(\sum_{c \in C} \left[ \max_{w \in W_c} \left(\sum_{t \in w} d_{\text{ms}}(t)\right) + 2000 \cdot |W_c| + 300000 \cdot M_c \right]\right) + \text{CPU}_{\text{ms}}$$
divided by $1000$ to yield seconds, taking the **median (middle) of 3 runs**, rounded to `0.1 s` (top 5+ finalists rescored with median of 5 idle runs).

### Variable Definitions
- $W_c$: Set of nonempty workers for commit $c$, with $0 \le |W_c| \le 8$. Empty inner lists are dropped (`workers: []` gives $|W_c| = 0$, cost `0`).
- $d_{\text{ms}}(t)$: Recorded duration of test $t$ from `/data/tests.json` converted to integer milliseconds (`UNRESOLVED`: exact rounding mode—nearest vs floor/ceil—inside inaccessible `SCORING.md`).
- $M_c \in \{0, 1\}$: `1` if any test that fails on commit $c$ is omitted from $\bigcup_{w \in W_c} w$; `0` otherwise.
- $\text{CPU}_{\text{ms}}$: Total CPU time consumed by all container processes (including running `sqlglot` tests at runtime if invoked).

### Engineering Consequences (`INFERENCE`)
1. **Worker-Count Trade-off:** Adding an extra worker saves time only if it reduces $\max_w \text{load}(w)$ by **more than 2.0 seconds**. Using 8 workers on a commit whose total selected test time is `< 4 s` wastes up to `14 s` in worker overhead!
2. **Miss Penalty Dominance:** At `300 s` per miss, a single missed commit doubles the entire batch score of a `150 s` leader.
3. **CPU vs Test-Time Trade-off:** Running `pytest` dynamically at runtime is charged to $\text{CPU}_{\text{ms}}$; precomputed static maps (`<1 s` CPU) dominate runtime test probing unless probing resolves a >2 s ambiguity.
