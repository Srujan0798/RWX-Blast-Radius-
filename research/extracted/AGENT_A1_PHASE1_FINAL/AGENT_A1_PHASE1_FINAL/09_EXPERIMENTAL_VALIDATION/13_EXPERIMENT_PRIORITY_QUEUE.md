# Experiment Priority Queue (`P0`–`P3`)

P2/P3 optimizations **must never** delay P0 correctness:

- **P0 — Immediately Essential:** `EXP-A01` (Baseline `1,614.1 s` reproduction & `SCORING.md` parity), Stage B (`B-IN-*`, `B-MD-*`, `B-OUT-*` contract tests), `missed_commit == 0` verifier, Gate 1 (`linux/amd64` 0-network RO container compliance).
- **P1 — High-Value:** `EXP-E05` (Hybrid 1) vs `EXP-E06` (Hybrid 2), `EXP-G01..G08` (Worker $k^*$ LPT+1-Swap), Stage H (`cpu_s` & RSS profiling in `linux/amd64`), Stage D/K safety & adversarial fallback (`M7`), Stage I generalization holdouts.
- **P2 — Optimization:** `EXP-F08` (NameRTS context pruning & `N=500` tuning), `EXP-F11` (bitset compression/caching), `M2` streaming parser speedups, fine-grained symbol span tuning.
- **P3 — Optional (Deferred unless P0–P2 complete with >6h margin):** Advanced learned prioritization or automated hyperparameter search.
