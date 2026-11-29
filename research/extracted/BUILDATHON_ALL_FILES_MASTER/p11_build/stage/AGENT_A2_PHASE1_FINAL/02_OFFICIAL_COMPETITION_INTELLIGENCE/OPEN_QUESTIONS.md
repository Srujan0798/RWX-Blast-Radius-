# OPEN QUESTIONS — STATUS AFTER KIT RECOVERY (UPDATED AT P11)

The official starter kit was obtained and inspected during Phase 1 (S009, captured 07:52Z,
shipped verbatim in this archive), which resolved most Day-1 questions. Remaining items are
listed with their resolution path.

## Resolved by the kit (evidence: `OFFICIAL_STARTER_KIT/` + desk arithmetic)

| Was | Resolution |
| --- | --- |
| Q1 total suite seconds T | **T = 103.047 s; 1,620 tests; 58 files; max test 28.817 s** [KIT] |
| Q2 starter CPU | starter selector is trivial CPU (~ms class); board baseline residual ≈ +0.1 s over 40 commits [KIT identity check]; measure precisely at first official run |
| Q3 build network | YES — public registries only; final rebuilds every image after cutoff |
| Q4 CPU/RAM | 2 CPUs / 4 GB confirmed (Makefile flags) |
| Q5 wall-clock limits | 3 min practice batch / 4.5 min final — confirmed |
| Q6 runtime network | none — confirmed |
| Q7 kind taxonomy | sample kinds: code 16, fixture 8, multi 3, comment 3; 12/30 zero-fail; fixture commits break exactly 1 optimizer test [KIT] |
| Q8 scorer replica | **the official local scorer ships in the kit (score.py)** — replica discipline now = diff against score.py + the documented server parity claim |
| Q11 skipped tests | never select; skipped cannot fail and have no number [KIT: exactly 1 skipped] |
| Q13 build-time test execution legality | explicitly allowed by kit README (coverage/import maps) |

## Still open (with paths)

| # | Question | Why it matters | Path |
| --- | --- | --- | --- |
| OQ-1 | Does the final tests.json renumber tests (IDs stable, numbers regenerated)? | Number-keyed artifacts would corrupt → `unknown_test` voids the run (P10 COR-06) | Key all artifacts by test-ID string; join to live numbers at load; validate every emitted number (design already adopted) |
| OQ-2 | Exact final commit count and kind mix | Sizing of wall-clock/CPU budgets; final ≈ 1.5× practice (README) | Confirmed at final scoring; design must not depend on the exact number |
| OQ-3 | Server-side CPU measurement details vs `--cpu-seconds` | Calibration of the CPU budget | Compare first official submission's board delta vs local measurement |
| OQ-4 | UQ-23: audit reading of non-enumerated artifacts (A5/A6/A7 maps) | "Top entries are read" + legality gray zone | COR-08 drop-ladder pre-committed (ship three-enumerated-maps posture under audit doubt) |
| OQ-5 | Whether the board's baseline row drifts from 1,614.1 s | Calibration of local-vs-board deltas | One practice submission (H-B1 test) |
| OQ-6 | Organizers' reading of answer-informed tuning ("gray zone", A-A1-07) | How far dev-time tuning on sample answers may go | Keep tuning answer-derived but never ship patch/kind→tests tables; document methodology; organizer clarification only if red-team cannot close it |
| OQ-7 | Wheel/arch availability of any build-time dependency on amd64 pinning | Build reproducibility after final rebuild | Pin requirements.lock from the kit; verify at first build |

Rule: no question may be assumed closed without the evidence path above; statuses are tracked
in the experiment ledger.
