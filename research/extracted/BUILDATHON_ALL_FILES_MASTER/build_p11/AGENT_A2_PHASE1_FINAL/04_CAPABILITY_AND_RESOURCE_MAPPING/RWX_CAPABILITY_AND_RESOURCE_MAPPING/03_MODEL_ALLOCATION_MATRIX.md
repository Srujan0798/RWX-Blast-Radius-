# 03 — MODEL ALLOCATION MATRIX

P04 FILE 03 | AGENT A1 | 2026-11-21 | Rule: no invented benchmarks, no assumed universal superiority (P04 Section 6). Tiers are functional (fast/standard/premium) and assigned by task class, tool-use need, context need, frequency, and review requirement.

## 1. Verified model access inventory

| Model source | Evidence class | Note |
| --- | --- | --- |
| Orchestrating model (this coordination environment, GLM family via Z.ai) | VERIFIED AVAILABLE | Operating now; produced P01-P04; final authority for synthesis |
| Task-subagent routing tiers in this environment (fast / standard / premium) | VERIFIED AVAILABLE | Seven parallel investigations executed this cycle via subagents; tiers selectable per task |
| z-ai SDK utilities (LLM chat, image search/generation, ASR/TTS, browser automation) | VERIFIED AVAILABLE (dev-time utilities) | Present in this environment's skill catalogue; used for evidence collection, never for product |
| Principal-stated cloud/API-backed high-capability models on the MacBook | VERIFIED FACT (principal-stated, HARDWARE_CONTEXT convention) | Concrete API inventory to be listed by the principal at Phase 2 bootstrap |
| GPT API, Claude API (incl. Claude Code subscription routing), Kimi, Grok | PUBLICLY AVAILABLE / access UNTESTED | Exist publicly; no access established or claimed by A1 |
| DeepSeek official Anthropic-compatible endpoint (`api.deepseek.com/anthropic`, documented model mapping to deepseek models) | PUBLICLY AVAILABLE / access UNTESTED | Verified documented (R4, official api-docs); usable as a cost-tier backend IF the principal supplies a key; no key assumed |
| Local models on M4 Pro (24 GB) | REJECTED for this sprint | No CUDA/heavy local training assumed (principal constraint); sqlglot-scale tasks need no local inference |

## 2. Task classification and routing

### HIGH-INTELLIGENCE TASKS (premium tier; council where stakes are total-loss)

| Task | Tool use? | Context need | Frequency | Review |
| --- | --- | --- | --- | --- |
| Overall selector architecture; build/run phase split | Yes (reads dossier) | Full P02/P03 context | 1-2 sessions | Council: 2 independent drafts + adjudication |
| Selection-policy risk calibration (skip thresholds vs P(miss)*300) | Yes (economics file) | Score economics + kit ground truth | 2-3 sessions | Council |
| Unseen-change-kind rule design (final = broader kinds) | Yes (mutant set) | Sample kinds + synthetic kinds | 2 sessions | Council |
| Audit-boundary judgment (banned-table gray zone; derivation chains) | Yes (rules verbatim) | Rules + maps provenance | 1-2 sessions | Council; P10 red-team |
| Adversarial evaluation (red team of omission rules) | Yes | Current rule set | 2 sessions | Independent from author |
| Difficult debugging (non-determinism, packing anomalies, parity drift) | Yes | Repro + logs | As arising | Single senior pass |

### MEDIUM-TIER TASKS (standard tier)

| Task | Tool use? | Context need | Frequency | Review |
| --- | --- | --- | --- | --- |
| Bounded implementation: map generators, closure code, LPT packer, replay harness | Yes | Task-scoped briefs | ~10-20 tasks | Senior reviewer pass (AG-4 gate) |
| Documentation extraction (rules -> checklist tables) | Yes | Source docs | ~5 | Spot-check |
| Test creation (unit + synthetic mutant patches) | Yes | Contract + kinds | ~5-8 | Coverage check |
| Static reports (dossier files, ledgers) | Yes | Ledger conventions | Continuous | Placeholder scan |
| Repetitive code analysis (per-test import scans, fixture detection) | Scripted, not model | - | Batch jobs | Arithmetic verifier |

### LOW-COST EXECUTION (fast tier)

| Task | Tool use? | Frequency | Review |
| --- | --- | --- | --- |
| Formatting, file organization, CSV rows, manifest regeneration | Yes | Continuous | Automated scans |
| Simple transformations (JSON->CSV, snapshots) | Yes | Continuous | Automated |
| Mechanical validation (placeholder scan, structure check) | Scripted | Each gate | Script output |

## 3. Routing rules (operational)

1. Default = standard tier for anything with a bounded brief; escalate to premium on:
   policy/risk/audit content, unresolved inter-agent conflict, or a failed review.
2. Downshift anything mechanical; scripts beat model calls wherever arithmetic is
   involved (V10: all arithmetic by code).
3. Council sessions: independent premium agents produce separate proposals FIRST;
   the orchestrator adjudicates with logged reasons; NO majority voting (Mode 1 rule).
4. Model routing inside Claude Code on the MacBook follows the same table via its
   model-selection config (aliases verified by R4); the DeepSeek Anthropic-compatible
   endpoint is the designated cheap-tier fallback IF a key is provided (UNTESTED).
5. Frequency estimate for the whole sprint: ~4-6 council sessions, ~15-25 standard
   tasks, continuous low-tier upkeep - consistent with the ~29 h clock.

## 4. Explicit non-claims

No model benchmark numbers are asserted anywhere in this file. Tier assignments are
inferences from observed task performance in this protocol's execution plus vendor
positioning; they are revisable at any integration gate without ceremony (new ledger
entry if a change is decision-relevant).
