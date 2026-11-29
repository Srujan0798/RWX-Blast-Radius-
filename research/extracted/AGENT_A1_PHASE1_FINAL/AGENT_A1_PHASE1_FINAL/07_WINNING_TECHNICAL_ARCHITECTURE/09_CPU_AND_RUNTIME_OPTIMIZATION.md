# Architecture Family G — CPU & Runtime Optimization

- **Precomputation:** Build all `eb11aec` maps once, serialize as compact `zlib`-compressed JSON or `msgpack` (`< 5 MB`), commit to repo so Docker builds finish in seconds.
- **Bitset Propagation:** Represent `symbol -> test_bitset` as Python arbitrary-precision `int` bitmasks so set unions (`|`) and intersections (`&`) across 2,000+ tests run in `< 1 ms` per commit, keeping total batch CPU `< 0.5 s`.
