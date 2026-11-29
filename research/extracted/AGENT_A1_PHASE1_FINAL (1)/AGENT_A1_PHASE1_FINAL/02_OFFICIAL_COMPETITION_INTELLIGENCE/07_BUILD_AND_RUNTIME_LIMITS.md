# RWX Blast Radius — Build and Runtime Limits

**Evidence Type:** [VERIFIED FACT]
**Source:** https://www.joinbuilders.org/buildathon/tracks/blast-radius (SRC-002, fetched 2026-11-21)
**Date:** 2026-11-21

---

## 1. Build Environment

| Parameter | Value |
|---|---|
| Architecture | linux/amd64 |
| Network access | YES (ON) |
| CPU | 4 cores |
| RAM | 8 GB |
| Time limit | 10 minutes |
| Docker build | Fresh build from nothing for every submission |

### Permitted Download Sources During Build
- Public package registries: PyPI, npm, Docker Hub
- GitHub releases at a fixed tag
- sqlglot at commit `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`

### Prohibited Download Sources
"Nothing from an address your team controls, because the final rebuilds every image after the cutoff." [VERIFIED FACT — SRC-002]

**Implication:** Cannot download from personal servers, private repositories, or any domain controlled by the team. All dependencies must come from public, version-pinned sources.

### Version Pinning Requirement
"Pin versions because finalists are rebuilt." [VERIFIED FACT — SRC-002]

**Implication:** All package versions must be pinned (e.g., `pip install package==1.2.3`, not `pip install package`). The rebuild after cutoff must produce an identical environment.

### Build-Time Precomputation Strategy
The official rules explicitly encourage precomputation during build:

"Every submission is built from nothing, so a build that runs sqlglot's tests takes minutes each time you submit. A map you make once and commit builds in seconds." [VERIFIED FACT — SRC-002]

**Recommended build-time steps:**
1. Clone sqlglot at pinned commit
2. Install dependencies (pinned versions)
3. Run full test suite with coverage recording
4. Build import dependency graph
5. Build call graph (if feasible within time)
6. Build fixture dependency map
7. Serialize all maps as JSON files
8. Include maps in the Docker image

**Time budget:** 10 minutes total for clone + install + test run + map generation. This is tight for running the full sqlglot test suite. Optimization of build-time test execution may be necessary.

---

## 2. Runtime Environment

| Parameter | Value |
|---|---|
| Architecture | linux/amd64 |
| Network access | NO (OFF) |
| CPU | 2 cores |
| RAM | 4 GB |
| Batch time limit | 3 minutes (practice) |
| Final time limit | 4.5 minutes |
| User | nobody |
| HOME | /tmp |
| Disk | Read-only (except /tmp) |
| /tmp size | 64 MB (empty at start) |
| Max processes | 256 |

### User and Permissions
- Process runs as user `nobody` (unprivileged)
- HOME directory is `/tmp`
- Cannot write to most of the filesystem
- Can write to `/tmp` (64 MB limit)

### Disk Constraints
- Root filesystem is read-only
- `/tmp` is writable but limited to 64 MB
- Input data is mounted at `/data` (read-only)
- No persistent storage between runs

**Implication:** All precomputed maps must be included in the Docker image. Runtime-generated data must fit in 64 MB of /tmp.

### Memory Constraints
- 4 GB total RAM
- No swap mentioned (assume none)
- Must hold: program code, loaded maps, patch data, output
- Maps must be loaded into memory for fast lookup

**Implication:** Map files should be compact. JSON is convenient but may be large. Consider compression or more efficient serialization if maps exceed memory limits.

### CPU Constraints
- 2 cores
- CPU time is CHARGED to the score
- Running subprocesses (e.g., pytest) during decision-making consumes CPU time

**Implication:** Minimize CPU usage during the decision phase. Precompute everything possible at build time. Avoid subprocess calls. Use efficient data structures.

### Time Constraints
- 3 minutes for the entire batch (practice)
- 4.5 minutes for the entire batch (final)
- Batch includes: loading maps, reading patches, making decisions, printing output

**Implication:** Decision-making per commit must be very fast (likely < 1 second per commit for a batch of ~100 commits).

---

## 3. Docker Packaging Requirements

### Repository Requirements
- Public GitHub repository
- Dockerfile at repository root
- Maximum 20 MB repository size
- No Git submodules (not fetched)
- No Git LFS files (not fetched)
- Every submitted commit must remain in the repository until results are published

### Image Build
- Built from Dockerfile on linux/amd64
- Network access during build
- 10-minute build limit
- All dependencies must be pinned

### Entrypoint Behavior
The Docker image's entrypoint must:
1. Read `/data/commits/*.patch` and `/data/tests.json`
2. Process all commits
3. Print one JSON line per commit to stdout
4. Send any logs to stderr
5. Exit cleanly

---

## 4. Engineering Implications

### E1: Precompute at Build Time
All expensive analysis (coverage, import graphs, call graphs) must happen at build time. Runtime should only load precomputed maps and apply them to patches.

### E2: Map Size vs. Memory
Maps must be small enough to fit in the 4 GB runtime memory alongside the program and patch data. If maps are too large:
- Compress them (gzip, msgpack)
- Use more efficient data structures (integer arrays instead of string keys)
- Load only necessary portions

### E3: Avoid Subprocesses at Runtime
Every subprocess call consumes CPU time and wall-clock time. Avoid:
- Running pytest during decision-making
- Shelling out to external tools
- Spawning multiple processes

### E4: Fast Patch Parsing
Patch parsing must be very fast. Use efficient string processing. Avoid regex where possible. Consider precompiling patterns.

### E5: Efficient Map Lookup
The selector will perform many lookups per commit:
- Changed files → reverse import reachability
- Changed functions → reverse call reachability
- Changed lines → coverage map lookup

Use appropriate data structures:
- Dictionaries for O(1) lookups
- Sets for union operations
- Precomputed integer mappings instead of string lookups where possible

### E6: Worker Scheduling Speed
Bin-packing tests across workers must be fast. With at most 8 workers and potentially hundreds of tests, greedy algorithms are appropriate.

### E7: Output Generation
Generating JSON output for all commits must be fast and correct. Use a fast JSON library (orjson, ujson, or standard json with simple structures).

---

## 5. Local Development Environment

### MacBook Pro M4 Pro Constraints
- Apple Silicon (ARM64) locally, linux/amd64 for competition
- Docker Desktop can build cross-platform with `--platform linux/amd64`
- 24 GB RAM locally (more than competition's 4 GB)
- No CUDA

### Development Best Practices
1. Build with `--platform linux/amd64` to match competition
2. Test locally with the same resource constraints (`--cpus 2 --memory 4g`)
3. Use `make sample` from the starter kit for local validation
4. Profile CPU usage to ensure it doesn't dominate the score
