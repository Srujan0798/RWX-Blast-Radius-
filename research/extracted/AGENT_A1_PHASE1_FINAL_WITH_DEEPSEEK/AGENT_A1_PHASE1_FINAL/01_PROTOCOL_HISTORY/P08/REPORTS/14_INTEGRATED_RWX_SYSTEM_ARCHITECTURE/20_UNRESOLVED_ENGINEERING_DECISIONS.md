# P08 — Unresolved Engineering Decisions

| ID | Question | Why it matters | Phase 2 action / owner |
|---|---|---|---|
| U-001 | Are static AST interval indexes permitted as baseline maps? | Determines whether B can ship | Ask organizer; A1/A7 |
| U-002 | Are baseline static symbol definition/use graphs permitted? | Determines NameRTS-inspired graph eligibility | Ask organizer with artifact schema; A1/A7 |
| U-003 | Are per-test dynamic coverage contexts allowed? | Determines coverage granularity | Ask organizer; A3 |
| U-004 | Are runtime accessed-name/bytecode summaries allowed? | Higher risk than ordinary coverage maps | Keep disabled until written approval; A4 |
| U-005 | What Python version and dependency set does starter image use? | AST compatibility/reproducibility | Inspect starter; A2/A4 |
| U-006 | What are actual tests.json count/path distribution/duplicate file-node cases? | Runtime binding granularity | Inspect archive; A2/A3 |
| U-007 | Can baseline coverage be collected fully inside 10-minute build? | Coverage completeness | Measure official build; A3/A6 |
| U-008 | How complete are fixture/autouse/dynamic fixture relations? | False negatives | Inspect starter and baseline; A3/A5 |
| U-009 | How large are maps and repository? | 20 MB cap | Measure; A3/A6 |
| U-010 | Do test/source paths normalize consistently? | Candidate binding | Inspect tests.json and test discovery; A2/A3 |
| U-011 | Does local scorer exactly match public SCORING.md? | Trust local evaluation | Compare after archive extraction; A6/A7 |
| U-012 | How frequently do risk flags occur in sample patches? | Fallback rate and score | Local classification; A5/A7 |
| U-013 | Which tests share state/plugins/registration side effects? | Scope widening | Inspect pinned repo; A3/A4 |
| U-014 | How much selector CPU do AST/name layers add? | CPU is scored | Profile official-like amd64; A6 |
| U-015 | Is LPT adequate for actual duration distribution? | Scheduling score | Compare LPT/greedy/local/exact small-set; A6 |
| U-016 | Does sample answers format match local scorer? | Correct evaluation | Inspect archive; keep outside runtime; A7 |
| U-017 | What exact amd64 base image and build commands are accepted? | Final rebuild | Inspect official Docker instructions; A6 |
| U-018 | Have the other six agents supplied P07/P08 dossiers? | Full council synthesis | Upload/reconcile; A1 |

No unresolved issue may be silently converted into a verified fact. Where a question affects compliance, A+E+F remains the default.
