# Nested git repositories — restoration manifest

This tree contains nested git repositories that cannot be stored inside the parent
repository. Their **working files are committed** here in full (including every
local mutation patch). Only the nested `.git` metadata directories were excluded
from git and are recoverable as follows.

## 1. Mutation-audit worktrees (upstream `sqlglot` clones)

Path: `experiments/candidates/v29-independent-mutation-audit/worktrees/*`

| Worktree | Upstream origin | Pinned HEAD |
|---|---|---|
| `M1-postgres-null-ordering` | `https://github.com/tobymao/sqlglot.git` | `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` |
| `M2-duckdb-index-offset` | `https://github.com/tobymao/sqlglot.git` | `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` |
| `M3-snowflake-try-cast-requires-string` | `https://github.com/tobymao/sqlglot.git` | `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` |
| `M4-mysql-dpipe-is-string-concat` | `https://github.com/tobymao/sqlglot.git` | `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` |
| `M5-hive-regexp-extract-default-group` | `https://github.com/tobymao/sqlglot.git` | `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` |
| `M6-starrocks-index-offset` | `https://github.com/tobymao/sqlglot.git` | `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` |
| `N1-bigquery-set-op-distinct-by-default` | `https://github.com/tobymao/sqlglot.git` | `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` |
| `N2-clickhouse-unescaped-sequences` | `https://github.com/tobymao/sqlglot.git` | `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` |
| `baseline` | `https://github.com/tobymao/sqlglot.git` | `eb11aec4be8cb2122afe713a4816662c3f0fb2fa` |

Each worktree had exactly one modified tracked file (the mutation under test).
Those modified files are committed here; the rest is pristine pinned upstream
source.

Restore a worktree with a real `.git` directory:

```bash
git clone https://github.com/tobymao/sqlglot.git /tmp/sqlglot-restore
cd /tmp/sqlglot-restore
git checkout eb11aec4be8cb2122afe713a4816662c3f0fb2fa
```

then copy the committed worktree files over the clone. The full upstream history
for the pinned commit is also preserved byte-for-byte in the
`SQLGLOT-WORKTREE-PACKS.tar.zst` release asset (see `BACKUP/RESTORE.md`).

## 2. Release staging copies of this project

| Path | HEAD | Origin |
|---|---|---|
| `release/github-v26.pUeCeh` | `aa70ec4f5f9a02b75cff4dad45c066f3cb5c3531` | none (local copy) |
| `release/remote-verify.thimpD/repo` | `aa70ec4f5f9a02b75cff4dad45c066f3cb5c3531` | `https://github.com/Srujan0798/RWX-Blast-Radius-.git` |

Both are snapshots of this repository at commit `aa70ec4`
("RWX Blast Radius v26: verified zero-miss selector"), which is present in this
repository's history:

```bash
git checkout aa70ec4f5f9a02b75cff4dad45c066f3cb5c3531
```

## 3. Files excluded from git by size (>100 MB GitHub per-file limit)

| File | Size | Location |
|---|---|---|
| `observations.json` | ~5.8 GB | `experiments/candidates/v21-observation-certificate/evidence/` |
| `observations_v1.json` | ~5.0 GB | `experiments/candidates/v21-observation-certificate/evidence/` |
| `BUILDATHON_ALL_FILES_MASTER.zip` | ~115 MB | `research/archives/` |

All three are preserved byte-for-byte inside the
`RWX-Blast-Radius-FULL-BACKUP.tar.zst` release asset. See `BACKUP/RESTORE.md`.
