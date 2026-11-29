# P02 — OFFICIAL COMPETITION INTELLIGENCE

**P11 audit status: COMPLETED (original artifacts preserved; kit-obtained).**
Original outputs preserved at `01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/08_OFFICIAL_COMPETITION_INTELLIGENCE/`
(spec collection incl. historical other-track specs from the selection era), `08_RWX_OFFICIAL_INTELLIGENCE/`
(RWX-specific spec, scoring mathematics, input/output contracts, failure semantics), `01_OFFICIAL_SOURCES/`
(source register 30 KB, validation notes, timestamped snapshots) and `09_AMBIGUITIES_AND_MISSING_INFORMATION.md`.
The **official starter kit** is shipped in this archive at
`02_OFFICIAL_COMPETITION_INTELLIGENCE/OFFICIAL_STARTER_KIT/` (S009).

## Consolidated findings (VERIFIED FACT unless noted)

1. Full scoring specification captured twice (kit 07:52Z; live re-fetch 15:0xZ) — agree
   line-by-line: cost = largest worker load + 2 s per non-empty worker; 0 with no workers;
   miss = +300 s once per affected commit; total = simulated + CPU (build uncharged);
   score = median of 3 valid runs, 0.1 s rounding halves-up; ties → earlier submission.
2. Kit ground truth: 1,620 tests (+1 skipped), 58 files, suite 103.047 s, max test 28.817 s;
   30 sample commits with answers; kinds {code 16, fixture 8, multi 3, comment 3}; 12 zero-fail.
3. Runtime limits: 2 CPUs, 4 GB, ≤256 processes, read-only disk, /tmp 64 MB, user nobody,
   stdout ≤ 2 MB, 3 min whole batch (4.5 min final); no network at run.
4. Build rules: 10 min, 4 cores, 8 GB, whitelisted registries; build-time test execution for
   coverage/import maps explicitly allowed; final rebuilds every image after cutoff.
5. Legality: no patch→tests or edit-kind→tests tables; pinned-commit maps allowed; "top
   entries are read"; same repo/commit/archive as another team → disqualification.
6. Failure semantics: pytest failure/error/timeout or test-file import failure; subtest failure
   counts; comment-only changes not promised harmless.
7. Ambiguity register preserved (A-A1 resolved set + open items); the open set maps to this
   package's `02_.../OPEN_QUESTIONS.md`.

## Contradiction handling

- Prize: page $5,000 vs directive $20,000 — retained (DA-7/DA-4).
- Early Phase 1 notes (time limits, CPU/RAM, network) were unresolved then; the kit resolved
  them. No silent corrections — see `02_.../COMPETITION_SOURCEBOOK.md` §11.
