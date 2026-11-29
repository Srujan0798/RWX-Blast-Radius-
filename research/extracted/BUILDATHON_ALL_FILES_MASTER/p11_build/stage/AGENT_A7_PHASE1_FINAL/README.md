# BUILDERS BUILDATHON 2026 — PHASE 1 FINAL INTELLIGENCE PACKAGE

Protocol: **P11 — Final Intelligence Consolidation, Architecture Approval & Phase 2 Handoff**
Track (locked, do not reopen): **RWX — Blast Radius**
Target repository: **sqlglot @ `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`**
Agent ID and role: see `MANIFEST.json` and `00_AGENT_PROFILE/IDENTITY.md`.
Authority: Central Protocol Orchestrator. Each agent packaged its own archive under its own ID.

---

## Provenance and honesty banner (read first)

This archive is the P11 consolidation of protocols P01–P10 into one implementation-ready
package. It has **two layers**:

1. **The original Phase 1 dossier** — preserved verbatim at
   `01_PROTOCOL_HISTORY/ORIGINAL_DOSSIER/` (228 files, its own MANIFEST.json and quality gates),
   including the **official starter kit** at
   `02_OFFICIAL_COMPETITION_INTELLIGENCE/OFFICIAL_STARTER_KIT/` (SCORING.md, score.py — the
   official local scorer, tests.json, sample answers, Dockerfile/Makefile, starter selector),
   the timestamped **leaderboard captures** (225 teams, best 131.5 s), the P02-era ambiguity
   register, and the full P10 red-team dossier (17 files). The protocol snapshot zips
   (`01_PROTOCOL_HISTORY/ORIGINAL_PROTOCOL_SNAPSHOTS/`) preserve the dossier's version history,
   and `ORIGINAL_BLUEPRINT/` preserves the early design document.
2. **The P11 consolidation layer** — this package's own documents (sourcebook, scoring model,
   architecture, handoff, registers), written to be executable without conversation history.
   Where the two layers differ, **the original dossier is authoritative**; P11-layer
   corrections are logged transparently (`02_.../COMPETITION_SOURCEBOOK.md` §11), never
   silently applied to history.

Key properties: every major claim carries an evidence class (VERIFIED FACT / VERIFIED
ARITHMETIC / RESEARCH-SUPPORTED / INFERENCE / HYPOTHESIS / UNRESOLVED / REJECTED — see
`12_SOURCE_AND_EVIDENCE/EVIDENCE_REGISTER.csv`); official facts were re-verified live on
2026-11-21; **no experiments or benchmarks were executed — desk arithmetic only**, and every
performance figure is tagged accordingly. Known residuals are declared in `COMPLETION_REPORT.md`.

## Answer map — the nine questions Phase 2 must be able to ask

| Question | Where this package answers it |
| --- | --- |
| WHAT WE KNOW | `02_OFFICIAL_COMPETITION_INTELLIGENCE/`, `03_COMPETITIVE_INTELLIGENCE/` (+ original dossier dirs 08_/09_) |
| WHAT WE HAVE VERIFIED | `12_SOURCE_AND_EVIDENCE/` (S/E registers), `02_.../SCORING_MODEL.md` [KIT anchors], `COMPLETION_REPORT.md` |
| WHAT WE PROPOSE TO BUILD | `07_WINNING_TECHNICAL_ARCHITECTURE/PRIMARY_ARCHITECTURE.md` (corrected INTEGRAL) |
| WHY WE PROPOSE IT | `07_.../ARCHITECTURE_DECISION_RECORD.md`, `02_.../SCORING_MODEL.md`, original 13_/14_/16_ |
| WHAT COULD FAIL | `13_DECISIONS_AND_RISKS/` + `10_ADVERSARIAL_AUDIT/` (+ original 16_ FMEA/verdict) |
| HOW TO IMPLEMENT IT | `11_PHASE2_ENGINEERING_HANDOFF/` (ENVIRONMENT_SETUP, IMPLEMENTATION_SEQUENCE, TASK_DAG) |
| HOW TO TEST IT | `11_.../BASELINE_REPRODUCTION.md`, `11_.../VALIDATION_GATES.md`, `09_EXPERIMENTAL_VALIDATION/` |
| HOW TO IMPROVE IT | `05_RESEARCH_AND_ALGORITHMS/`, `07_.../BACKUP_ARCHITECTURE.md`, original 15_/16_ experiment catalogues |
| HOW TO SUBMIT IT | `11_.../SUBMISSION_CHECKLIST.md`, `02_.../CONSTRAINTS.md` |

## Directory guide

| Directory | Contents |
| --- | --- |
| `00_AGENT_PROFILE/` | Agent identity, responsibilities, P01–P11 completion audit |
| `01_PROTOCOL_HISTORY/` | Per-protocol P01–P11 status + findings; `ORIGINAL_DOSSIER/` (verbatim P01–P10, 228 files); `ORIGINAL_PROTOCOL_SNAPSHOTS/`; `ORIGINAL_BLUEPRINT/` |
| `02_OFFICIAL_COMPETITION_INTELLIGENCE/` | Sourcebook, kit-verified scoring model, constraints, open questions, **OFFICIAL_STARTER_KIT/ (verbatim)** |
| `03_COMPETITIVE_INTELLIGENCE/` | Field analysis anchored on the 225-team timestamped snapshot |
| `04_CAPABILITY_AND_RESOURCE_MAPPING/` | Catalogue status (recovered 30-entry audit), tool/license audit, activation scoping |
| `05_RESEARCH_AND_ALGORITHMS/` | Verified shortlist (10 papers), algorithm notes with kit-corrected scheduler math |
| `06_AGENTIC_HARNESS_ARCHITECTURE/` | Nine-part operating architecture, dev-vs-product separation |
| `07_WINNING_TECHNICAL_ARCHITECTURE/` | PRIMARY = corrected INTEGRAL (A–O), BACKUP = SENTINEL+PIVOT, ADRs, diagrams |
| `08_INTEGRATED_SYSTEM_DESIGN/` | Interfaces (ID-keyed artifacts), safety-wall fallback ladder |
| `09_EXPERIMENTAL_VALIDATION/` | Methodology, kit-verified anchors, experiment execution priority (none run) |
| `10_ADVERSARIAL_AUDIT/` | Attack-line map, corrections register (COR-01..12), this agent's verdict |
| `11_PHASE2_ENGINEERING_HANDOFF/` | Environment, inspection status, baseline reproduction, sequence, allocation, gates, task DAG, submission checklist |
| `12_SOURCE_AND_EVIDENCE/` | SOURCE_REGISTER.csv, EVIDENCE_REGISTER.csv, LICENSE_AUDIT.md |
| `13_DECISIONS_AND_RISKS/` | DECISIONS.md, RISKS.md, FMEA.csv, DISAGREEMENTS.md |

## Integrity verification

```bash
sha256sum -c SHA256SUMS.txt        # from inside AGENT_<ID>_PHASE1_FINAL/
python3 -c "import json; m=json.load(open('MANIFEST.json')); print(m['files_total'], 'files')"
```

`MANIFEST.json` checksums every file except itself and `SHA256SUMS.txt` (validated by
presence); packaging results are in `01_PROTOCOL_HISTORY/P11/PACKAGING_LOG.md`.

## Scope lock (per P11 §2)

Track selection is closed: **RWX — Blast Radius only**. The original dossier's P02-era
directory preserves other-track specs as historical provenance from the selection phase; they
are not alternatives and are not treated as such anywhere.
