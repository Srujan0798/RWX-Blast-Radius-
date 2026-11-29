# RWX Blast Radius — Master Blueprint, Protocol Stack & Execution Roadmap

**Target Track:** [RWX — Blast Radius](https://www.joinbuilders.org/buildathon/tracks/blast-radius) (\$5,000 first-place prize · Cutoff: Sun 8:00 AM PST)

**Target Architecture:** Offline Build-Time Coverage/NameRTS Graph + Deterministic Runtime Selector & 8-Worker LPT Scheduler

**Primary Objective:** **0 missed commits** (avoiding the 300.0 s penalty) and **<145 s** simulated CI seconds (beating the `1614.1 s` starter baseline and `150.3 s` current #1).

## 1. Hard Competition Constraints & Compliance Guardrails

* **Pinned Codebase:** `sqlglot` at commit `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`.

* **Container Runtime:** `linux/amd64`, 2 CPUs, 4 GB RAM, **no network**, user `nobody`, `HOME=/tmp`, read-only root disk, empty 64 MB `/tmp`, max 256 processes, repo size **≤20 MB** (no Git submodules or LFS).

* **Time Limits:** 3 min practice / 4.5 min final (\~1.5× commits). Build has network, 4 cores, 8 GB RAM, 10 min cap.

* **Scoring Formula:** `busiest_worker_seconds + (2 * num_workers) + (300 * missed_commits) + cpu_seconds` (middle of 3 runs; 5 runs on idle machine for final top 5+).

* **Hard Rule:** **No patch-to-failure lookup tables** or memorization. Coverage, import, AST, and fixture maps built from the pinned `eb11aec` commit are explicitly permitted.

## 2. Modular One-by-One Protocol Stack (Ready to Merge with Boss Protocols)

Execute each protocol sequentially. Do not advance to the next protocol until the current gate passes.

### Protocol 0 — Environment & Proof-of-Work Gate (Hours 0–2)

1. Unpack `blast-radius-sample.tar.gz` into a clean public GitHub repo with a top-level `Dockerfile` (`--platform=linux/amd64` tested on M4 Pro).

2. Run `make sample` locally to reproduce the `1614.1 s` starter baseline across all 30 sample commits.

3. Verify strict `stdout` JSONL format (`{"commit": "<id>", "workers": [[...]]}`), `stderr`-only logging, and `<2 MB` stdout cap.

4. **Gate:** Baseline container builds cleanly on `linux/amd64` and reproduces `1614.1 s`.

### Protocol 1 — Harness & Skill Activation (Hours 2–3)

* **Primary Orchestration Harness:** [Claude Code](https://code.claude.com/docs/en/how-claude-code-works) wrapped with [Headroom](https://github.com/headroomlabs-ai/headroom) (compresses pytest/coverage logs by 21–57%) and [Graphify](https://github.com/Graphify-Labs/graphify) (queries codebase graphs instead of raw file reads).

* **Batch Worker Harness:** [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) for bounded test generation and parameter sweeps.

* **Activated Skills (Only 10/30):** [obra/superpowers](https://github.com/obra/superpowers), [mattpocock/skills](https://github.com/mattpocock/skills) (`grill-me`, `tdd`, `code-review`), [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail), [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman), [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem), [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done), [affaan-m/ecc](https://github.com/affaan-m/ecc), [andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills), [anthropics/skills](https://github.com/anthropics/skills).

* **Gate:** `CLAUDE.md` / `AGENTS.md` configured with zero UI/video/marketing skill bloat.

### Protocol 2 — Hierarchy & Governance Ledgers (Hours 3–4)

* **Senior Tier:** Chief Architect (owns merge & scope), Research Lead (NameRTS/LPT), Adversarial Reviewer (Council & red-team).

* **Specialist Tier:** AST/Graph Engineer, Coverage & Fixture Mapper, 8-Worker Scheduler Engineer.

* **Execution Tier:** Isolated git worktree workers + Benchmark Ops.

* **Authoritative Ledgers (in repo `/governance/`):**

  * `PROJECT_STATE.md`: Active commit, local 30-commit score, live leaderboard score, blockers.

  * `TASK_GRAPH.md`: Task ID, owner, dependencies, acceptance criteria, status.

  * `RESEARCH_LEDGER.md`: Paper/technique, empirical claim, local experiment result.

  * `BENCHMARK_LEDGER.md`: Commit hash, missed commits, simulated CI seconds, CPU seconds, peak RAM.

  * `DECISION_LEDGER.md`: Decision, rejected alternatives, evidence, rollback trigger.

### Protocol 3 — Build-Time Graph & Map Engineering (Hours 4–10)

Build these four static maps once against pinned `sqlglot` (`eb11aec`) and commit them as compressed JSON/msgpack (<5 MB total) so `docker build` takes seconds:

1. **Per-Test Coverage Map (`coverage.py`):** Exact line/function coverage per test ID from `tests.json`.

2. **Transitive Import Graph:** Static AST import graph including `__init__.py` parent-package edges ([NameRTS](https://arxiv.org/html/2605.25356v1)).

3. **Fixture & `conftest.py` Bipartite Graph:** Maps pytest fixtures and shared test helpers to dependent test IDs.

4. **NameRTS Symbol Inverted Index:** Maps defined classes/functions/methods to referencing tests (`non-attr`, `sure-attr`, `amb-attr`) plus critical-function runtime probes to prevent dependency cascades.

* **Gate:** Combined compressed maps fit under 5 MB and load in `<0.2 s` inside 4 GB RAM.

### Protocol 4 — Product-Time Deterministic Selector & LPT Scheduler (Hours 10–18)

1. **Diff & AST Parser:** Parse `/data/commits/<id>.patch` into changed files, line ranges, and modified AST symbols.

2. **Hybrid Selection Engine:**

   * **Empty-Set Fast Path:** Only select `workers: []` if the diff touches non-executed, non-inspected artifacts (verified against source-reading tests).

   * **NameRTS Reachability + Coverage Union:** Intersect import visibility with changed-symbol propagation and dynamic coverage hits.

   * **Conservative Safety Fallback ([Ekstazi](https://www.researchgate.net/publication/308869790_Ekstazi_Lightweight_Test_Selection) + Rules):** Expand conservatively on edits to `__init__.py`, `conftest.py`, decorators, metaclasses, parser dispatch/registry dicts, or comment/docstring lines in files read by linter/docstring tests.

3. **Optimal `k`-Worker LPT Scheduler ([Graham, 1969](https://epubs.siam.org/doi/10.1137/0117039)):**

   * For each commit's selected tests (with runtimes from `/data/tests.json`), evaluate `k = 1..8` workers using Longest Processing Time first (LPT) + local swap refinement.

   * Pick `k* = argmin_k (makespan(k) + 2 * k)` so small test sets don't pay unnecessary 2 s/worker overhead.

* **Gate:** **0 missed commits** on all 30 sample commits and `<165 s` local simulated CI seconds; submit checkpoint to live board.

### Protocol 5 — Council of Kangs & Adversarial Generalization (Hours 18–28)

* **Independent Council Review:** Prompt GPT, Claude, and Kimi/DeepSeek independently to design unseen-commit failure modes for `sqlglot` (e.g., dialect registration, `TokenType` enum edits, `Parser` metaclass hooks, comment/formatting tests, unimportable test files).

* **Synthetic Unseen Suite:** Build 30+ synthetic adversarial patches locally and test recall.

* **Precision Pruning:** Prune only false-positive edges backed by runtime critical-function evidence; reject any change that introduces even 1 miss.

* **Gate:** **0 misses** on both the 30 official sample commits and the 30+ synthetic adversarial commits, with local score `<145 s`.

### Protocol 6 — Final Freeze & Submission Verification (Hours 28–35)

1. Test full `docker build --platform linux/amd64` from scratch with zero local cache.

2. Run container under exact production flags: `--network none --cpus 2 --memory 4g --read-only --tmpfs /tmp:rw,size=64m --user nobody`.

3. Verify repo size `<20 MB`, all submitted commits remain public on GitHub, and lock the best verified commit before **Sun 8:00 AM PST**.

## 3. Integration Checklist for Your Boss's Protocols

When you bring your boss's protocols and plans, we will merge them into four explicit slots without altering the offline product-time boundary:

1. **Governance & Cadence Slot:** Merge your boss's sprint intervals, review gates, and sign-off rules into `TASK_GRAPH.md` and `DECISION_LEDGER.md`.

2. **Council & Model Routing Slot:** Map your boss's preferred frontier models and prompt templates into Protocol 5 (Council of Kangs) and Protocol 1 (Harness).

3. **Risk & Safety Margin Slot:** Align your boss's tolerance for aggressive test pruning vs conservative 0-miss fallback in Protocol 4.

4. **Backup Pivot Trigger:** Keep [Mech Royale](https://www.joinbuilders.org/buildathon/tracks/builders) as the pre-authorized backup only if Blast Radius fails to reach 0 misses / `<210 s` after 10 hours.