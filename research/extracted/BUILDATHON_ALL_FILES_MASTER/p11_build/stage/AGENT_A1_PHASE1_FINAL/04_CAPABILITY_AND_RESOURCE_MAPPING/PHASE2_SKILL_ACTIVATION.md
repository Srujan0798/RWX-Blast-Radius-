# PHASE 2 SKILL ACTIVATION LIST (P11 LAYER — CROSSES THE RECOVERED MATRIX)

**Authoritative source:** `01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/12_AGENTIC_HARNESS_AND_ORCHESTRATION/05_THIRTY_SKILL_ACTIVATION_MATRIX.csv`
(30-entry activation matrix, Phase 1 verified) and `10_RWX_CAPABILITY_AND_RESOURCE_MAPPING/02_THIRTY_SKILL_AUDIT.csv`
(nine-field audit). This file records the P11-layer scoping rules that any activated item must
pass; the matrix decides which concrete repository/tool fills each row.

| # | Capability | Serves | Scoping rule | Default implementation |
| --- | --- | --- | --- | --- |
| K1 | Research-paper → method conversion (NameRTS donor analysis) | I/J | transfer limits documented (03_/04_ of the original research dossier); no paper numbers quoted as transferable | original deep analysis + Phase 2 re-read |
| K2 | Patch/diff parsing | B | runtime: stdlib + `unidiff` only (P10 simplification set) | unidiff (attribution per COR-12) |
| K3 | Python AST symbol extraction | C/D/E | build-time (uncharged) | stdlib `ast` |
| K4 | Coverage/import/fixture maps | F/G | **pinned-commit maps only — the legal knowledge class**; completeness assertion COR-07 | pytest + coverage.py at build |
| K5 | Graph reachability | H | build-time precomputed closures; **no runtime traversal** (P10 invariant) | dict adjacency + BFS at build |
| K6 | Selection policy engine | I/J | evidence-union + conservative expansion; no ML; no patch/kind→tests tables | rule-based (ADR-003/ADR-008 scoped) |
| K7 | Scheduler | K/L | exact W≤2 (bitset subset-sum) + pass-bounded local search W≥3 + fee-aware argmin (COR-02); CPU < 5 ms/commit | pure-Python |
| K8 | Output validation + scorer replica | M | diff against shipped `score.py`; contract battery as gate | replica + score.py cross-check |
| K9 | Experiment ledger / memory | foundation 8 | append-only JSONL; same-session updates | plain files in repo |
| K10 | Deterministic orchestration | foundation 9 | task graph + state files; no elaborate framework | TASK_DAG + ledger |
| K11 | Red-team mutation harness | gates | synthetic unseen-kind corpus (GS-01..16 lineage) | scripts at build |
| K12 | Multi-model adversarial review | Mode 1 | ≤2 council sessions in the window (COR-10); premium models only for judgment work (COR-11) | council protocol |

Rule: any catalogue entry mapped to a **runtime** capability must additionally pass the CPU
review (ADR-007) and the legality review (constraint C15) before activation.
