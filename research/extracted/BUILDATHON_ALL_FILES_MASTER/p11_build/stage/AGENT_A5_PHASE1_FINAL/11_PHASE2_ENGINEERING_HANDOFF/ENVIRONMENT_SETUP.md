# ENVIRONMENT SETUP — PHASE 2 (MACBOOK PRO M4 PRO + LOCAL IDE)

Command status legend (P11 §10.A): **[verified]** = executed in the consolidation sandbox
(generic commands); **[documented]** = appears in the official kit (shipped in this archive at
`02_OFFICIAL_COMPETITION_INTELLIGENCE/OFFICIAL_STARTER_KIT/`); **[proposed]** = drafted for
Phase 2.

## 1. Required software

| Software | Version / notes | Status |
| --- | --- | --- |
| Docker | **linux/amd64 target** (`--platform linux/amd64` on Apple Silicon) | [documented] Makefile |
| make | any | [documented] kit Makefile |
| Python (host) | ≥ 3.9 for score.py; **image base: python:3.13-slim @ pinned digest** | [documented] kit README/Dockerfile |
| git | any recent | [verified] |

## 2. Workspace layout [proposed]

```
~/buildathon/
├── kit/blast-radius-sample/      # unpacked official starter kit (verbatim)
│   ├── Dockerfile  Makefile  README.md  SCORING.md  score.py  selector.py
│   ├── requirements.lock
│   └── sample/{tests.json, answers.json, commits/*.patch}   # 30 commits
├── sqlglot/                      # clone at pinned commit (build-time use)
├── our-repo/                     # public submission repo (MIT, Dockerfile at top)
│   ├── Dockerfile  LICENSE  README.md  ATTRIBUTION.md
│   ├── src/  build/  meta/  tests/
└── experiments/                  # ledger JSONL, mutation harness (dev-only)
```

## 3. Dependency management

- Runtime: **stdlib + unidiff only** (ADR-007; attribution per COR-12).
- Build: kit ships `requirements.lock` — "every package in the environment we labeled in"; use
  it to run sqlglot's tests the way the officials did (`pip install -r requirements.lock`,
  sqlglot checkout on PYTHONPATH); `pip install -e .[dev]` picks newer versions — avoid.
- Build network whitelist: PyPI, npm, Docker Hub, GitHub release tags, sqlglot pinned repo.

## 4. Environment variables

- Runtime: none required (`HOME=/tmp` set by the scorer; user nobody; read-only disk;
  /tmp 64 MB). [documented]
- Dev-only flags (never in the shipped image): e.g., `RWX_DEBUG_TELEMETRY=1`. [proposed]

## 5. Build / run / validation commands (from the kit Makefile — documented)

```sh
make sample   # build (amd64), run once on the 30 sample commits under scorer limits, score
make check    # format-only check
# scoring with measured CPU:
python3 score.py sample sample/answers.json output.jsonl --cpu-seconds <measured>
```

Run flags (documented, exactly what the scorer uses): `--rm --platform linux/amd64 --network
none --cpus 2 --memory 4096m --memory-swap 4096m --pids-limit 256 --read-only --tmpfs
/tmp:rw,size=64m --cap-drop ALL --security-opt no-new-privileges --user 65534:65534 --env
HOME=/tmp` + read-only mounts of `sample/commits` → `/data/commits` and `sample/tests.json` →
`/data/tests.json`.

## 6. Our commands [proposed]

- Metadata build: `python -m build.generate_meta --sqlglot sqlglot/ --out meta/` (uncharged;
  10-min budget; completeness assertion per COR-07; plain files readable by nobody).
- Size gate: `python tools/check_repo_size.py --max-mb 19` (official 20 MB).
- Replica vs scorer: `python tools/replica_diff.py --scorer kit/score.py --data kit/sample`.
- Output validation: `python tools/validate_output.py` (nine rejection codes guarded).
- CPU audit: `python tools/cpu_audit.py --runs 3` (official definition: all processes,
  user+sys, start→exit).

## 7. Day-1 checklist (narrowed by kit recovery)

1. Unpack kit verbatim; re-read README/SCORING.md; check for any drift vs S005/S009.
2. `make sample` once end-to-end (E0) — confirms the documented harness on real hardware.
3. Confirm board baseline row vs 1,614.1 s (OQ-5) with one practice submission.
4. Clone sqlglot at the pinned commit [verified command form]; build maps (E3).
5. Record CPU measurement of a full run; recalibrate the CPU budget (lever L3).
