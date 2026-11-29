# P08 — Architecture Decision Register

| ADR | Decision | Rationale / evidence | Rejected alternative | Status / reconsideration condition |
|---|---|---|---|---|
| ADR-001 | Use staged G-Lite, not a monolithic full graph | P07 says add layers only by ablation; A+E+F is a valid fallback | Build all graph forms immediately | Decision; reconsider only with measured gain and compliance clarity |
| ADR-002 | First valid implementation is A+E+F | Explicit permitted maps + categorical fallback + scheduler | Wait for full AST/name graph | Decision; rollback target |
| ADR-003 | Baseline coverage/import/fixture maps are permitted core | Official page explicitly names them | Patch-labelled answer cache | Verified rule; never cross boundary |
| ADR-004 | AST/symbol/name metadata is an opt-in gate | Official language does not settle every extended static artifact | Assume all baseline-derived artifacts permitted | Unresolved; obtain organizer response or ship backup only |
| ADR-005 | Do not ship per-test dynamic accessed-name traces absent approval | May exceed clear permission for coverage maps | Treat all traces as generic coverage | Unresolved; ask organizer |
| ADR-006 | Combine positive candidate evidence by union (D1) | Independent evidence should add candidates; silence is not proof of no impact | Intersect maps or prune a positive hit (D2) | Decision; D2 stays shadow-only until held-out proof |
| ADR-007 | Use categorical monotone widening, not uncalibrated probabilities | No validated probability model; false negative carries 300s per commit | Arbitrary confidence thresholds | Decision; change only with calibration evidence |
| ADR-008 | Parser/metadata failure widens to all tests | Unknown scope cannot safely produce a narrow set | Empty or partial candidate set | Decision; use all valid tests if inventory is sound |
| ADR-009 | No-candidate result is not automatically no-tests | Absence of map edge is not proof of no failure; comment-only patches not guaranteed harmless | `workers: []` on empty candidates | Decision; empty only with justified proof rule |
| ADR-010 | Separate selection from worker assignment | Selection governs miss risk; scheduler optimizes fixed-set cost | Opaque combined heuristic | Decision |
| ADR-011 | Workers are virtual assignments; do not spawn test workers | Scorer uses worker lists; actual process CPU is added separately | Launch pytest workers at runtime | Verified from SCORING.md |
| ADR-012 | Sweep k=1..min(8,n), deterministic LPT per k | Fixed-charge objective `B_k/1000+2k`; max workers is a cap | Always use eight workers | Decision |
| ADR-013 | Store path-based maps; bind test numbers from runtime tests.json | Avoid hard-coded list-index dependency | Hard-coded test-number map | Decision; verify tests.json locally |
| ADR-014 | Version and hash all metadata | Prevent stale source/test map mismatch | Trust file names only | Decision |
| ADR-015 | Single-process deterministic runtime by default | 2 CPU cap and CPU score; virtual workers need no processes | Runtime multiprocessing for simulated workers | Decision; revisit only with measured CPU benefit |
| ADR-016 | One coding harness and one source of truth | Multiple orchestrators multiply state/permission/merge conflicts | Four competing orchestrators | Decision from P06 |
| ADR-017 | Git + task file/SQLite or JSONL as development control plane | Lightweight, inspectable and local-first | New generalized agent platform | Decision; choose simplest available existing IDE/harness |
| ADR-018 | M4 Pro for development; amd64 runner for performance authority | ARM/QEMU timings are not representative | Treat local emulation as final performance | Decision |
| ADR-019 | Independent output validator | Prevent selector errors becoming rejected output | Trust serializer alone | Decision |
| ADR-020 | Keep answer labels only in local evaluator | Ground truth is for local scoring, not runtime product | Runtime lookup of sample answers | Verified fairness boundary |

A1 owns integration and ADR maintenance. A7 performs independent compliance and output review. Any compliance-sensitive expansion needs explicit approval before entering the product image.
