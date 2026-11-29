"""Builds 05_THIRTY_SKILL_ACTIVATION_MATRIX.csv deterministically from
   - E-P6-2 probe JSON (pinned commit, hooks, MCP, npm lifecycle, licence file)  [measured]
   - P04 10_.../02_THIRTY_SKILL_AUDIT.csv (P04 verdict)                           [P04 record]
   - the P06 decision table below                                                  [P06 judgement, rationale per row]
Usage: python3 build_skill_activation.py  (run from 12_AGENTIC_HARNESS_AND_ORCHESTRATION/)
"""
import csv, glob, json

probe = {r["n"]: r for r in json.load(open("evidence/E-P6-2_skill_repo_probe.json"))["repos"]}
p04 = {int(r["n"]): r for r in csv.DictReader(open(glob.glob("../10_*/02_THIRTY_SKILL_AUDIT.csv")[0], newline=""))}

NONE = ("-", "never loaded", "-", "-", "-", "no access")
# n: (p06_status, owner_agent, environment, activation_condition, input, output, permissions, acceptance, rationale)
D = {
 1: ("ADAPT-COPY", "A4 A6 A7 (TDD, debugging, verification); A1 (writing-plans)",
     "copied into <repo>/.claude/skills/ and .agents/skills/ (Claude Code, Codex, Grok read these paths)",
     "loaded by description match only (progressive disclosure); tdd = task writes product or test code; systematic-debugging = an acceptance test fails; verification-before-completion = before any status->review; writing-plans = A1 decomposes a DAG node",
     "task card + failing test or spec", "red-green commit pair; root-cause note; verification log in the task comment",
     "text only: no hooks, no scripts, no plugin install, no SessionStart injection",
     "copied blob hash = upstream blob at 22f0b463 (MIT, attribution kept); skill listed by /skills at T0",
     "Copy 4 SKILL.md files, not the plugin: the plugin's SessionStart hook injects using-superpowers on startup|clear|compact (E-P6-2), which competes with our CLAUDE.md. Blobs: tdd 46838cc9, debugging 62fc752a, verification 7d45333c, writing-plans 4cf0275d. using-git-worktrees and subagent-driven-development are not copied: worktrees come from the harness (isolation: worktree) and dispatch is owned by the control plane (10)."),
 2: ("IGNORE",) + NONE + ("", "Duplicates #1; a second methodology adds conflicting instructions (P04, unchanged)."),
 3: ("REJECTED",) + NONE + ("", "1,089 SKILL.md and hooks on 8 events (E-P6-2): violates 'do not activate all skills'; unchanged from P04."),
 4: ("PATTERN", "all coding agents", "4 rules re-authored in our own words inside CLAUDE.md / AGENTS.md (<= 15 lines)",
     "always (part of the project memory file, not a skill)", "-", "-", "text only",
     "CLAUDE.md stays < 200 lines (official guidance, S-133)",
     "No root LICENSE in the repo (E-P6-2) -> do not copy text; re-state the ideas (think before coding, simplicity, surgical changes, goal-driven verification). Changed from P04 ACTIVATE: same effect, no licence ambiguity."),
 5: ("PATTERN", "A2", "review checklist line in our rwx-review skill", "A2 review of a diff", "diff", "review findings", "text only",
     "each finding cites a test or a rule",
     "Changed from P04 ADAPT: the plugin injects a mode via hooks on SessionStart, SubagentStart, UserPromptSubmit and PreToolUse (E-P6-2); per-prompt injection makes instructions non-deterministic. Keep only the 'remove code, do not add' review lens."),
 6: ("IGNORE",) + NONE + ("", "Overlaps #1 (P04, unchanged)."),
 7: ("REJECTED",) + NONE + ("", "No reverse-engineering target; npm 'prepare' script (E-P6-2)."),
 8: ("ACTIVATE", "A3 only", "Mac dev host, `uv tool install graphifyy==0.9.114` (PyPI) then AST mode; never in CI image or product",
     "N3 only, and only after the T0 check E-P4-6 passes (node/edge counts equal the sandbox build)",
     "sqlglot@eb11aec read-only", "devmaps/graphify/ (gitignored, never shipped)",
     "read sqlglot; write devmaps/ only; no network after install; no LLM extraction mode",
     "E-P4-6 equal counts; product maps still come from our stdlib builder",
     "Kept from P04, now gated: a cross-check aid, not a dependency. Repo has 0 SKILL.md (CLI tool, E-P6-2)."),
 9: ("REJECTED",) + NONE + ("", "No web-reading task in Phase 2."),
 10: ("REJECTED",) + NONE + ("", "LLM-derived edges are non-deterministic; PostToolUse + SessionStart hooks and npm prepare (E-P6-2)."),
 11: ("REJECTED",) + NONE + ("", "Out of domain; npm postinstall (E-P6-2)."),
 12: ("REJECTED",) + NONE + ("", "Social chatter is not evidence."),
 13: ("PATTERN", "A2", "release/review checklist text re-authored into rwx-review", "G1/G2/G3 reviews", "diff + COMPLIANCE.md", "sign-off record",
     "text only; gstack browser binary not installed", "checklist items map to 08/06 rules",
     "P04 ADAPT narrowed: 71 SKILL.md (E-P6-2); only the review-checklist idea is used."),
 14: ("IGNORE",) + NONE + ("", "Terse mode can drop evidence labels; SessionStart hook (E-P6-2)."),
 15: ("REJECTED",) + NONE + ("", "Hooks on 10 events + 4 MCP files (E-P6-2); git dossier is the memory of record (09)."),
 16: ("OPTIONAL-OFF", "A5", "Mac dev host, only if activated", "only after a measured context overflow from test logs (> 20 % of a context window in one tool result), recorded as an incident",
     "pytest output", "compressed tool output", "PreToolUse hook would sit in the tool path -> requires A1 approval (D-36)",
     "A/B on 3 identical tasks: same pass/fail, fewer tokens",
     "Savings of 21-57 % are self-reported in its README, not verified. Our first remedy is `pytest -q -rf` plus a 40-line summariser."),
 17: ("REJECTED",) + NONE + ("", "Process overhead; P04 noted archived/moved."),
 18: ("REJECTED",) + NONE + ("", "Heavy process; roles already defined (P04 file 04). LICENSE file says MIT (P04 API said NOASSERTION) - verdict unchanged."),
 19: ("REJECTED",) + NONE + ("", "No UI."),
 20: ("REJECTED",) + NONE + ("", "No UI."),
 21: ("IGNORE",) + NONE + ("", "#24 is enough."),
 22: ("REJECTED",) + NONE + ("", "No UI; hooks on PostToolUse, SessionStart, Stop (E-P6-2)."),
 23: ("REJECTED",) + NONE + ("", "No deck deliverable."),
 24: ("ON-DEMAND", "A7", "copied SKILL.md under .claude/skills/diagram-design (MIT)", "only when a docs task asks for an architecture SVG",
     "architecture text", "docs/*.svg committed", "text only", "SVG renders; not referenced by the Dockerfile",
     "Kept from P04 ADAPT; docs only."),
 25: ("REFERENCE", "A1", "read the format only", "when authoring our 4 project skills", "-", "-", "read-only",
     "our skills pass the agentskills.io name/description limits (S-136)",
     "No root LICENSE; per-skill LICENSE.txt files differ (E-P6-2) -> never copy, only follow the format."),
 26: ("REJECTED",) + NONE + ("", "Out of domain; AGPL-3.0 (E-P6-2)."),
 27: ("REJECTED",) + NONE + ("", "Out of domain; PreToolUse hook and npm prepare (E-P6-2)."),
 28: ("REJECTED",) + NONE + ("", "Docs must stay literal."),
 29: ("IGNORE",) + NONE + ("", "Style only; SessionStart hook (E-P6-2)."),
 30: ("REJECTED",) + NONE + ("", "Out of domain."),
}

cols = ["skill_id", "skill", "repo", "pinned_commit", "commit_date", "licence_file", "p04_verdict", "p06_status",
        "changed_vs_p04", "owner_agent", "environment", "activation_condition", "input", "output", "permissions",
        "acceptance", "hook_events_found", "mcp_files", "npm_lifecycle", "skill_md_count", "rationale", "evidence"]
with open("05_THIRTY_SKILL_ACTIVATION_MATRIX.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(cols)
    for n in range(1, 31):
        r, q, d = probe[n], p04[n], D[n]
        status, owner, env, cond, inp, outp, perm, acc, why = d
        changed = "yes" if (q["verdict"], status) not in {("IGNORE", "IGNORE"), ("REJECTED", "REJECTED"),
                                                           ("ACTIVATE", "ACTIVATE"), ("REFERENCE", "REFERENCE")} else "no"
        w.writerow([f"S{n:02d}", r["skill"], r["url"], r["commit"][:12], r["commit_date"][:10],
                    (r["license_file_head"] or "NONE (no root LICENSE file)").strip()[:40], q["verdict"], status, changed,
                    owner, env, cond, inp, outp, perm, acc or "-", ";".join(r["hook_events"]) or "-", len(r["mcp_files"]),
                    ";".join(r["npm_lifecycle"]) or "-", r["skill_md_count"], why, "E-P6-2; P04 02_THIRTY_SKILL_AUDIT.csv"])
print("ok")
