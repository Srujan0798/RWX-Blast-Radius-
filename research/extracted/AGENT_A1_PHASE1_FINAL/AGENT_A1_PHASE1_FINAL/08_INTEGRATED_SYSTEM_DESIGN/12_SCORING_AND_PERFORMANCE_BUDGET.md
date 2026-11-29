# Scoring-Aware Design & Performance Budget

## 1. Official Scoring Function (`VERIFIED`)
$$\text{Score} = \text{busiest\_worker\_test\_s} + 2 \cdot \text{num\_workers} + 300 \cdot \text{missed\_commit} + \text{cpu\_s}$$
Middle of 3 runs, rounded to `0.1 s`. Competitive reference: starter baseline `1614.1 s`; Top 5 at `15:02 IST` (`2026-11-21`) = `136.1 s – 151.5 s` ([Leaderboard](https://www.joinbuilders.org/buildathon/leaderboard)).

## 2. Cross-Module Trade-Offs
- **Precision vs. `missed_commit` (`+300.0 s`):** A single missed commit costs more than `2x` the entire `#1` leaderboard score (`136.1 s`). Thus `M7` biases toward Tier 3/4 expansion whenever static evidence is incomplete.
- **Analysis Depth vs. `cpu_s`:** Precomputing graphs in Layer A moves `~95%` of CPU cost out of `cpu_s` into the `10m` Docker build. Layer B is budgeted at `< 5–10 ms/commit` (`< 1.0 s` total `cpu_s` per 100 commits — `HYPOTHESIS` to verify in `linux/amd64`).
- **Worker Count $k$ vs. `2 * num_workers`:** `M8` suppresses extra workers whenever makespan reduction is `<= 2.0 s`.

## 3. Official Resource & Performance Budget (`VERIFIED` Limits)
| Constraint | Official Limit | Layer A / B Budget Allocation |
| --- | --- | --- |
| **Repository Size** | `<= 20 MB`, no submodules/LFS | Source `< 1 MB` + `/app/meta/*` `< 5 MB` (total `< 6 MB`) |
| **Build Environment** | 4 CPUs, 8 GB RAM, `10m` | `eb11aec` coverage + NameRTS build target `< 4m` |
| **Runtime Compute** | 2 CPUs, 4 GB RAM, `linux/amd64` | Single-process Python `< 250 MB` peak RSS, `< 150 ms` startup |
| **Runtime Wall Time** | `3m` practice / `4.5m` final | Target `< 5 s` total runtime across batch (`HYPOTHESIS`, P2 measure) |
| **Network & Disk** | 0 network, RO disk, `64 MB /tmp` | Zero network calls; zero `/tmp` writes needed at runtime |
| **Process & Stdout** | `<= 256` procs, `<= 2 MB` stdout | `1` process; `stdout` compact JSONL (`~1–5 KB/commit`) |
