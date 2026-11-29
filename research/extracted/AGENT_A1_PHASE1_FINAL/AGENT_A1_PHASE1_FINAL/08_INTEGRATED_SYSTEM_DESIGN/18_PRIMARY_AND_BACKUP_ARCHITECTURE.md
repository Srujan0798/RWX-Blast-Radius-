# Primary & Backup Architecture Resolution

## 1. P07 Candidate Disposition
| P07 Candidate | Retained | Removed / Simplified | Added | Justification | Phase 2 Falsification Experiment |
| --- | --- | --- | --- | --- | --- |
| **Arch A (File/Import)** | Tier 3 fallback closure | Demoted from primary selector | Replaced by sub-file coverage | File-level alone leaves too much dead test time (`7.80/10`) | `EXP-01` (Baseline vs Import) |
| **Arch B (Static AST Only)** | `symbol_spans.json` | Removed as standalone selector | Replaced by Coverage + NameRTS | Unsafe on dynamic dispatch (`5/10` safety) | Rejected (`6.80/10`) |
| **Arch C (NameRTS Only)** | Clean-room `co_names` + `Visible[t]` | Removed standalone reliance | Combined with test-body coverage | Bytecode checksums skip comments (`RSK-009`) | `EXP-03` ablation |
| **Hybrid 1 (Cov + Import + Guard + LPT)** | Coverage, Import/Fixture, Guard, $k^*$ LPT | No NameRTS graph | **Backup Architecture** (`8.55/10`) | Simpler, faster to ship if `EXP-02 < 155 s` | `EXP-02` |
| **Hybrid 2 (Cov + NameRTS + Guard + LPT)** | All Hybrid 1 + Clean-room NameRTS | No NetworkX/SQLite | **Primary Architecture** (`8.85/10`) | Highest precision + zero-miss 4-Tier Guard | `EXP-03` vs `EXP-02` |

## 2. Switchover Policy
- **Default:** Build **Hybrid 2** (`T03` + `T04`).
- **Switch to Backup (Hybrid 1):** Triggered automatically if `EXP-02` already achieves `< 155 s` with `0` misses and `EXP-03` adds `< 3 s` gain or introduces any miss or build-time instability.
- *Disclaimer:* Neither architecture is benchmark-validated until Phase 2 `make sample` runs complete.
