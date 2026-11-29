# RESEARCH PLAN — AGENT_01

## Standing plan for P02–P11

| Phase | Question this seat answers | Output | Status |
|---|---|---|---|
| P01 | What is the workspace, the method, the standard? | this dossier | **DONE** |
| P02 | What do the official sources actually say? | `01_OFFICIAL_SOURCES/` + INTEL-001/002 | **LARGELY DONE** — all three track pages, all four kits, both rulebooks read; the source register is populated with retrieval times |
| P03 | Who is competing, and what does the board actually measure? | INTEL-006 | **DONE for the published top 50**; **OPEN**: the 1 M-vs-20 M scale question for Track B |
| P04 | What can we build with what we have? | `02_CAPABILITY_CONTEXT/HARDWARE_CONTEXT.md` | **DONE** for Track A; the Track A product is 5.1 MB inside a 20 MB cap |
| P05 | Which algorithms, and at what cost? | `research/blast_radius_research.md` §7 | **DONE** — a shortlist where each entry names its implementation cost, validation method and expected score effect, and where the ML family is **rejected on principle** |
| P06 | Which agent harness? | `research/harness_evaluation.md` | **DONE** — no framework; a ~250-line orchestrator over model CLIs; six transferable ideas borrowed, named |
| P07 | What wins on each track? | INTEL-001, INTEL-004, INTEL-005 | **DONE** — two+ technically distinct hypotheses per track, each with a falsification test |
| P08 | What is the integrated architecture? | `product/`, `BLUEPRINT.md` §10–12 | **DONE for Track A** — 3-layer impact graph, dual-layer boundary drawn, 21 execution calls |
| P09 | How do we know it works? | `harness/golden.py`, `brkit/oracle_run.py` | **DONE for the sample set** (0 misses on 30 commits); **OPEN**: the held-out set's ground truth, and the image never built under the scorer's flags (no Docker here) |
| P10 | Attack our own selection | INTEL-001 §"strongest argument against", RISKS R1–R10 | **DONE** — the red team forced three corrections, all adopted |
| P11 | Final selection and Phase 2 handoff | `REPORT.md`, `GOVERNANCE.md`, `BLUEPRINT.md` | **READY, CONDITIONAL** — gated on P09's two open items |

## The plan for the work that remains (in priority order)

1. **P4b — branch-coverage rebuild.** One 40-minute build; it attacks the single
   most expensive remaining commit (`2haz`, 36.8 s) by giving per-continuation-
   line attribution. Expected: that commit → ~7.5 s, sample total → ~200 s.
2. **P9 — the held-out set's ground truth.** `brkit/oracle_run.py` exists and
   is validated; it must be run over ≥ 25 of the 38 minted mutations to
   measure the *generalisation* gap, which is the only number that predicts
   the final.
3. **P12 — build the image and run it under the scorer's exact flags.** No
   Docker here; this must happen on the M4 Pro. It also produces the CPU
   seconds, which are charged to the score.
4. **P4c — pool correction, P9b — read the traps.** Both already understood
   and implemented; they are protocol calls so that the *next* agent does not
   rediscover them.
5. **The reader refinement for five commits** (`5y72`, `66ks`, `ary6`, `j6uz`,
   `rszg`) — the remaining precision work, worth roughly 70 s of the sample
   score.

## What this seat deliberately does NOT research

- The 30-skill catalogue in depth (Skills seat).
- Harness framework internals (Harness seat).
- Game AI and navigation (Game-Intelligence seat).
- The CSV dialect and the sessionisation algorithms in depth (Data-Engineering
  seat) — my use of Track B's rules is only to evaluate the *cliff*, not to
  implement the pipeline.

## How this seat avoids duplicating other seats

Before researching a question, this seat checks whether another seat owns it
(`RESPONSIBILITIES.md` exclusion table). Where the answer is needed but not
owned, it is requested from the owning seat rather than re-derived.
