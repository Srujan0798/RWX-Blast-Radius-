# Empirical Evidence Matrix

| Method / paper | Evaluation setting | Paper-reported result | What it supports | What it does not prove for RWX |
|---|---|---|---|---|
| NameRTS (2026) | 500 commits, 10 Python/pytest projects | 69.90% test-file skip; 45.59% end-to-end time reduction; 99.6% affected-test safety; two unsafe commits described | Fine-grained name graph can outperform coarse file dependency in those projects | Zero missed failing RWX test IDs; sqlglot score; final unseen-change safety |
| Ekstazi (2015) | 615 revisions, 32 Java/JUnit projects, ~5M LOC | Paper reports ~32% average end-to-end time reduction | Dynamic dependency tracking can be practical at scale | Python import behavior or RWX runtime gains |
| EkstaP comparison inside NameRTS | Python comparison benchmark | 100% safety in that dataset but 7.42% test-file skip and 3.10% E2E time reduction | File-level import dependency may be conservative but broad | General 100% safety guarantee |
| PyCG (2021) | Python micro/macro benchmarks | ~99.2% precision, ~69.9% recall | Useful assignment-based call graph extraction | Complete dependency graph or safe RTS in sqlglot |
| DynaPyt (2022) | 9 Python projects, 1,268,545 LOC | 1.2x–16x runtime overhead; faster than built-in tracing in its comparisons | Dynamic instrumentation can expose runtime behavior | Fit with RWX's 3-minute / 2-CPU runtime or artifact permission |
| Python coverage RTS (2021) | Three projects with mutation-style evaluation | Study reports miss ranges differing by file vs line granularity (0–2% vs 16–24%, as recorded from the accessible abstract) | Coverage granularity can affect selection accuracy | General miss rate on sqlglot or actual RWX failures |
| JcgEks (2024) | Java RTS study | Hybrid file and method dependency approach; results in study-specific projects | Combining coarse dynamic and fine static relations is a meaningful design pattern | Direct portability of Java call graph to Python |
| ISSTA LRTS TCP (2024) | 21,255 builds / 57,437 runs / 10 projects | 59 TCP methods; faster recently failing tests performed especially well | Prioritization for long-running CI feedback | Reduced test-selection score in RWX |

## Evidence interpretation

All numbers above are original-paper/abstract figures, not independent reproductions by this agent. Datasets, languages, test frameworks, metrics and ground truth differ. They are evidence to formulate hypotheses, not values to insert into the RWX score forecast.

## Main transfer conclusion

NameRTS is most directly relevant; coverage and imports are allowable foundational evidence; file-level dynamic dependency has a safe but potentially low-selectivity baseline; PyCG can supplement but not replace conservative dependency handling; dynamic instrumentation is expensive; prioritization is low relevance unless the official scorer demonstrates order sensitivity.
