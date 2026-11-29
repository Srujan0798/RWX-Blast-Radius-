# LICENSE AUDIT

## Submission licensing (product repository)

1. Our submission repository: **MIT License** (P11 §10.G requirement; checklist line).
2. Copyright/attribution: team attribution line; no third-party code without license.
3. `ATTRIBUTION.md` must credit: sqlglot (pinned commit, upstream license recorded Day 1),
   research lineage adapted from published work (ideas only unless code is reused), and any
   build-time tooling.

## Third-party licenses carried into this package's plans (verify pinned versions Day 1)

| Tool / library | Expected license | Where used | Verify |
| --- | --- | --- | --- |
| `unidiff` (patch parsing) | MIT (expected) | **runtime** (the one allowed third-party runtime dep, P10 simplification set) | attribution NOTICE per COR-12; license text check at adoption |
| coverage.py | Apache-2.0 (verify) | build-time coverage maps (officially permitted) | COR-12 license text check |
| pytest | MIT | build-time collection | at adoption |
| sqlglot @ eb11aec4 | MIT (expected; confirm LICENSE at pinned commit) | analyzed target repo | Day 1 |
| Python stdlib | PSF | runtime + build | n/a |
| networkx (dev-time only) | BSD-3 | dev experiments | at adoption |
| NameRTS code (S056) | **unknown — verify before any reuse** | reference study; no reuse until confirmed | before reuse |

## Rules

1. No third-party repository trees are vendored into this archive or the submission repo
   (P11 §14 checks 8–9); only license notices and URLs are recorded.
2. Runtime dependencies (charged CPU, shipped): stdlib + `unidiff` only (P10 simplification
   set, ADR-007); any addition passes license + CPU review first.
3. If NameRTS code is adapted (not just ideas), its license must be identified and honored;
   otherwise implement name-element matching from the paper's description with citation.
4. All submitted commits remain public until results are published [V S01] — deletion after
   scoring is prohibited.
