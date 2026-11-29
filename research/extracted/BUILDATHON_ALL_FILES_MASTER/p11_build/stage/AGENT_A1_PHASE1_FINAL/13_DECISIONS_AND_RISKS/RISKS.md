# RISK REGISTER (P11 LAYER)

The authoritative original risk ledger (R-001..R-043) is preserved at
`01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/06_RISK_REGISTER/RISKS.md`. This layer summarizes the
residual risk posture with kit-verified anchors.

## Verified limits vs proposed budgets

| Kind | Item | Value | Class |
| --- | --- | --- | --- |
| Verified limit | repo size | ≤ 20 MB (no submodules/LFS) | [V kit] |
| Verified limit | workers / overhead / miss penalty | ≤8 non-empty; 2 s each; 300 s/commit | [V kit] |
| Verified limit | run resources | 2 CPU; 4 GB; ≤256 pids; read-only disk; /tmp 64 MB; stdout ≤ 2 MB | [V kit] |
| Verified limit | wall-clock | 3 min batch practice; 4.5 min final (~1.5× commits) | [V kit] |
| Verified limit | build | 10 min; 4 cores; 8 GB; whitelisted registries; final rebuilds images | [V kit] |
| Verified anchor | suite / floor | 103.047 s suite; select-all best-W 36.817 s/commit | [KIT] |
| Proposed budget | runtime CPU | ≤ ~2 s per run until E0 calibrates | [H] |
| Proposed budget | metadata store | ≤ ~12 MB of the 20 MB repo | [H] |
| Proposed budget | scheduler CPU | < 5 ms/commit (COR-02) | [H, kit-informed] |
| Proposed budget | escalation (select-all) rate | ≈ 0 on known kinds; unlimited on unknown paths by design | [H] |

## Risks

| ID | Risk | L×I | Mitigation | Owner | Status |
| --- | --- | --- | --- | --- | --- |
| R01 | Silent miss on a failing test (−300 s) | 3×5 | safety wall; ladder; hedging; G3 zero-miss; corpus replay E-35/E-49 | A4 | managed |
| R02 | Overfit 30 sample kinds → finals collapse | 3×5 | leave-one-kind-out; GS-01..16 harness; structural superset laws (LG-1/2/3); no outcome prediction | A7 | managed |
| R03 | Replica drift vs score.py | 2×5 | bit-match gate; re-diff on every rule change; server parity documented by RWX | A6 | managed |
| R04 | Metadata > 20 MB | 2×4 | size gates; compact encodings; COR-08 drop-ladder | A3 | managed |
| R05 | Runtime CPU over budget | 3×3 | THRIFT; E-79 attribution; single process | A5 | managed |
| R06 | `missing_commit` voids run (fail-safe keyed on parsed commits) | 2×5 | COR-05 directory enumeration; emitter asserts count | A6 | RESOLVED (design) |
| R07 | `unknown_test` voids run (final tests.json renumbers) | 2×5 | COR-06 ID-keying + live join + number validation | A3/A6 | RESOLVED (design); OQ-1 verifies |
| R08 | stdout > 2 MB | 1×5 | emitter asserts size before finishing | A6 | managed |
| R09 | Wall-clock breach (3 min batch) | 2×4 | per-commit budgets (~10 ms avg); no runtime traversal; E-79 | A5 | managed |
| R10 | Patch edge cases crash parser | 2×4 | tolerant parser + safe plan (COR-05 path); fuzz E7 | A2 | managed |
| R11 | Name-graph precision harms (shadowing/aliases) | 3×3 | COR-01 scoping; module-tier default; earn-in gates | A4 | managed |
| R12 | Calendar miss (cutoff Sun 4:00 PM UTC) | 2×5 | submit SENTINEL+PIVOT early (G2); freeze schedule; earlier-wins-ties | A1 | managed |
| R13 | Compliance slip (license/legality/UQ-23) | 2×4 | checklist; COR-08 drop-ladder; legality screen; "top entries are read" posture | A7 | managed |
| R14 | Nondeterminism across 3 runs | 1×3 | single-process deterministic runtime; variance audit | A5 | managed |
| R15 | Session knowledge loss | 3×3 | same-session register updates; append-only original dossier | all | standing rule |
| R16 | Build-time flakiness leaks into maps | 2×3 | deterministic map generation; completeness assertions; rebuild diff test | A3 | managed |
| R17 | Board CPU accounting differs from local | 2×3 | OQ-3: first submission calibration; conservative CPU budget | A5 | open until first submission |

## Operational risks (development side)

- Docker amd64 emulation on Apple Silicon: timings differ — always `--platform linux/amd64`
  [documented]; treat emulated CPU numbers as indicative.
- Cloud/model availability for councils: dev-time only; degrade to single-model review (COR-10).
