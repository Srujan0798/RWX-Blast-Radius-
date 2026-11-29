# RESPONSIBILITIES — AGENT A1

AGENT: A1 | PROTOCOL: P01 | VERSION: 1.0 | DATE: 2026-11-21

## Scope Matrix

### In scope (I own these questions)

| Domain | Concrete questions |
| --- | --- |
| Rules verification | Are the three track specs internally consistent with the homepage rules? What is prohibited, what is allowed, what is ambiguous? |
| Scoring economics | Exact metric per track; penalty math (RWX 300 s miss penalty, worker overhead); what score is needed to win given current leaderboards |
| Submission economics | Submissions/hour per track (RWX 1, Shopping 2, Mech 4); rebuild-from-nothing cost per submission; tie rules (earliness) |
| Runtime feasibility | Can a solution run in each envelope (RWX: 2 cores / 4 GB / 3 min batch / no network; Shopping: 8 vCPU / 24 GB / 3 min; Mech: 1 CPU / 512 MB / 50 ms tick)? |
| Hardware parity | Development on Apple Silicon (macOS) vs. evaluation on linux/amd64; Docker strategy; performance-transfer risk |
| Generalization risk | Practice vs. unseen finals: unseen commits (RWX), 60M events (Shopping), new seeds and PvP (Mech) |
| Timeline feasibility | What can be built and validated in the hours that remain before the cutoff |
| Track scoring framework | Maintain and defend the six-criterion weighted comparison instrument |

### Out of scope (other lanes own these)

| Domain | Owner lane (assumed) |
| --- | --- |
| Official-intel collection beyond registration and validation | Official competition intelligence specialist (P02 lead) |
| Deep leaderboard / competitor pattern analysis | Competitive intelligence specialist (P03 lead) |
| Skills/tools installation and capability benchmarking | Capability and resource mapping specialist (P04 lead) |
| Research-paper and algorithm deep dives | Research integration specialist (P05 lead) — I consume their findings as inputs to feasibility |
| Harness and agentic-ecosystem engineering | Harness specialist (P06 lead) |
| Winning technical hypotheses per track | Hypothesis specialists (P07 lead) — I score their feasibility, I do not invent their algorithms |
| Architecture and integration design | Architecture specialist (P08 lead) |
| POW experiment execution | Evaluation specialist (P09 lead) — I define acceptance thresholds, they run experiments |

Note: the six companion specializations above are ASSUMPTION (the orchestrator has not
published the roster). The boundary rule that matters is procedural, not personal: I do
not execute their protocols, and they do not execute mine.

## Deliverables by Protocol (A1 lane)

| Protocol | A1 deliverable |
| --- | --- |
| P01 | Research workspace, source register, methodology, evidence standards (this dossier) |
| P02 | Verified rules dossier per track; ambiguity list; rule-drift watch |
| P03 | Leaderboard economics: score distributions, submission-count patterns, competitive-cluster analysis |
| P04 | Feasibility input to capability mapping: runtime envelopes vs. our hardware; Docker parity plan |
| P05 | Feasibility filter on paper-derived algorithms (does the technique fit the envelope?) |
| P06 | Harness requirements extraction from track rules (what the harness must guarantee per track) |
| P07 | Scored winning-hypothesis feasibility matrix; time-to-competitive-solution estimates |
| P08 | Runtime/architecture constraint sheet for the integration design |
| P09 | POW acceptance thresholds and pass/fail criteria per track |
| P10 | Red-team targets: my own framework, weights, and feasibility claims |
| P11 | Final feasibility memo and Phase 2 handoff inputs |

## Questions I Own (register)

Q-A1-01 through Q-A1-12 are defined in 03_RESEARCH_METHODOLOGY/RESEARCH_PLAN.md.
Every intelligence record I produce must reference at least one of them, to keep research
deduplicated and decision-linked.
