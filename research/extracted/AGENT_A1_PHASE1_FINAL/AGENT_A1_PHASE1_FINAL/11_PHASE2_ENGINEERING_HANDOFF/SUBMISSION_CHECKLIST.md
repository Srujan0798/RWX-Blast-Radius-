# Final Submission Readiness Checklist (Cutoff: `2026-11-22T21:30+05:30`)

- [ ] Public GitHub repository accessible, `<= 20 MB`, zero submodules, zero Git LFS (`VERIFIED` rule).
- [ ] Root `LICENSE` is **MIT**; `README.md` cites `tobymao/sqlglot` (`MIT`) and [NameRTS arXiv:2605.25356v1](https://arxiv.org/html/2605.25356v1) (if Hybrid 2 used); zero Apache-2.0 `ZJU-CTAG/NameRTS` code copied.
- [ ] Zero dev-time harness files (`.claude/`, `PHASE1_AGENT_01/`, `AGENT_A1_PHASE1_FINAL/`, sample archives) in submission repo.
- [ ] Zero patch-to-failure lookup tables anywhere in code or artifacts.
- [ ] `--platform linux/amd64` Docker build (`< 10m`) and 0-network RO-disk `/tmp<=64MB` run pass `Gate 1–7`.
- [ ] Hourly submission cadence respected (`<= 1 sub/hr`) with final submission verified on [Leaderboard](https://www.joinbuilders.org/buildathon/leaderboard).
