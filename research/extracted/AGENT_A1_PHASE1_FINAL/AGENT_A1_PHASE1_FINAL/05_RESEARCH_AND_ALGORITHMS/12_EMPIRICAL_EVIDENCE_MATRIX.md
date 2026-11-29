# Research Area J — Empirical Evidence & Threats to Validity

| Study | Language & Scale | Reported Metric | Threat to Validity for RWX |
| --- | --- | --- | --- |
| **NameRTS (2026)** | Python, 10 repos (12k–426k LoC), 500 commits | `69.90%` skip, `45.59%` time cut, `99.6%` safe | Ground truth at test-file level; `0.4%` miss rate would cost `300 s` per miss in RWX |
| **Ekstazi (2015)** | Java/JUnit | High safety, strong reduction | Does not transfer directly to Python due to eager `__init__.py` imports |
| **Meta PTS (2019)** | Monorepo ML | `2x` infra cut, `>99.9%` change recall | Requires massive historical failure dataset (prohibited/absent in RWX) |
| **ISSTA TCP (2024)** | Java/Apache (`LRTS`) | `APFDc` ordering gains | Wrong objective function (ordering vs selection + bin-packing) |
