# 12 — Security and permission model
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

Two goals:
1. **Competition compliance.** P02 rules: no patch-to-failure lookup (08/06), and the starter archive is never executed.
2. **Engineering safety.** No silent overwrites, no secret leaks, no destructive actions without approval.

Every setting below is OFFICIALLY DOCUMENTED. None has been tested on the team Mac yet (T0).

## Project settings sketch (`.claude/settings.json`, keys from S-134, S-135)
```json
{
  "permissions": {
    "disableBypassPermissionsMode": "disable",
    "deny": [
      "Edit(./kit/**)", "Write(./kit/**)", "Bash(./kit/*)", "Bash(python* kit/*)",
      "Read(~/.ssh/**)", "Read(~/.aws/**)", "Read(./.env)",
      "Bash(git push * main*)", "Bash(git push --force*)", "Bash(rm -rf *)",
      "Bash(curl *)", "Bash(wget *)", "Bash(pip install *)", "Bash(npm install *)"
    ]
  },
  "sandbox": {
    "enabled": true,
    "failIfUnavailable": true,
    "allowUnsandboxedCommands": false,
    "filesystem": { "denyRead": ["~/.ssh", "~/.aws"] }
  },
  "env": {
    "CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS": "3",
    "CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH": "1",
    "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1"
  }
}
```
- The exact rule-matching semantics are verified at T0 by trying each denied action once.
- `failIfUnavailable` is set because, by default, Claude Code "runs commands without sandboxing" when the sandbox can't start (S-135).
- `git push … main` is denied to **every** agent session, A1 included. The push to `main` is typed by the human lead after A1's merge decision, which keeps a human in the integration path.
- The setup task (N0) runs with a temporary allowlist for PyPI/GitHub, and the allowlist is then removed.

## Boundaries
| Concern | Control | Residual risk |
| --- | --- | --- |
| Agent permission boundaries | role-specific `tools:`; reviewers get Read/Grep/Glob only; Codex reviewer runs `codex exec` with the read-only sandbox (S-146) as a **separate process**, because Codex subagents inherit parent permissions (S-147) | the CC sandbox covers **shell only**; file tools, MCP and hooks run outside it (S-135) → the guard hook covers file tools |
| Workspace isolation | worktree per task (S-130); E-P6-4 measured 17.4 MB / 0.14 s per worktree | worktrees share `.git` objects; a malicious `git` command could affect others → `git push --force` denied |
| Branch isolation | `agent/<task-id>` branches; `main` protected (GitHub branch protection); only A1 merges | — |
| File ownership | `outputs` paths per card; F6 at plan time; guard hook at write time | Bash writes could bypass path checks → sandbox `allowWrite` limited to the worktree |
| Shared resources | resource tokens (10): test runs, Docker builds, model sessions | manual in Phase 2 |
| Secrets | no secrets in the repo; API keys in the macOS keychain or env only; `Read(./.env)` denied; `~/.ssh`, `~/.aws` denied | the default sandbox read policy allows them unless denied (S-135) |
| External network | sandbox proxy with empty allowlist after setup (S-135); **product runs with `--network none`** (08/07) | web reading by A1 for research is done in the main session, outside worker sandboxes |
| Dependency pinning | `requirements-dev.txt` with hashes for dev tools; **product has 0 third-party runtime deps** (D-26); skills pinned by blob hash (06) | — |
| Command execution safety | deny list above; `--bare` for any `claude -p` in third-party trees (S-138) | — |
| Destructive actions | `rm -rf`, force push, branch delete, `git reset --hard` on main → denied or A1-only | — |
| Human approval gates | see the table below | — |
| Failure rollback | tag at each gate; revert to the last passing tag; worktrees are disposable | — |
| Reproducible logs | events.jsonl + eval JSON + costs.csv in git | CC transcripts are local only |
| Supply chain (skills/plugins) | no plugins; text-only skills; reviewed copies; repos with hooks/npm lifecycle scripts rejected (E-P6-2 found npm `prepare`/`postinstall` in REA, Understand Anything, Career Ops, HyperFrames, Headroom docs) | — |

## Actions that require central approval (A1 + human lead)
| Action | Approver |
| --- | --- |
| change to shared architecture (contracts/, DECISIONS.md, CLAUDE.md) | A1 |
| merge to `main` | A1 (after tests + reviewer ≠ owner) |
| adding a skill, hook, plugin, MCP server, dependency or model | A1 |
| any network enablement after setup | A1 |
| practice submission (budget ≤ 29) | A1 + human |
| final commit choice and submission | **human lead** (A1 recommends; G3 sign-off) |
| anything touching the competition kit beyond reading published docs | **forbidden** (P02) |
| any technique in compliance classes P1–P5 (08/06) | **forbidden** (P4/P5 treated as prohibited) |

## Compliance enforcement inside the workflow
- `rwx-compliance-check` skill (06) and the G1/G3 reviews check every map type against 08/06.
- A CI test (15) fails the build if the image contains dev-layer files or any data keyed to patch content (D-34).
- Agents never see a scorer ground-truth mapping that could be memorised. The held-out corpus is generated by us (N5), never derived from the scorer.
