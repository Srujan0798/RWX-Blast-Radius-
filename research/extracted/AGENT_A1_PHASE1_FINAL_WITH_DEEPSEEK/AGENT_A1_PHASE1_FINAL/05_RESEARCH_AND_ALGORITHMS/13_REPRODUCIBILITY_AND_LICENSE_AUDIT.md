# Reproducibility and License Audit

## 1. NameRTS repository

Public repository: https://github.com/ZJU-CTAG/NameRTS  
License declared in repository: Apache License 2.0.

### Source inspected

- `parser.py`: Tree-sitter Python source parsing and code-element extraction.
- `namebdp.py`: bipartite name-based dependency propagation and pruning.
- `bytecode.py`: CPython bytecode/name extraction and code objects.
- `import_collector.py`: module import relationship resolution.
- `checksum.py`: normalized bytecode checksum mechanism.
- `framework.py`: comparison/coverage and dependency framework elements.
- `evaluate.py`: evaluation/replay workflow.
- `config.py`: project-specific configuration/exclusions.

The public README describes environments/datasets/ground truth and supported Python environment configuration. The repository was not cloned, installed or executed. The dataset and replication scripts were not run. This is source inspection, not replication.

## 2. License interpretation

Apache-2.0 is not interchangeable with MIT. If source code from NameRTS or its dependencies is copied or modified, preserve applicable copyright, license and attribution notices, include the license and any NOTICE obligations, and comply with the license's conditions. Do not strip the upstream license or relabel third-party code as entirely MIT.

The Buildathon's requirement to release competition work under MIT is a separate constraint. A derivative work may involve compatible licensing/notice considerations, but this dossier is not legal advice and does not determine whether a specific submission package meets organizer policy. The lowest-risk path under a short deadline may be to independently implement the algorithmic ideas from the paper and avoid copying source code, while still tracking licenses of dependencies.

## 3. Paper and artifact status

- NameRTS paper: arXiv preprint; no peer-reviewed venue or DOI established in the sources examined for this dossier.
- NameRTS source: public GitHub repository; branch/commit must be pinned if any future reproducibility exercise is undertaken.
- Dataset/ground truth: repository documents them; data was not downloaded or reproduced.
- Ekstazi, PyCG, DynaPyt, JcgEks and other papers: primary papers/official conference records were reviewed at the level stated in bibliography; no code was imported into this project.

## 4. Python version risk

Python bytecode instructions and `dis` output can change across CPython versions. A bytecode-derived map created under one interpreter may not be safe to assume equivalent under another. Phase 2 must inspect the official Docker build/runtime interpreter and test any bytecode metadata on that exact version. AST and import maps are less tied to bytecode encoding but still depend on parser/runtime semantics.

## 5. RWX repository-size / build-time constraints

Before copying a tool or dependency, check:
- License and transitive licenses.
- Python version and platform support.
- Dependency size and build time.
- Runtime-only imports and no-network requirement.
- 20 MB repository/artifact size limit.
- Build CPU/memory/time limits.
- Whether baseline execution/metadata is permitted by the official rules.

Do not add a full research framework or dynamic-analysis package unless an experiment proves its value.
