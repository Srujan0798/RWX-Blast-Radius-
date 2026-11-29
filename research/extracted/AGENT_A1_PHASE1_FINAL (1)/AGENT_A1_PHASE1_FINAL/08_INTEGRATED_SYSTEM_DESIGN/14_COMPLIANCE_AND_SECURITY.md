# Compliance and Security

**Protocol:** P08
**Date:** 2026-11-21

---

## 1. Compliance Checklist

| Rule | Status | Evidence |
|---|---|---|
| No patch-to-test lookup tables | COMPLIANT | All selection from general codebase analysis |
| No ML on sample commits | COMPLIANT | Hand-crafted heuristics only |
| No runtime network | COMPLIANT | Stdlib only, no network calls |
| Stdlib only at runtime | COMPLIANT | json, ast, re, os, sys, pathlib, collections, typing, time |
| Deterministic output | COMPLIANT | Explicit sorting, fixed tie-breaking |
| Repo size < 20 MB | COMPLIANT | Maps ~1-2 MB total |
| Build time < 10 min | COMPLIANT | Pre-built maps, Docker build = copy only |
| Runtime < 3 min | COMPLIANT | ~0.5-4 sec for 30 commits |
| 2 CPU / 4 GB RAM | COMPLIANT | Single-threaded, ~35 MB memory |

---

## 2. Precomputed Artifact Compliance

All 6 map files are derived from the pinned baseline commit of sqlglot only. They contain:
- General execution relationships (coverage)
- General import relationships (import graph)
- General symbol relationships (NameRTS graph)
- General call relationships (call graph)
- General fixture relationships (fixture map)
- General heuristic thresholds (risk thresholds)

None contain patch-specific or sample-commit-specific data.

---

## 3. Security Considerations

- No credentials in code
- No external dependencies at runtime
- No subprocess calls
- No file writes except results.jsonl
- No path traversal (all paths validated)
- No eval/exec of untrusted input
- Patch parsing is purely syntactic (no code execution)
