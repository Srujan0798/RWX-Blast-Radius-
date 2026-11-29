# EVIDENCE STANDARD — AGENT A1

AGENT: A1 | PROTOCOL: P01 | VERSION: 1.0 | DATE: 2026-11-21

## The six classifications

| Class | Definition | Burden of proof | Record format |
| --- | --- | --- | --- |
| VERIFIED FACT | Supported by an official or directly inspectable source | Citation (SOURCE_ID + access date + locator) | [VERIFIED, S002, 2026-11-21, L21] |
| INDEPENDENTLY VERIFIED FACT | Confirmed through multiple credible sources or independent reproduction | Two channels or reproduction (V3) | [INDEP-VERIFIED, S001+S014, 2026-11-21] |
| TECHNICAL HYPOTHESIS | A plausible approach awaiting validation | Named mechanism + what would confirm/refute it | [HYPOTHESIS, H-xxx, confirm-by: P09] |
| ASSUMPTION | An unverified premise used for planning | Named owner + why planning needs it | [ASSUMPTION, plan-input, revisit: P02] |
| EXPERIMENTALLY VALIDATED | Demonstrated through a reproducible execution or benchmark | Command + environment + output artifact reference | [EXP-VALIDATED, run log path, date] |
| REJECTED | Found unsuitable; reason documented | Evidence that justified rejection | [REJECTED, reason, evidence] |

## Worked examples from P01 Task 1

- "RWX runs have no network access, 2 cores, 4 GB memory, 3 minutes for the whole batch"
  -> [VERIFIED, S002, 2026-11-21, L32].
- "Each track winner receives $5,000, winner takes all" -> [INDEP-VERIFIED, S001 + S014
  (LinkedIn post via search), 2026-11-21].
- "RWX practice leaderboard currently shows a best visible score of 149.7 s"
  -> [VERIFIED, S002 snapshot, 2026-11-21 07:25-07:35 UTC window only; volatile].
- "Evaluation machines use CPUs whose single-core speed resembles our M4 Pro"
  -> [ASSUMPTION — no evidence; revisit P02; currently unmotivated].
- "A coverage-map-based selector can beat the starter baseline on the 30 sample
  commits" -> [TECHNICAL HYPOTHESIS, confirm-by: local scorer run, P09].

## Prohibited practices

1. Fabricating results, sources, quotes, or numbers — absolute.
2. Presenting a hypothesis as an established result, in any summary, ever.
3. Quoting leaderboard data without its capture window.
4. Stripping classification labels when condensing records.
5. Mental arithmetic for decision-relevant numbers (V10).
6. Claiming a file, snapshot, download, or ZIP exists before it has been created and
   verified (this includes the P01 ZIP itself).

## Promotion and demotion paths

ASSUMPTION -> VERIFIED: evidence lands with citation.
TECHNICAL HYPOTHESIS -> EXPERIMENTALLY VALIDATED: reproducible run with saved output.
TECHNICAL HYPOTHESIS -> REJECTED: counter-evidence with citation and reason.
VERIFIED -> STALE: event-time passed without re-check; must be re-verified before use.
Anything -> REJECTED for fabrication risk: immediate quarantine and orchestrator note.

## Confidence language in records

Use: "the page states", "the snapshot captured", "two sources agree", "plausible but
unverified", "estimated by script X". Do not use: "clearly", "obviously", "everyone
knows", "it is well known that".
