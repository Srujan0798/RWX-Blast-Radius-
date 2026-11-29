# 14 — Compliance and Security
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

## 1. Official rules → design element → check
| # | Official text (verbatim, source) | Design element | Automated check |
| --- | --- | --- | --- |
| C1 | "No answers worked out ahead of time and looked up by patch: no table from a patch, or from a kind of edit, to the tests it breaks. Maps built from the pinned commit (coverage, imports, fixtures) are allowed. Top entries are read." (README S-186; track page S-174) | All artifacts are keyed by path, qualname, name, line or test id (04 §3). `RegionKind` selects which map to query and never maps to tests itself. There is no runtime cache keyed by patch (08 §4). | X-14 schema audit; A2 review at G1/G3; the README of the submission explains the method (top entries are read) |
| C2 | "Your build may download only from public package registries: PyPI, npm, Docker Hub, GitHub releases at a fixed tag, and sqlglot's own repository at the pinned commit. Nothing from an address your team controls." (S-186) | Docker Hub base digest; sqlglot clone at eb11aec; no other download (primary). XC variant: PyPI `requirements.lock`. | Dockerfile lint in CI (grep of URLs against an allowlist) |
| C3 | "Your repository may hold 20 MB. Git submodules and Git LFS files are not fetched" (S-186) | committed maps ≤ 5 MB; no LFS or submodules | CI size check |
| C4 | "Submit your own team's repository. A submission with the same repository, commit or archive as another team's is disqualified" (S-186); no code sharing between teams | own code; NameRTS/testmon ideas re-implemented, not vendored (D-26) | licence/provenance note in README |
| C5 | "Logs go to stderr. Any line on stdout that is not an answer rejects the run." (S-186) | M0 owns stdout; `guard.diag` → stderr | X-10 stdout check |
| C6 | "stdout may hold 2 MB. More rejects the run." (S-186) | ≤ 0.7 MB worst case (12 §3) | X-10 at 90 commits |
| C7 | "Files your program needs must be readable by `nobody`." (S-186) | `chmod -R a+rX /app` in the Dockerfile | K18 runs as `--user 65534:65534` |
| C8 | "The disk is read-only. `/tmp` holds 64 MB" (S-186) | the primary writes nothing; `-B` | K18 under `--read-only` |
| C9 | "running sqlglot's tests while you decide is allowed and charged" (S-174) | primary: no execution; XC variant gated (D-43) | — |
| C10 | "A change that only adds a comment is not promised to be harmless." (S-174) | T1 conditions 1–5 (09 §3) | X-06 |
| C11 | SCORING.md output rules (S-173) | M9 + M10 `check_line` | every reject code has a negative test (07 M9) |
| C12 | Base image note: "its Python and SQLite decide which sqlglot tests run, so keep it if your image runs them" (S-187) | same digest as the kit | Dockerfile diff check |
| C13 | Kit boundary from P02: "Do not … Execute the competition starter archive" (P02 rule) | the kit is read as data. `tools/ref_scorer.py` re-implements SCORING.md (D-07). Phase 2 may run `make sample` only once A1 lifts the P02 boundary for Phase 2 — recorded as UE-16, not assumed. | — |

## 2. Product/dev boundary (V2 + P06 rules)
- **Ships:** `Dockerfile`, `selector/` (stdlib Python), `maps/`, `README.md`, `LICENSE` (MIT, per the Buildathon licence requirement S-001), `COMPLIANCE.md` and `EXPORT.json` (provenance).
- **Never ships:**
  - `.claude/`, `ops/`, `reviews/`, `corpus/`, `eval/`, `bench/`, `build/`;
  - agent prompts, skills and hooks;
  - model SDKs, Graphify, coverage, pytest (primary);
  - dashboards.
- **Enforcement:**
  - `export_submission.py` (allowlist, D-59);
  - the X-14 boundary test, which fails on any file outside the allowlist or any import of a non-stdlib module in `selector/`.

## 3. Security posture of the runtime
| Threat | Control |
| --- | --- |
| hostile patch content (huge, deep, malformed) | patches are parsed as bytes and never executed, imported or written to disk. AST parsing of the post-image happens in-process; `RecursionError`/`MemoryError` → RUN_ALL line (13 §3). Patch size above an 8 MB guard → T4 without parsing. |
| path traversal in patch headers (`../`) | paths are normalised. Anything outside the pinned tree's namespace → FILE_LEVEL OTHER → T4. No file is ever opened from a patch path except under `/app/sqlglot` via `SourceStore`, which rejects `..` and absolute paths. |
| tampered maps | sha256 per artifact vs MANIFEST (M1) → degraded mode |
| code execution from data | no `pickle` or `marshal` loading; maps are JSON + raw bytes (08 §3) |
| privilege | the container runs as nobody with caps dropped (grader). The product needs no privilege. |
| supply chain | stdlib only (primary); pinned base digest; the clone is verified by hash |

## 4. Development-time compliance controls (summary of P06, unchanged)
Deny hooks for secrets/push/network (D-36, D-39); A1 is the sole merger (D-25); a cross-family reviewer at the gates (D-37); no voting (D-33).
