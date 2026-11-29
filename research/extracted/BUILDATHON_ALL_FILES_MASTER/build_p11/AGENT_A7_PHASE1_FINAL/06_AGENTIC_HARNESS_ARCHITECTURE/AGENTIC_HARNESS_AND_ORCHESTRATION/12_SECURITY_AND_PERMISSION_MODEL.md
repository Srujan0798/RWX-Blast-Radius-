# 12 — SECURITY AND PERMISSION MODEL

P06 FILE 12 | AGENT A1 | 2026-11-21 | Protocol Section 8 executed with verified mechanics (S041/S046).
Principle: deny-first, least privilege per lane, machine-enforced where possible, and every dangerous
capability either disabled, allowlisted, or gated behind central approval.

## 1. Agent permission boundaries (per lane)

| Lane | permissionMode | Tools | Writes | Network |
| --- | --- | --- | --- | --- |
| AG-1 architecture | plan for proposals; default for edits | full minus Web (docs fetched on demand) | architecture docs + own worktree | none by default |
| AG-2 planner | default | full minus Web | TASK_GRAPH + own worktree | none |
| AG-3 research | default; read-only posture | Read/Grep/WebFetch(domain allowlist) + Bash(rg/ls/python) | research files only; no product code | official domains + arXiv/publisher allowlist |
| AG-4 reviewer | default (never bypass) | Read/Grep/Bash(rg, pytest, just) | review minutes + mutant tests ONLY | none |
| AG-5 maps | acceptEdits inside own worktree | full minus Web | map scripts + outputs | none |
| AG-6 selector | acceptEdits inside own worktree | full minus Web; no docker (uses just) | selector + tests | none |
| AG-7 harness | default | full minus Web; docker via just recipes only | harness + CI + ledger | CI via git push (protected branch) |
| Mechanical helpers | dontAsk (pre-approved only; auto-deny else) | fixed allowlist | designated dirs | none |

Verified mechanics used: deny rules win over allows in EVERY mode including bypassPermissions;
bare-tool deny removes the tool from context; rule syntax Bash(prefix *) / Read(path) /
WebFetch(domain:...) ; dontAsk auto-denies anything not pre-approved (CI-suited); sandboxed bash
confines writes + network with credential masking; project/local settings cannot elevate to auto or
bypass (mode resolution order verified).

## 2. Workspace, branch and file isolation

- One git worktree per lane (claude --worktree; verified first-class); .claude/worktrees/ gitignored;
  .worktreeinclude carries needed env files; cleanup inspects uncommitted work.
- Single-writer ownership matrix (file 04 Section 4) + protected paths: P01-P05 directories and
  ledgers are read-only for lanes; a PreToolUse deny hook enforces this mechanically (hooks verified
  to block pre-execution; hooks cannot approve critical-path removals - they deny, humans/orchestrator
  act).
- Hook caveat (verified, must-respect): repo-committed hooks run WITHOUT a trust dialog in -p/SDK
  sessions of any checkout; ${CLAUDE_PROJECT_DIR} stays at the main checkout (hooks must read cwd
  from input JSON to act on worktree artifacts). Our hook set lives ONLY in our repo settings and is
  reviewed as code (any hook change = DECISIONS-proposed entry).

## 3. Shared resources and merge discipline

- Append-only ledgers: proposals from any lane, merges only by the orchestrator (central authority
  owns shared architecture, integration branch, final project state, submission preparation).
- Integration branch protected with required status checks (verified mechanism: merge blocked until
  checks pass); concurrency group per lane (cancel-in-progress) keeps runs single-flight.

## 4. Secret handling (verified mechanics)

- Keys NEVER in the repo, dossier, briefs, or event log. Environment injection at session start only;
  settings `env` values reach EVERY subprocess (verified) - therefore no secrets in settings env
  either; use apiKeyHelper (vault-rotated short-lived keys, 5-min cache verified) or shell env exports
  outside the tree.
- Hooks and lane scripts skip .env, .git, key files (official hook guidance adopted as hard rule);
  sandbox credential masking ON; transcripts (plaintext, 30-day default) are a sprint-IP surface:
  cleanupPeriodDays tuned DOWN and a scrub before any handoff/ZIP.
- CI: repository secrets for the token; prefer OIDC workload identity federation (id-token: write)
  to avoid long-lived secrets (verified guidance). No third-party keys exist in Phase 1 (R-028).
- Breach rule: if a secret ever lands in the tree, it is ROTATED first, then cleaned, then logged
  (INCIDENT event + RISKS entry) - cleaning alone is never the response.

## 5. External network restrictions

- Dev lanes: default no network; AG-3 research allowlist only (official buildathon pages, arXiv,
  publisher/DOI resolvers, GitHub, PyPI); WebFetch domain rules encode the allowlist; sandbox network
  proxy allowlist as second layer.
- Product container: --network none (official RUN_FLAGS) - nothing in the product may fetch, ever
  (C-9); maps are committed, not downloaded.
- CI: official endpoints only; no third-party actions without registry review (supply-chain rule
  RES-01).

## 6. Dependency pinning and command execution safety

- Pinning: uv lock; requirements.lock (product); digest-pinned base image; marketplace plugin entries
  pinned sha/sha256 (file 06 Section 4). No floating tags anywhere executable.
- Command safety: dangerous command patterns denied by hook + permission rules (rm -rf /, git push
  --force to main, docker system prune, curl|bash outside recorded installers); installers run only
  from the registry (file 06 Section 7 procedure: record command BEFORE running); bash wildcards
  follow the documented prefix rule (Bash(git push *) style) since misplaced wildcards are a documented
  foot-gun.

## 7. Destructive action prevention and approval gates

| Action requiring CENTRAL approval | Gate |
| --- | --- |
| Any submission slot burn | just submit (guarded by g3+g5) + AG-4 sign-off recorded |
| Contract change (map schema, task schema, ledger conventions) | DECISIONS entry + downstream revalidation |
| Skill/plugin install | registry procedure file 06 Section 7 |
| Hook or permission-rule change | orchestrator-only edit + entry |
| Council convening | agenda + decision class (file 02 Mode 1) |
| Freeze-window work (last 3 h) | prohibited by g6 (D-021) |
| Deleting/rewriting protected P01-P05 material | forbidden (append-only; corrections are new entries) |

## 8. Failure rollback and reproducible logs

- Rollback: git revert on the lane branch; g7 restores last miss-free config; incident logged.
- Reproducible logs: JSONL event log + EXECUTION_HISTORY + stream-json captures + OTel counters +
  BENCHMARK_LEDGER; every gate result carries its command and inputs; transcripts retained short but
  event log retains everything decision-relevant (it is committed to git).

## 9. Residual risks accepted (cross-references)

- Hooks run with FULL user permissions (verified) - mitigated by reviewed hook code + no secrets in
  env + sandbox; residual R-026.
- bypassPermissions exists but is DISABLED for all lanes (default modes only); disableBypassPermissionsMode
  documented as the managed-settings lock if needed.
- Third-party content (web pages, skill bodies) enters agent context as instructions: prompt-injection
  mitigations = permission system (deny-first), command-injection detection, domain allowlists, and
  the AG-4 rule that unverified web content never becomes a threshold without verification (V-rules).
