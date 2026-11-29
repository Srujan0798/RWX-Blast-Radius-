# Phase 2 Environment Setup

**Protocol:** P11
**Date:** 2026-11-21
**Agent:** A1
**Phase:** Phase 2 Handoff

---

## 1. Required Software

### Local Development Machine (MacBook Pro M4 Pro)

| Software | Version | Purpose | Status |
|---|---|---|---|
| Python | 3.11+ | Runtime and build scripts | REQUIRED |
| Docker Desktop | Latest | Container build and test | REQUIRED |
| Git | Latest | Version control | REQUIRED |
| pytest | Latest | Build-time test execution | BUILD-ONLY |
| pytest-cov | Latest | Coverage recording | BUILD-ONLY |
| pytest-xdist | Latest | Parallel test execution | BUILD-ONLY |

### Verification Commands

```bash
python --version        # Should be 3.11 or higher
docker --version        # Should show Docker version
git --version           # Should show Git version
pip --version           # Should show pip version
```

---

## 2. Python Version Requirement

The official competition environment uses Python 3.11. All code must be compatible with Python 3.11.

**Critical:** Do not use Python 3.12+ features (e.g., PEP 695 type parameter syntax, new AST nodes) as they may not be available in the competition environment.

**Verification:**
```bash
python3.11 --version
# If not installed:
# brew install python@3.11  (macOS)
```

---

## 3. Container Requirements

### Dockerfile Requirements

- Base image: `python:3.11-slim` (minimal, fast to pull)
- No network access at runtime
- Read-only filesystem at runtime
- /tmp limited to 64 MB
- 2 CPUs, 4 GB RAM at runtime
- Build must complete within 10 minutes

### Dockerfile Template

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Copy pre-built maps and selector code
COPY maps/ /app/maps/
COPY selector.py /app/
COPY *.py /app/

# No build-time commands needed — maps are pre-built
# No pip install needed — stdlib only at runtime

CMD ["python", "selector.py", "patches/", "tests.json", "maps/"]
```

**Note:** This is a template. The actual Dockerfile will be refined during Phase 2 implementation.

---

## 4. Repository Structure (Phase 2)

```
rwx-blast-radius/
├── Dockerfile
├── LICENSE                    # MIT license (required)
├── README.md                  # Project readme
├── selector.py                # Main entry point
├── patch_parser.py
├── change_intelligence.py
├── graph_engine.py
├── impact_analyzer.py
├── test_selector.py
├── fallback_engine.py
├── scheduler.py
├── serializer.py
├── validator.py
├── loader.py
├── maps/                      # Pre-built dependency maps
│   ├── coverage_map.json
│   ├── import_graph.json
│   ├── name_index.json
│   ├── decorator_map.json
│   ├── class_hierarchy.json
│   ├── fixture_map.json
│   └── risk_thresholds.json
├── build_scripts/             # Build-time scripts (not in Docker)
│   ├── build_all_maps.sh
│   ├── build_coverage_map.py
│   ├── build_import_graph.py
│   ├── build_name_index.py
│   ├── build_decorator_map.py
│   ├── build_class_hierarchy.py
│   ├── build_fixture_map.py
│   └── calibrate_thresholds.py
└── tests/                     # Unit tests
    ├── test_selector.py
    ├── test_patch_parser.py
    ├── test_scheduler.py
    └── test_validator.py
```

---

## 5. Dependency Management

### Runtime Dependencies

**NONE.** The selector uses only Python standard library:
- `json` — map loading and output serialization
- `ast` — AST parsing (build-time only, but available at runtime)
- `re` — patch parsing
- `os` — file system operations
- `sys` — system operations
- `pathlib` — path manipulation
- `collections` — data structures
- `typing` — type hints
- `time` — performance timing (optional)
- `tracemalloc` — memory profiling (optional, build-time only)

### Build-Time Dependencies

```
pytest>=7.0.0
pytest-cov>=4.0.0
pytest-xdist>=3.0.0
```

Install with:
```bash
pip install pytest pytest-cov pytest-xdist
```

**These are NOT included in the submitted repository.** They are installed during Docker build if maps are generated in-container. With pre-built maps, they are not needed at all in Docker.

---

## 6. Environment Variables

No environment variables are required for the selector.

For development and testing:
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"
export RWX_DEBUG=1        # Optional: enable debug logging
export RWX_PROFILE=1      # Optional: enable profiling
```

**Note:** Debug logging must NOT write to stdout in the final submission. stdout must contain only valid JSON Lines.

---

## 7. Build Commands

### Local Build (Pre-Build Maps)

```bash
# 1. Clone sqlglot at pinned commit
git clone https://github.com/tobymao/sqlglot.git
cd sqlglot
git checkout <pinned-commit-hash>  # From official starter

# 2. Install build dependencies
pip install pytest pytest-cov pytest-xdist

# 3. Run build scripts
./build_scripts/build_all_maps.sh

# 4. Verify maps
python build_scripts/validate_maps.py

# 5. Commit maps to repository
git add maps/
git commit -m "Add precomputed dependency maps"
```

### Docker Build

```bash
# Build Docker image
docker build -t rwx-selector .

# Run selector in container
docker run --rm -v $(pwd)/patches:/patches -v $(pwd)/tests.json:/tests.json rwx-selector
```

---

## 8. Runtime Commands

### Local Execution

```bash
# Run selector on sample commits
python selector.py patches/ tests.json maps/ > results.jsonl

# Validate output
python -c "import json; [json.loads(l) for l in open('results.jsonl')]"
```

### Docker Execution

```bash
# Run in Docker (simulating competition environment)
docker run --rm   --read-only   --tmpfs /tmp:size=64m   --cpus=2   --memory=4g   -v $(pwd)/patches:/patches:ro   -v $(pwd)/tests.json:/tests.json:ro   rwx-selector > results.jsonl
```

---

## 9. Validation Commands

### Output Validation

```bash
# Check JSON validity
python validator.py results.jsonl tests.json

# Run unit tests
python -m pytest tests/ -v

# Check determinism (run 3 times, compare)
python selector.py patches/ tests.json maps/ > run1.jsonl
python selector.py patches/ tests.json maps/ > run2.jsonl
python selector.py patches/ tests.json maps/ > run3.jsonl
diff run1.jsonl run2.jsonl && diff run2.jsonl run3.jsonl
```

### Scorer Execution

```bash
# Run official scorer (when available)
python scorer.py results.jsonl tests.json patches/
```

---

## 10. Development Workflow

### Recommended IDE Setup

- VS Code with Python extension
- Pylance for type checking
- Black for code formatting (optional)
- Pylint for linting (optional)

### Git Workflow

```bash
# Create feature branch
git checkout -b feature/selector-core

# Make changes, commit
git add .
git commit -m "Implement selector core"

# Push to remote
git push origin feature/selector-core
```

### Testing Workflow

```bash
# Run specific test
python -m pytest tests/test_patch_parser.py -v

# Run with coverage
python -m pytest tests/ --cov=src --cov-report=term-missing

# Profile selector
python -m cProfile -o profile.stats selector.py patches/ tests.json maps/
```

---

## 11. Pre-Build Checklist

Before starting Phase 2 implementation, verify:

- [ ] Python 3.11+ is installed and default
- [ ] Docker Desktop is running
- [ ] Git is configured with user name and email
- [ ] pytest, pytest-cov, pytest-xdist are installed
- [ ] At least 10 GB free disk space
- [ ] Internet access available (for cloning sqlglot, pulling Docker images)
- [ ] Competition starter archive is downloaded (when available)
- [ ] MacBook Pro M4 Pro is charged and ready

---

## 12. Known Environment Constraints

### macOS Specific
- Docker Desktop uses a Linux VM. File system performance may differ from native Linux.
- Line endings: ensure LF (not CRLF) for all Python files.
- Case-insensitive file system: be careful with file name casing.

### Docker Desktop on macOS
- Memory limit: increase Docker Desktop memory to at least 4 GB.
- CPU limit: allocate at least 2 CPUs to Docker.
- Build cache: clear cache if builds behave unexpectedly.

### Python on macOS
- Use `python3` not `python` (the latter may be Python 2.7).
- Use `pip3` for package installation.
- Consider using a virtual environment:
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```
