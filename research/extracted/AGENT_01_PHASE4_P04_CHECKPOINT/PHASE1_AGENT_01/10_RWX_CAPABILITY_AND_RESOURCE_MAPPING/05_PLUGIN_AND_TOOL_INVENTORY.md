# 05 — PLUGIN AND TOOL INVENTORY

**Honesty rule (P04 §11): we do not claim a plugin is connected without
evidence.** Nothing in this environment has a plugin connected; the catalogue
below is **verified from public repositories**, and each entry's *state* is
recorded honestly.

## 5.1 State of every tool we actually use

| Tool | State | Evidence | Where it runs |
|---|---|---|---|
| Python 3.11 stdlib (`ast`, `gzip`, `json`, `math`, `pathlib`, `difflib`) | **VERIFIED AVAILABLE and in use** | the product runs on it | **product-time** |
| `pytest` 9.2.0 + `pytest-cov` 7.17.4 + `coverage` 7.17.4 | **VERIFIED AVAILABLE and in use** | the coverage build reported "1620 passed, 1 skipped" | dev-time only |
| `sqlglot` @ `eb11aec` (pinned checkout) | **VERIFIED AVAILABLE** | cloned, checked out, `pytest --collect-only` matches `tests.json` byte-for-byte | dev-time; the *source* ships |
| DuckDB 2.0.1 / Polars 2.1.0 / pandas 3.1.1 | **VERIFIED AVAILABLE** | installed in the venv | **Track B only** — not used in Track A |
| `coverage.py` branch mode (`--cov-branch`) | **PUBLICLY AVAILABLE, UNTESTED** | the docs; not yet built | dev-time (P8c) |
| `sys.monitoring` per-test coverage (forked processes) | **PUBLICLY AVAILABLE, UNTESTED** | CPython 3.12+ feature; the public 138.1 s blueprint uses it | dev-time (O-12) |
| Docker / buildx | **NOT AVAILABLE in this sandbox** — **must be verified on the M4 Pro** | `which docker` → nothing here | product-time (P12) |
| Rust toolchain | **VERIFIED AVAILABLE** (`rustc` via rustup, stable x86_64) | used to build the Track B generator | not needed for Track A |

## 5.2 The 30-skill catalogue — what is actually wired in

| Category | Count | State |
|---|---|---|
| **Recommended (12)** | Superpowers, Matt Pocock Skills, ECC, Ponytail, Graphify, Understand Anything, gstack, Caveman, Claude-Mem, GSD, Headroom, Diagram Design | **PUBLICLY AVAILABLE — verified by URL + README fetch. NOT installed in this environment.** Each has a named first task in the blueprint. |
| **Untested / adapt (4)** | Karpathy Skills, Agent Skills, Anthropic Skills, BMAD Method | PUBLICLY AVAILABLE; **three are NOT MIT-safe** |
| **Rejected (14)** | REA, Agent Reach, Career Ops, Last 30 Days, UI UX Pro Max, Taste, Impeccable, PPT Master, OpenMontage, HyperFrames, Humanizer, Marketing Skills, and 2 more | PUBLICLY AVAILABLE but irrelevant, incompatible, or **not MIT-safe** |

**The four we will never vendor:** `Karpathy Skills` (no LICENSE file),
`Agent Skills` (no root LICENSE), `Anthropic Skills` (no root LICENSE),
`OpenMontage` (**AGPL-3.0**). Our competition repo must be **MIT**.

**Supply-chain notes carried from the audit:** the PyPI package `agent-reach` is
**not** the GitHub project; the npm package `career-ops` is a different owner
and scope from the `career-ops-hq` org; the `REA_Skill` sibling bundles
GPL-3.0/CC-BY-4.0 corpora — do not vendor those payloads. **Verify the
package name matches the repository before running anything.**

## 5.3 The plugins and MCP servers we would consider

| Candidate | Would it help RWX? | Decision |
|---|---|---|
| A git/MCP server for repository navigation | marginally — our AST tooling already beats it for a Python tree | **REJECTED** (no concrete task) |
| A web-fetch MCP for research | already have web search/fetch | **REJECTED** (redundant) |
| A code-index MCP (like the ones behind the repo-understanding skills) | possibly, as an *independent* map to diff against ours | **TEST** with Graphify/Understand-Anything, on one module, with a named success criterion: it must find a dependency edge our import graph misses |
| An MCP that exposes *other teams' submissions* | — | **PROHIBITED. Never.** |

## 5.4 The tool we are deliberately building ourselves

**`brkit/`** — nine scripts, all standard-library-only: `patchparse.py`,
`applydiff.py`, `evalkit.py`, `build_map.py`, `build_symbols.py`,
`build_fixture_map.py`, `build_dialect_map.py`, `build_model.py`,
`equivalence.py`, `oracle_run.py`, `mutate.py`, `test_applydiff.py`.

**Why own code rather than a library?** Because every one of them produces or
consumes a **map built from the pinned commit**, and because the whole product
is ~300 lines of stdlib that must run in 2 CPUs / 4 GB / no network with CPU
seconds charged to the score. A dependency would have to be vendored, pinned,
licence-checked and installed at build time — for zero benefit.
