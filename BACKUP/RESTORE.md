# Restore the complete project from GitHub

Everything from this project is on GitHub in two places:

| What | Where | How |
|---|---|---|
| Source, tests, docs, protocols, maps, experiments, research tree, release artifacts, evaluation results, full git history | Repository `Srujan0798/RWX-Blast-Radius-`, branch `main` | `git clone` |
| Files above GitHub's 100 MB per-file limit (10.8 GB of observation evidence + the 115 MB buildathon master archive) and nested upstream git packs | Release `backup-full-2026-11-29` | download asset, extract |
| Conservative "insurance" selector variant | Branch `archive/conservative-277516d` | `git clone` + checkout |

## 1. Clone the repository

```bash
git clone https://github.com/Srujan0798/RWX-Blast-Radius-.git
cd RWX-Blast-Radius-
```

This gives you `main` (the close-out commit with the final README and docs) and its
complete history: `5f9f247` (backup commit) → `1f79df3` (working-tree push) → `700955a`
(final verified 99.094 s selector) → `aa70ec4` (v26).

The alternative conservative variant:

```bash
git checkout archive/conservative-277516d   # commit 277516d
```

## 2. Download and extract the release assets

Release: <https://github.com/Srujan0798/RWX-Blast-Radius-/releases/tag/backup-full-2026-11-29>

```bash
gh release download backup-full-2026-11-29 --repo Srujan0798/RWX-Blast-Radius-
# or browse the release page and download the assets with a browser

# full tree incl. git history and the >100 MB files (needs zstd)
tar --zstd -xf RWX-Blast-Radius-FULL-BACKUP.tar.zst -C /path/to/restore/

# optional: byte-exact upstream sqlglot clone metadata for the mutation worktrees
tar --zstd -xf SQLGLOT-WORKTREE-PACKS.tar.zst -C /path/to/restore/
```

`tar --zstd` requires GNU tar 1.31+ or bsdtar with `zstd` on PATH. Alternative:

```bash
zstd -d -c RWX-Blast-Radius-FULL-BACKUP.tar.zst | tar -xf - -C /path/to/restore/
```

Expected asset checksums live with the assets themselves: the release page
(<https://github.com/Srujan0798/RWX-Blast-Radius-/releases/tag/backup-full-2026-11-29>)
carries them in its release notes, and the release also publishes an
`ASSET-SHA256SUMS.txt` asset for one-command verification:

```bash
shasum -a 256 -c ASSET-SHA256SUMS.txt
```

The checksums are deliberately not stored inside this repository: the archive's own hash
changes whenever the tree changes, so a copy frozen in the repository would be stale by
construction. The release page is the single source of truth for asset hashes.

## 3. Verify the restore

```bash
shasum -a 256 -c BACKUP/SHA256SUMS.txt
```

`BACKUP/SHA256SUMS.txt` holds a SHA-256 for every file in the backup tree
(11,887 files, 12.32 GB) and `BACKUP/FILE-INVENTORY.txt` lists every path with its byte size.
Three notes:

- `BACKUP/SHA256SUMS.txt` and `BACKUP/FILE-INVENTORY.txt` are not listed inside
  themselves (they are written after the scan).
- The nested `.git` directories of the mutation-audit worktrees are excluded from
  the checksum list; they ship as the `SQLGLOT-WORKTREE-PACKS.tar.zst` asset and
  are described in `experiments/WORKTREE_MANIFEST.md`.
- Regenerable caches (`__pycache__/`, `.pytest_cache/`, `.ruff_cache/`) and stray
  `*.log` files are not part of the archive, so they are not in the list either.

## 4. What is where

```
src/                 selector engine (committed)
build/               map and harness generation scripts (committed)
tests/               unit tests (committed)
maps/                type index, precomputed map, source relations, coverage db
protocols/           execution protocols (committed)
docs/                challenge brief and protocol docs (committed)
release/             packaged submission zip + staging copies (committed)
evaluation/          official sample run outputs (committed)
experiments/         candidate trees, ledgers, mutation-audit worktrees (committed)
research/            supplied buildathon archives + safe extractions (committed)
provenance/          SHA-256 provenance for the supplied archives (committed)
experiments/candidates/v21-observation-certificate/evidence/observations.json        (~5.8 GB, release asset)
experiments/candidates/v21-observation-certificate/evidence/observations_v1.json     (~5.0 GB, release asset)
research/archives/BUILDATHON_ALL_FILES_MASTER.zip                                    (~115 MB, release asset)
```

## 5. Rebuilding and running

```bash
make build     # docker build --platform linux/amd64 --tag blast-radius-entry .
make sample    # run the official sample and score it
```

The Dockerfile copies only `src/`, `maps/*.json.z` and `tests.json`; the research
and experiment trees are excluded by `.dockerignore` and are not runtime inputs.
