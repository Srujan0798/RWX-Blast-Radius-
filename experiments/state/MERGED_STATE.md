# MERGED ENGINEERING STATE — Main Agent (continuing closed agent ses_dfe1c7455ffeZYwKfL8Zch86gS)

This file is the single handoff point after the local operator closes the earlier session.
It merges that session's work with the Main Agent's current work.

## 1. Captured artifacts (survive session deletion)

- Closed agent full transcript (287 messages): `experiments/agents/handoff/closed-agent-session-ses_dfe1c7455ffeZYwKfL8Zch86gS.json` (SHA-256 `85e75d2f...64d90`).
- Closed agent handoff: `HANDOFF.md` (SHA-256 `16112f74...1a8c9`).
- Best verified release: `release/RWX_BLAST_RADIUS_FINAL.zip` (SHA-256 `6d585c41...368a`), clean-extract verified at **148.283 s, 0 sample misses**, output sha `0754d51d...62e6fc32`.

## 2. Authoritative state from closed agent

- Best verified candidate: **v22** = agent3-granularity selector + v19 union map. 148.283 s, 0 misses, 95/95 tests.
- Corrected oracle optimum on sample: **94.351 s** (earlier 118.351 s retracted). Public best ~100.9 s.
- Candidate register incl. 7 rejected candidates: see `HANDOFF.md` §3.
- **Open P0 defect M01**: v22 misses 2 tests on class-constant mutation of `sqlglot/dialects/postgres.py` (`INDEX_OFFSET 1->0`): #563 `test_array_offset`, #617 `test_presto` → 600 s penalty. Evidence: `experiments/agents/agent7/REDTEAM.md`.
- v23b (augment `dialect_tests` in place) fixed M01 but cost +11.9 s and failed 5 unit tests → REJECTED. Next experiment prescribed: separate `ast_dialect_tests` field.

## 3. Main Agent additions (this session)

- **Validated fast local scorer**: `build/local_score.py` and `build/local_run.py`. Reproduces Docker/score.py exactly: v19_exact 148.440 s, v22 148.283 s, output hash `0754d51d...` matches. Missing-input caveat: must pass `--source-root <pinned sqlglot>` or AST analysis is skipped.
- **Concurrent-writer problem confirmed**: root `src/` was rewritten repeatedly by another process mid-measurement (136.690 s / 5 failing tests at one point). All experiments now run from immutable isolated candidates. Root is NOT trusted until integration.
- **Rejected H2**: replacing lexical `dialect_tests` with dialect-own test files + contract suite MISSED 535z (#1434 `test_simplify`) — lexical set is load-bearing for correctness.
- **H4 candidate (in progress)**: `experiments/candidates/v24-m01-fix/` — adds `ast_dialect_tests` map field (AST-derived dialect-literal tests from v23 map) and selects it for structural dialect-module changes.
  - 95/95 unit tests OK; sample **153.002 s** (+4.719 s vs v22), 0 sample misses.
  - M01 fixed: selects both #563 and #617 (254 tests selected).
  - Independent A7 red-team (`experiments/agents/a7-h4/REDTEAM_H4.md`): v22 misses M01 #563/#617; v24 misses 0. All 6 other mutations identical (0 misses). Three new class-constant probes (clickhouse/presto/mysql) all fixed by v24. Verdict: H4 safer.

## 4. Decision rationale and integration (COMPLETED)

- H4 applied surgically to the *current root* (which had independently improved to 124.459 s with a type-index/equivalence mechanism) as candidate `experiments/candidates/v25-root-plus-h4/`.
- Certified by Docker harness: **129.178 s, 0 sample misses, 95/95 tests, 3 byte-identical seeds, clean amd64 build**, sha `5d999dd2…99ca4b`. A7 red-team confirmed M01 + 6 other mutations + 3 probes: 0 misses.
- Integrated into root byte-for-byte (selector `646ab11c…`, map `0c93aadf…`), release ZIP rebuilt and clean-extract verified: `release/RWX_BLAST_RADIUS_FINAL.zip` SHA-256 `b1a00b5fa9c7f5997f96cd0641e88c7ee10696a8ed56615d3247b30f85c6312d`. Ledgers B-025/E39 and HANDOFF.md updated.
- Net: v22 148.283 s (with 600 s penalty exposure on M01) → v25 **129.178 s with M01 fixed**.

## 5. Next actions (Main Agent)

1. Continue P12 A1–A7 cycle from the new verified v25 base. Highest-value experiments: (a) narrow AST dialect set safely while retaining #563/#617; (b) extend equivalence/type-index mechanism; (c) scheduler joint optimization. Use isolated candidate dirs only; never edit root during experiments.
2. Re-run red-team generalization after each accepted change; keep v25 ZIP as fallback until a new candidate passes all gates.

## 6. Reminders

- Never use `evaluation/sample/answers.json` in product code; evaluator/oracle only.
- No push/submission without owner authorization.
- No claim of first place, prize, or hidden-set performance.
