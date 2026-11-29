# Formalization of the RWX Optimization Problem (`VERIFIED FACT`)

Let $T = \{1, \dots, N\}$ be the numbered test inventory in `/data/tests.json`, with recorded duration $d(t)$ converted to integer milliseconds $d_{\text{ms}}(t)$. For each commit $c \in C$:
- Select a subset $S_c \subseteq T$ and partition $S_c$ into nonempty workers $W_c = \{w_1, \dots, w_k\}$ with $0 \le k \le 8$.
- Worker load: $L(w) = \sum_{t \in w} d_{\text{ms}}(t)$.
- Commit cost: $C(c) = \begin{cases} 0 & S_c = \emptyset \\ \max_{w \in W_c} L(w) + 2000 \cdot |W_c| + 300000 \cdot M_c & S_c \neq \emptyset \end{cases}$ where $M_c = \mathbb{I}[F_c \not\subseteq S_c]$ and $F_c$ is the true failing test set.
- Total run score: $\text{Score} = \text{round}_{0.1}\!\left(\frac{\sum_{c \in C} C(c) + \text{CPU}_{\text{ms}}}{1000}\right)$ (median of 3 runs; 5 idle runs for top 5+ finalists).

## Coupling Analysis (`TECHNICAL INFERENCE`)
1. **Selection ($S_c$) vs Assignment ($W_c, k$)**: Given $S_c$, partitioning into $k^* \in [1..8]$ workers is **strictly separable** and solved independently per commit!
2. **Selection ($S_c$) vs CPU Cost ($	ext{CPU}_{\text{ms}}$)**: Tightly coupled—heavy runtime analysis reduces $T(S_c)$ only if $\Delta T > \Delta \text{CPU}$. Precomputing `eb11aec` maps shifts analysis CPU to build time.
