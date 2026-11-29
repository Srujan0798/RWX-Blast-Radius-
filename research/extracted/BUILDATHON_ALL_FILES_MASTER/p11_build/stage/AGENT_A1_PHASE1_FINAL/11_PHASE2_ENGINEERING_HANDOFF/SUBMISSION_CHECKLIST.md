# SUBMISSION READINESS CHECKLIST

P11 §10.G. Run fully before **every** submission; archive the signed copy in the ledger.

- [ ] **Public repository** — repo public; Dockerfile at top; entered repo+commit hash on the
      track page; all submitted commits retained until results are published [V; kit README].
- [ ] **Anti-collusion** — repository, commit and archive are unique to this team (sharing any
      of them with another team's submission = disqualification, the later one) [V; kit README].
- [ ] **MIT license + attribution** — LICENSE (MIT); ATTRIBUTION.md credits sqlglot (pinned
      commit), `unidiff`, coverage.py (license text check per COR-12), research lineage; NOTICE
      present; repo-wide grep for unattributed third-party identifiers green.
- [ ] **Build reproducibility** — clean-clone build succeeds within 10 min / 4 cores / 8 GB;
      only whitelisted registries touched (PyPI/npm/Docker Hub/GitHub release tags/sqlglot
      pinned repo); **survives the final post-cutoff rebuild**; no submodules/LFS.
- [ ] **Runtime compliance** — image runs offline; ≤ 2 CPUs / 4 GB / 256 processes; read-only
      disk with /tmp-only writes; files readable by nobody; stdout ≤ 2 MB; logs → stderr only.
- [ ] **Wall-clock margin** — whole-batch run ≤ 3 min locally (amd64) with margin (4.5 min final).
- [ ] **Legality screen** — no patch→tests or edit-kind→tests tables shipped; only
      pinned-commit maps (coverage/imports/fixtures); tuned constants documented; methodology
      ready for review ("top entries are read").
- [ ] **Output validation** — local run produces valid stdout for all 30 sample commits; score.py
      reports zero misses; replica bit-matches score.py; contract battery green.
- [ ] **Official scoring** — ≥3 local runs, median recorded with CPU; board delta explained.
- [ ] **Final submission verification** — entered commit hash + image digest + score in the
      ledger; last-green policy honored (SENTINEL+PIVOT if any gate red); tie-break awareness
      (earlier wins ties); cutoff margin respected.

Failure of any line = no submission that iteration. Fix, re-run, then submit.
