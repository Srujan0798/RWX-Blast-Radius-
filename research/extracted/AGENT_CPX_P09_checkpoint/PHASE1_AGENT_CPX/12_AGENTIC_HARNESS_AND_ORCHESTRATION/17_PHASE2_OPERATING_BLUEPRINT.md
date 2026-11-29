# 17 — Phase 2 operating blueprint
Agent CPX · P06 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

This blueprint is executed only when the central orchestrator opens Phase 2. P06 builds nothing on the team Mac. Times below are relative to the Phase 2 start **S**.
- Cutoff: Sun 22 Nov 16:00 UTC. Planned freeze: Sun 10:00 UTC (P04).
- **Latest S: Sat 19:15 UTC** with D-40, or Sat 18:00 UTC without it (E-P6-3).

## Step 1 — T0 (S+0:00 → S+0:30, A1 + human)
Run the T0 table from P04 file 14, plus these P06 checks:

| # | Check | Pass |
| --- | --- | --- |
| 1 | `claude --version` and `codex --version` recorded | versions in `ops/t0_report.md` |
| 2 | a test subagent with `isolation: worktree` creates and removes a worktree; with depth 1, `Agent` is not offered to it | observed |
| 3 | the guard hook blocks a write to `kit/x` (exit 2) | blocked, logged |
| 4 | sandbox: `touch ~/sandbox-probe` fails; `curl --noproxy '*' https://example.com` fails (S-135 self-test) | both fail |
| 5 | `~/.claude/skills`, `~/.agents/skills` empty; no plugins (`/plugin` list) | empty |
| 6 | `codex exec` in read-only mode returns a review of a 10-line diff | one round-trip |
| 7 | memory: Activity Monitor with Docker VM up + 1 full sqlglot run → record peak (E-P6-4 says ≈ 2.1 GB on x86) | number recorded |

Any failure triggers the fallback in P04 file 14, recorded in `ops/t0_report.md`. **No silent workaround.**

## Step 2 — N0 control plane (S+0:30 → S+1:15, A1)
Create these files, copying from this dossier where marked:

| File | Content | Source |
| --- | --- | --- |
| `CLAUDE.md` (+ `AGENTS.md` symlink or copy) | ≤ 120 lines: mission, product boundary, ownership table, the 5-line return, 4 Karpathy-style rules in our words, "tests decide", link to DECISIONS.md | 04, 05 S04, 09 |
| `.claude/settings.json` | the sketch in 12 | 12 |
| `.claude/hooks/guard.py`, `log_event.py` | 06 C spec; guard reads the active card's `outputs` from `ops/taskgraph.json` | 06 |
| `.claude/agents/a3.md … a7.md` | template in 04 | 04 |
| `.claude/skills/` + `.agents/skills/` | 4 Superpowers copies (verify blob hashes) + 4 own skills | 06 A |
| `ops/taskgraph.json` | `evidence/phase2_taskgraph.json` with **N4 owner → A5, review → A3** (D-40) | 11 |
| `tools/taskgraph.py` | copy (dev only; `.dockerignore`d) | E-P6-3 |
| `.dockerignore` + CI `boundary` job | 15 | 15 |

Acceptance: `python3 tools/taskgraph.py ops/taskgraph.json <registry>` exits 0, and check 3 passes again under the final settings.

## Step 3 — run the DAG (S+1:15 → S+14:45)
Order and parallelism follow the validator. At most 3 workers run at a time; bold nodes are on the critical path.

| Window (CPM earliest) | Stream 1 | Stream 2 | Stream 3 |
| --- | --- | --- | --- |
| S+1:15–2:15 | **N1** A7 scaffold → **N2** A1 contracts | N13 A5 determinism (from S+1:45) | — |
| S+2:15–4:45 | **N3** A3 static maps | N4 A5 coverage run (D-40), then N10 prep | N5 A6 corpus (to S+5:45) |
| | N14 A3 after N3 (slack 7 h) | N15 A7 I/O (slack 1.5 h) | N7 A4 packer (slack 4.5 h) |
| S+4:45–7:45 | **N6** A4 rules | A7 docs (README/COMPLIANCE drafts) | N5 continues |
| S+7:45–9:15 | **N8** A6 eval harness | N10 A5 x64 CPU (after N8) | — |
| S+9:15–9:45 | **G1** A2 + adversarial loop | | |
| S+9:45–12:45 | **N9** A4 refinements | N10 completes | N11 only if slack (optional) |
| S+12:45–13:15 | **G2** practice submission (human approves) | | |
| S+13:15–14:45 | **N12** final pick, then **G3** cross-family review | | |

Per node, A1 runs the 14-step loop (08):
1. Mark the node `ready`, then dispatch the subagent with its card.
2. When it returns, run the acceptance command and get review from someone other than the owner.
3. Merge to `main`, mark it `done` and append the events.
4. Re-run the validator.

## Step 4 — gates (non-negotiable)
| Gate | Pass condition | On fail |
| --- | --- | --- |
| G1 | 0 held-out misses for the base candidate; compliance review of each map type vs 08/06; determinism list from N13 reviewed (incl. `test_generator_memory`, R-38) | no refinements start; A1 re-plans |
| G2 | practice score + misses recorded with UTC time; budget ≥ 1 submission left | revert to the last G1 tag |
| G3 | other-family review of the final diff + COMPLIANCE.md, 0 open findings; boundary test green | the human lead decides; never auto-submit |

## Step 5 — daily hygiene
- `git worktree prune` after each merge.
- Prune Docker images after G2.
- Append `ops/costs.csv` after each scripted run.
- Update the reliability ledger at each gate (13).

## What not to do in Phase 2
- No agent teams, plugins, MCP servers, graph engines or memory plugins.
- No debate rounds or majority votes.
- No new skill without A1 approval.
- No `claude -p` without `--bare` inside third-party trees.
- No code from the kit is executed.
- Nothing from the dev layer enters the image.
