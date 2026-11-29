# Engineering Implications (Pre-P07)

1. **Precompute Once, Commit Small:** Commit `< 5 MB` compressed `eb11aec` maps (coverage, imports, fixtures, AST symbols) so 10-minute rebuilds finish in seconds and runtime CPU stays `< 1 s`.
2. **Dynamic Worker Count `k*`:** Optimize `k in 1..8` per commit via `makespan(k) + 2*k` rather than blindly using 8 workers.
3. **Zero-Miss Priority:** A single missed commit (`+300 s`) destroys any speed gain; conservative fallback on dynamic/import/comment-inspected files is mandatory.
4. **7-Mode & 30-Skill Alignment:** Only codebase/graph/verification skills (`superpowers`, `mattpocock/skills`, `ponytail`, `graphify`, `headroom`, `caveman`, `claude-mem`, `ecc`, `gsd`, `anthropics/skills`) apply; all UI/video/marketing skills are excluded.
