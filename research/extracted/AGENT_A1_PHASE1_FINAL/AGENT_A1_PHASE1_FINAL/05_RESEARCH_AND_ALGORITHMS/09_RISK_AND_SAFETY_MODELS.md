# Research Area G — Safety, Uncertainty & Miss-Penalty Economics

- **Expected Score Model:** $\mathbb{E}[\text{Cost}(S)] = T(S) + 2|W(S)| + 300 \cdot P(\text{miss} \mid S)$. Whenever $P(\text{miss} \mid \text{omit } t) > \frac{\text{marginal\_time}(t)}{300}$, including $t$ strictly reduces expected score! For a `0.3 s` test, even a **`0.1%` miss probability** justifies running it.
- **Uncertainty-Aware Fallback Rules:** Expand selection conservatively whenever a patch modifies: (a) `__init__.py` or `conftest.py`, (b) registry decorators / metaclasses, (c) top-level module statements, or (d) comments/docstrings in files inspected by source-reading tests.
