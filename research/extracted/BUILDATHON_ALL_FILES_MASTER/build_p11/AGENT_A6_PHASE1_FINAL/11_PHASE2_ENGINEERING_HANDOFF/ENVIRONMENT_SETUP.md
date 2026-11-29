# ENVIRONMENT SETUP (P11 §10.A)

Target machine: MacBook Pro M4 Pro (arm64/macOS), local IDE; official scorer is
linux/amd64. Command status classes: VERIFIED (present in the preserved official kit),
DOCUMENTED (stated in official prose), PROPOSED (our engineering choice — confirm on T0).

## 1. Required software

| Item | Version / source | Status |
| --- | --- | --- |
| Docker (or OrbStack/colima) | any current; `--platform linux/amd64` mandatory on Apple Silicon | DOCUMENTED (kit README; R-004) |
| make | any | VERIFIED (kit Makefile) |
| Python (host) | 3.9+ | DOCUMENTED (kit README "Python 3.9 or newer") |
| Container Python | as pinned by the official Dockerfile / requirements.lock | INSPECT at T0 (kit_Dockerfile.txt preserved under 02_.../SOURCES_AND_SNAPSHOTS/starter_kits/) |
| git | any | PROPOSED (repo + CI) |

## 2. Repository structure (PROPOSED, mirrors 08_.../15_PRODUCT_DIRECTORY_TREE.md)

- Dockerfile at repo TOP (submission rule, VERIFIED).
- maps/ — build-time artifacts committed as plain files (coverage/import/fixture), <= 20 MB total.
- selector/ — deterministic selector code (M1-M10 contracts).
- harness/ — replay + CI (dev-time only; never shipped).
- MIT LICENSE + attribution at root (13_DECISIONS_AND_RISKS; LICENSE_AUDIT.md).

## 3. Dependency management

- Runtime image deps: start from the official base (kit Dockerfile); `pip install -r
  requirements.lock` reproduces the labeling environment — DOCUMENTED (kit README:
  sqlglot's own `pip install -e .[dev]` picks NEWER versions; do not use it for labeled runs).
- Dev-time extras (pytest, coverage tooling) live outside the submission image.

## 4. Environment variables

- SKIP_INTEGRATION=0 — required when reproducing the labeling run of sqlglot's tests
  (DOCUMENTED: executor tests skipped unless set; the officials labeled with it set).
- HOME=/tmp and user 65534 at run — enforced by the official environment (VERIFIED).
- No other env contract exists at run time; do not rely on one.

## 5. Build / runtime / validation commands

| Command | Effect | Status |
| --- | --- | --- |
| `make sample` | build, run once on 30 sample commits under scorer limits, print simulated seconds + misses | VERIFIED (kit) |
| `make check` | output format validation only | VERIFIED (kit) |
| `docker build --platform linux/amd64 .` | reproduce the submission build locally | VERIFIED-equivalent (Makefile does this) |
| `just replay` | local replay harness over the kit corpus (T-03) | PROPOSED (P08 T-03) |
| `sha256sum -c SHA256SUMS.txt` | archive/dossier integrity | VERIFIED (this archive) |

## 6. Container requirements & limits (all VERIFIED — kit README)

Build: 4 cores / 8 GB / 10 min / public-registries-only network. Run: 2 cores / 4 GB /
3 min batch (4.5 final) / no network / read-only disk / /tmp 64 MB / nobody 65534 /
<= 256 processes / stdout <= 2 MB. Repo <= 20 MB; no submodules/LFS; maps as plain files
readable by nobody.
