# Architecture G — Incremental Hybrid Intelligence (Preferred)

- **Build-Time (Once on `sqlglot@eb11aec`, committed `< 5 MB`):**
  1. `coverage.py` test-body vs import-time line/function map.
  2. Static AST import graph (`IG` + `__init__.py` closure) & `conftest.py` fixture map.
  3. NameRTS `CodeElement`–`Name` bipartite index + build-time top-500 critical-function call traces.
  4. Source-inspecting & registry-decorator test guard list.
- **Runtime (`< 0.5 s` CPU, `< 200 MB` RAM, offline, `nobody`):**
  1. Parse `/data/commits/*.patch` unified diff + AST hunk-to-symbol mapping.
  2. Evaluate Arch E 4-tier selector (Arch D hybrid core + Tier 3/4 uncertainty guards).
  3. Pack deduplicated test IDs via Arch F ($k^* \in [1..8]$ LPT + 1-swap).
  4. Validate `<= 8` nonempty workers, valid `/data/tests.json` IDs, UTF-8 JSONL `<= 2 MB` stdout.
