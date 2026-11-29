# RWX Blast Radius — Hardware and Compute Plan

**Protocol:** P04
**Date:** 2026-11-21

---

## 1. Development Machine Specifications

### MacBook Pro M4 Pro

| Resource | Specification | Competition Equivalent |
|---|---|---|
| CPU | Apple Silicon M4 Pro (ARM64) | 2-core linux/amd64 (runtime) |
| RAM | 24 GB unified memory | 4 GB (runtime) |
| Storage | 512 GB SSD | 64 MB /tmp (runtime) |
| OS | macOS (Darwin) | Linux (runtime) |
| Architecture | ARM64 (Apple Silicon) | x86_64/amd64 (runtime) |

### Key Constraints
1. **Architecture mismatch:** Our local machine is ARM64; the competition runtime is amd64. Docker Desktop's cross-platform emulation handles this, but performance characteristics differ.
2. **Memory abundance:** 24 GB local vs 4 GB competition. We must test with Docker memory limits to ensure our selector fits.
3. **No CUDA:** Not needed for this competition (CPU-only problem).
4. **No local GPU acceleration needed:** The selector is a CPU-bound graph traversal and scheduling problem.

---

## 2. Docker Cross-Platform Build Strategy

### Build Command
```bash
docker build --platform linux/amd64 -t blast-radius-selector .
```

### Runtime Command (Competition-Equivalent)
```bash
docker run --platform linux/amd64   --cpus 2   --memory 4g   --memory-swap 4g   --read-only   --tmpfs /tmp:rw,size=64M   --user nobody   -e HOME=/tmp   -v $(pwd)/sample-data:/data:ro   blast-radius-selector
```

### Local Development vs Competition Differences

| Aspect | Local Development | Competition |
|---|---|---|
| Network | Available (for build) | Build: ON, Runtime: OFF |
| CPUs | 2 (emulated) | 2 (native) |
| Memory | 4 GB (enforced via Docker) | 4 GB |
| Disk | Read-only + 64 MB tmpfs | Read-only + 64 MB tmpfs |
| User | nobody | nobody |
| Time limit | None locally | 3 min (practice), 4.5 min (final) |

**Important:** Docker Desktop on Apple Silicon uses QEMU emulation for amd64 containers. This is SLOWER than native amd64 execution. A selector that takes 2 minutes locally may take 1 minute on the competition hardware. However, we should still enforce the 3-minute limit locally to ensure safety.

---

## 3. Resource Budget for Development

### Memory Budget

| Component | Local Budget | Competition Budget |
|---|---|---|
| Docker Desktop | ~4 GB | N/A |
| Selector container | 4 GB | 4 GB |
| Loaded maps | ~500 MB | ~500 MB |
| Patch data | ~10 MB | ~10 MB |
| Output generation | ~10 MB | ~10 MB |
| Program overhead | ~50 MB | ~50 MB |
| **Total (selector)** | **~600 MB** | **~600 MB** |
| **Headroom** | **~3.4 GB** | **~3.4 GB** |

**Conclusion:** Memory is not a constraint. The selector's memory footprint is well within the 4 GB limit.

### CPU Budget

| Task | Local (emulated amd64) | Competition (native amd64) |
|---|---|---|
| Map loading | ~1–2s | ~0.5–1s |
| Patch parsing (30 commits) | ~0.5–1s | ~0.2–0.5s |
| Test selection (30 commits) | ~1–2s | ~0.5–1s |
| Worker scheduling (30 commits) | ~0.5–1s | ~0.2–0.5s |
| Output generation | ~0.5–1s | ~0.2–0.5s |
| **Total (estimated)** | **~4–7s** | **~2–4s** |

**Conclusion:** CPU time is a small fraction of the 3-minute budget. The selector is I/O-bound (loading maps) not CPU-bound. Optimization should focus on map loading speed, not algorithmic complexity.

### Disk Budget

| Component | Size |
|---|---|
| Repository (with maps) | ~5–15 MB |
| Docker image | ~50–100 MB |
| Sample data (mounted) | ~10 MB |
| /tmp usage at runtime | ~1 MB |

**Conclusion:** Well within all limits. The 20 MB repo limit is the binding constraint, not local storage.

---

## 4. Parallel Development Workstreams

Given our hardware resources, we can run multiple development tasks in parallel:

### Parallel Workstream 1: Docker Build and Test
- Build Docker image with maps
- Run selector on sample data
- Capture score and timing

### Parallel Workstream 2: Local Python Development
- Develop and test selector modules outside Docker
- Faster iteration (no container overhead)
- Use `make sample` from starter kit for validation

### Parallel Workstream 3: Benchmark and Profile
- Run multiple selector variants
- Profile CPU and memory usage
- Compare scores

### Parallel Workstream 4: Research and Documentation
- Continue intelligence gathering
- Update dossier
- Prepare submission documentation

**Resource allocation:**
- Docker builds: 2 CPUs, 4 GB (competition-equivalent)
- Local Python dev: Remaining CPU/memory
- Benchmarking: Run sequentially to avoid interference
- Research: No significant resource usage

---

## 5. Cloud/API Model Usage

### Available Resources
- Cloud/API-backed high-capability models (as mentioned in the protocol)
- Multiple external agents for parallel intelligence gathering

### Usage Plan

| Model Tier | Usage | Rate Limit Consideration |
|---|---|---|
| High-capability | Architecture decisions, compliance review, complex debugging | ~10–20 queries per day |
| Medium-tier | Implementation, code review, documentation | ~50–100 queries per day |
| Low-cost | Formatting, mechanical tasks | ~100+ queries per day |

**Cost management:**
- Cache model outputs for repeated queries
- Use local reasoning for simple decisions
- Batch multiple questions into single queries
- Prioritize high-value queries (architecture, compliance) over low-value (formatting)

---

## 6. Build-Time Compute Plan

### Build-Time Resource Usage (Docker Build)

| Step | CPUs | Memory | Time | Network |
|---|---|---|---|---|
| Clone sqlglot | 1 | ~50 MB | ~10s | ON |
| Install dependencies | 1 | ~200 MB | ~30s | ON |
| Run tests with coverage | 4 | ~1 GB | ~5–8 min | OFF |
| Build import graph | 1 | ~100 MB | ~10s | OFF |
| Build call graph | 1 | ~200 MB | ~20s | OFF |
| Serialize maps | 1 | ~100 MB | ~5s | OFF |
| Build Docker image | 4 | ~500 MB | ~30s | OFF |
| **Total** | **4** | **~1 GB** | **~7–10 min** | **ON then OFF** |

**Risk:** Test suite execution may exceed 10-minute build limit.
**Mitigation:**
1. Use pytest-xdist for parallel test execution (4 CPUs available)
2. Run only essential tests if full suite is too slow
3. Cache coverage data between builds (but must be committed for submission)

---

## 7. Local Testing Strategy

### Fast Iteration Loop (No Docker)
```bash
# Edit selector code
python selector.py < sample-data/commits > output.jsonl
python score.py sample-data/tests.json sample-data/answers.json output.jsonl
```

### Docker Validation Loop (Before Submission)
```bash
# Build image with latest maps and code
docker build --platform linux/amd64 -t blast-radius-selector .

# Run with competition-equivalent constraints
docker run --platform linux/amd64 --cpus 2 --memory 4g --read-only   --tmpfs /tmp:rw,size=64M -v $(pwd)/sample-data:/data:ro   blast-radius-selector > output.jsonl

# Validate output
python validate.py output.jsonl
```

### Recommended Iteration Ratio
- **90% fast iteration** (local Python, no Docker)
- **10% Docker validation** (before each submission or major change)

This ratio maximizes development speed while ensuring competition compatibility.

---

## 8. Performance Expectations on Apple Silicon vs Competition Hardware

### Emulation Overhead
Docker Desktop on Apple Silicon uses QEMU for amd64 emulation. Typical overhead:
- CPU-intensive tasks: 2–5x slower than native
- I/O-bound tasks: 1.5–2x slower
- Memory access: minimal overhead

### Implications
1. A selector that takes 2 minutes locally (emulated) may take 1 minute on competition hardware
2. Memory usage is similar (no emulation overhead for memory)
3. Build time is the main concern — 10-minute build limit may be tight locally but fine on competition infrastructure

### Strategy
- Test with Docker memory and CPU limits to ensure compatibility
- Do not optimize for local emulation speed — optimize for algorithmic correctness
- Use local Python execution for rapid iteration; Docker only for final validation
