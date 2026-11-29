# 08 — RESTRICTIONS AND DISQUALIFICATION REGISTER

P02 FILE 08 | AGENT A1 | 2026-11-21 | All items verbatim-sourced or marked INFERENCE. Severity: REJECT (submission refused, best score kept) / DQ (disqualification) / ZERO (scored as nothing) / AUDIT (post-hoc review risk).

## 1. Competition-wide

| Restriction | Source | Consequence if violated | Severity |
| --- | --- | --- | --- |
| MIT license required for everything built | S001 L164 | organizer remedy (unspecified) | AUDIT |
| Public repo with every submitted commit until results published | S002 L48; S004 L29 | "An entry we cannot fetch or restore for the final scores nothing" | ZERO |
| No code sharing between teams; identical repo/commit/archive as another team = DQ for the LATER submission | S002 L45 | disqualification | DQ |
| Only your own team's repository | S002 L45 | DQ of later duplicate | DQ |
| Final entry must be fetchable and restorable | S002 L48 | scores nothing | ZERO |
| Organizers verify top results before announcing | S001 L160 | audit exposure | AUDIT |
| Video side prize deadline: enter from team page by Nov 22 11 AM ET | S001 L108 | side prize forfeit (main entry unaffected) | minor |

## 2. RWX Blast Radius

| Restriction | Source | Consequence | Severity |
| --- | --- | --- | --- |
| "No answers worked out ahead of time and looked up by patch: no table from a patch, or from a kind of edit, to the tests it breaks. Maps built from the pinned commit (coverage, imports, fixtures) are allowed. Top entries are read." | S002 L47 | product rejection/DQ at audit | DQ/AUDIT — HIGHEST-RISK RULE IN THE TRACK |
| Build downloads only from public registries (PyPI, npm, Docker Hub), GitHub releases at fixed tag, sqlglot at eb11aec; nothing from team-controlled addresses | S002 L46 | final rebuild failure -> scores nothing | ZERO |
| stdout discipline: JSON lines only, <=2 MB, UTF-8, no BOM-led lines, no NaN/Infinity | S002 L19; S005 L8-L12 | run rejected | REJECT |
| Output shape: exactly two keys; whole-number test ids; no duplicates; <=8 non-empty workers; every commit answered | S005 L12-L20 | run rejected (rule named) | REJECT |
| Crash / timeout / memory overrun / failed build | S002 L42 | rejected "with the reason", best score kept | REJECT |
| Repo <=20 MB; no submodules/LFS | S002 L29 | submission impossible / build failure | REJECT |
| Practice board carries no prize; only final counts | S002 L49 | strategic, not punitive | — |

## 3. Shopping Sessions

| Restriction | Source | Consequence | Severity |
| --- | --- | --- | --- |
| Output schemas: exactly the specified columns, no extras, day must be Parquet DATE, files directly in folder (no symlinks, no dot/underscore files) | S006 L49 | correctness failure | ZERO (no score) |
| Correctness gate on dev set + 36 fixtures; final correctness on hidden data ("fastest correct pipeline wins") | S003; S006 | no score | ZERO |
| Final run cap: 3 minutes per run on ~60M events; ANY run over = no final score | S012b (verbatim); S001 L40 | zero | ZERO — the track's cliff |
| Practice caps: <=2x baseline, <=5 min | S003 | practice run not scored | REJECT (practice) |
| /scratch + /output <=50 GB | S003 | eviction/failure | REJECT |
| stdout <=50 MB (log to stderr) | S003 | rejection | REJECT |
| rules.md wins over starters on conflict | S006 L2 note | misreading starters is fatal in edge cases | ZERO risk |

## 4. Mech Royale

| Restriction | Source | Consequence | Severity |
| --- | --- | --- | --- |
| Must build and pass check/check.py under exact sandbox flags | S004 L26; S007 §1 | rejected with reason; best kept | REJECT |
| >2% late answers in check = fail (3 passes with fresh bot, best counts) | S007 §1 | rejection | REJECT |
| Non-protocol content on stdout fails conformance | S007 L16 | rejection | REJECT |
| Crash mid-match = sitting target, SCORED not rejected | S004 L27; S007 §2 | placement collapse (score damage, not rejection) | SCORE DAMAGE |
| uid 65534; system-wide installs; read-only disk; /tmp 64 MB | S007 §3 | build/check failures | REJECT |
| Repo <=20 MB at submitted commit | S004 L10 | cannot submit | REJECT |
| "Speak mechfight/1" — bad lines counted and ignored (bot plays degraded) | S007 §3 | score damage | SCORE DAMAGE |

## 5. The memorization boundary (RWX) — precise statement for P07/P08/P10

VERIFIED text: banned = "a table from a patch, or from a kind of edit, to the tests it breaks". Permitted = "Maps built from the pinned commit (coverage, imports, fixtures)".
INFERENCE (A1 reading, to be red-teamed in P10):
- The banned set is keyed by OBSERVED FAILURES (which tests a patch/kind breaks). The permitted set is keyed by STATIC PROPERTIES of the pinned codebase (what each test covers, imports, fixtures), independent of any observed breakage.
- A per-patch table is banned even for the 30 sample commits; an edit-KIND table is banned even though it generalizes — the ban is on answer-encoding, not on granularity.
- Live test execution at run time is legal (charged as CPU). Live analysis of the patch against pinned-commit maps is legal and cheap. The compliant core path: parse patch -> derive changed symbols/modules/fixtures -> intersect with pinned-commit maps -> select tests by reachability, NOT by remembered outcomes.
- Gray zones to resolve before any product decision: (a) how much sample-answer-derived TUNING of map parameters is acceptable (development practice vs baked-in constants); (b) whether the "kind" ban covers derived structural categories computed from the patch at run time (my reading: NO — the ban covers precomputed LOOKUPS, not live computation — but this reading must survive P10 red-team).

## 6. Disqualification-adjacent operational risks

- Multi-track strategy note (VERIFIED rules, INFERENCE risk): entering several tracks is explicitly legal (S001 L154) and one team can win several; the binding constraint is engineering hours before the cutoff, not rules.
- Queue discipline: every submission (including rejected) burns an hourly slot and only one entry may be queued at a time (S001 L20). On RWX (1/hour) a careless invalid submission wastes the scarcest resource.
