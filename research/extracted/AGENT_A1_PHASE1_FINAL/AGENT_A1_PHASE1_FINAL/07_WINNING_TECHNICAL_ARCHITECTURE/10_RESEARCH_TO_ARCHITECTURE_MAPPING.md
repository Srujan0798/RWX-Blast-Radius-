# Research-to-Architecture Integration Mapping

| Paper / Method | Adaptation | What Is Simplified / Excluded | Phase 2 Validation |
| --- | --- | --- | --- |
| **NameRTS (2026)** | Clean-room MIT AST/`dis.hasname` graph at test-ID granularity | Exclude runtime `pytest-xdist` probes & Apache-2.0 code; precompute at build time | `EXP-03` |
| **Ekstazi (2015)** | Precomputed `eb11aec` import/fixture closure as safety floor | Exclude Java/JUnit bytecode assumptions | `EXP-02` |
| **Graham LPT (1969)** | Adaptive $k^* \in [1..8]$ LPT + 1-swap | Exclude multi-node/network scheduling | `EXP-04` |
| **Rothermel & Harrold (1997)** | Safe inclusiveness via Tier 3/4 conservative fallback | Exclude full CFG edge-level instrumentation at runtime | `EXP-05` |
