"""Append the P06 rows to the cumulative ledgers (idempotent; earlier rows untouched)."""
import csv, hashlib, io, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
F12 = "12_AGENTIC_HARNESS_AND_ORCHESTRATION"
H = {}
with open(os.path.join(ROOT, F12, "evidence/E-P6-0_source_hashes.csv")) as f:
    for r in csv.DictReader(f):
        H[r["path_under_tmp_p6"]] = (r["sha256"][:16], r["retrieved_utc_mtime"])

def sha(rel):
    return hashlib.sha256(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()[:16]

CC = "https://code.claude.com/docs/en/{}.md"
def cc(sid, page, title, note, extra=()):
    h, t = H["docs/cc/%s.md" % page]
    n = "Added in P06. " + note
    for p in extra:
        n += " Also %s.md sha %s." % (p, H["docs/cc/%s.md" % p][0])
    return [sid, title, CC.format(page), "official docs", "markdown", t, h, "OFFICIALLY DOCUMENTED", n]

def paper(sid, aid, title, note):
    h, t = H["papers/%s.pdf" % aid]
    return [sid, title, "https://arxiv.org/abs/" + aid, "research paper", "pdf (full text read)", t, h,
            "PAPER-REPORTED", "Added in P06. " + note + " Text sha " + H["papers/%s.txt" % aid][0] + "."]

def web(sid, title, url, cat, cls, note, t="2026-11-21T~12:20Z"):
    return [sid, title, url, cat, "html", t, "n/a (reader fetch)", cls, "Added in P06. " + note]

def repo(sid, title, url, commit, note):
    return [sid, title, url, "harness repo", "git clone (/tmp/p6, not shipped)", "2026-11-21T12:17:52Z",
            "commit " + commit, "PUBLICLY IMPLEMENTED", "Added in P06. " + note]

rows = [
    cc("S-130", "sub-agents", "Claude Code sub-agents", "concurrency 20 / depth 3 defaults; isolation: worktree; maxTurns; skills is not an allowlist"),
    cc("S-131", "hooks", "Claude Code hooks", "PreToolUse exit 2 blocks"),
    cc("S-132", "skills", "Claude Code skills", "progressive disclosure"),
    cc("S-133", "memory", "Claude Code memory", "CLAUDE.md < 200 lines; auto memory 200 lines / 25 KB; disable switch"),
    cc("S-134", "permissions", "Claude Code permissions + settings", "disableBypassPermissionsMode; rule syntax", ("settings",)),
    cc("S-135", "sandboxing", "Claude Code sandboxing", "shell-only; failIfUnavailable; fails open otherwise"),
    web("S-136", "Agent Skills specification", "https://agentskills.io/specification", "open spec", "OFFICIALLY DOCUMENTED", "SKILL.md frontmatter"),
    cc("S-137", "agent-teams", "Claude Code agent teams", "experimental; 3-5 teammates; same-file overwrites"),
    cc("S-138", "headless", "Claude Code headless (-p, --bare)", "-p without --bare runs project hooks/.mcp.json"),
    cc("S-139", "costs", "Claude Code costs", "agent teams ~7x tokens in plan mode"),
    cc("S-140", "monitoring-usage", "Claude Code monitoring usage", "OpenTelemetry metrics"),
    cc("S-141", "checkpointing", "Claude Code checkpointing", "checkpoints do not cover bash side effects"),
    cc("S-142", "model-config", "Claude Code model configuration", "aliases"),
    cc("S-143", "mcp", "Claude Code MCP", "not used (D-35)"),
    cc("S-144", "plugins", "Claude Code plugins", "not used (D-35)"),
    cc("S-145", "common-workflows", "Claude Code common workflows", "worktrees", ("overview",)),
    web("S-146", "Codex agent approvals & security", "https://developers.openai.com/codex/agent-approvals-security", "official docs", "OFFICIALLY DOCUMENTED", "sandbox modes, approvals"),
    web("S-147", "Codex subagents", "https://developers.openai.com/codex/subagents", "official docs", "OFFICIALLY DOCUMENTED", "subagents inherit parent permissions (R-46)"),
    web("S-148", "Codex skills", "https://developers.openai.com/codex/skills", "official docs", "OFFICIALLY DOCUMENTED", ""),
    repo("S-149", "Hermes Agent repository", "https://github.com/NousResearch/hermes-agent", "aeb5a071069d", "MIT; patterns only (D-37)"),
    repo("S-150", "DeepSeek Harness repository", "https://github.com/deepseek-ai/deepseek-harness", "2e39e70496aa", "MIT; SAFETY.md: not secure or production-ready"),
    repo("S-151", "Grok Build repository (user guide)", "https://github.com/xai-org/grok-build", "2bdd1d6a6369", "Apache-2.0; source v1.0.45"),
    web("S-152", "Grok Build docs", "https://docs.x.ai/build/overview", "official docs", "OFFICIALLY DOCUMENTED", "docs v1.0.77"),
    repo("S-153", "Claude Code repository", "https://github.com/anthropics/claude-code", "26a5b52bb5d9", "no harness source (proprietary)"),
    repo("S-154", "OpenAI Codex repository", "https://github.com/openai/codex", "1145028ae47e", "Apache-2.0"),
    web("S-155", "Anthropic: Building effective agents (2024-12-19)", "https://www.anthropic.com/engineering/building-effective-agents", "vendor engineering blog", "VENDOR-REPORTED", "workflows vs agents; simplest solution"),
    web("S-156", "Anthropic: How we built our multi-agent research system (2025-06-13)", "https://www.anthropic.com/engineering/multi-agent-research-system", "vendor engineering blog", "VENDOR-REPORTED", "~15x tokens; 90.2% internal eval; coding less parallelizable"),
    web("S-157", "Anthropic: Effective context engineering (2025-09-29)", "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents", "vendor engineering blog", "VENDOR-REPORTED", "context rot; compaction; notes"),
    web("S-158", "Cognition: Don't Build Multi-Agents (2025-06-12)", "https://cognition.ai/blog/dont-build-multi-agents", "vendor engineering blog", "VENDOR-REPORTED", "share full context; actions carry implicit decisions"),
    paper("S-159", "2305.14325", "Du et al.: multiagent debate", ""),
    paper("S-160", "2310.01798", "Huang et al.: LLMs cannot self-correct reasoning yet", "Table 7 debate vs self-consistency."),
    paper("S-161", "2203.11171", "Wang et al.: self-consistency", ""),
    paper("S-162", "2506.07962", "Kim et al.: correlated errors in LLMs", ""),
    paper("S-163", "2508.17536", "Choi et al.: Debate or Vote", "Majority voting explains gains."),
    paper("S-164", "2503.13657", "Cemri et al.: MAST multi-agent failure taxonomy", "14 failure modes; kappa 0.88."),
    paper("S-165", "2404.13076", "Panickssery et al.: LLM self-preference", ""),
    paper("S-166", "2406.04692", "Wang et al.: Mixture-of-Agents", "65.1% vs 57.5% AlpacaEval 2.0 (paper-reported)."),
    paper("S-167", "2407.01489", "Xia et al.: Agentless", "32.00% SWE-bench Lite at $0.70 (paper-reported)."),
    paper("S-168", "2306.05685", "Zheng et al.: MT-Bench / LLM-as-a-judge", "position/verbosity/self-enhancement bias."),
    ["S-169", "E-P6-2 probe of the 30 skill repositories", F12 + "/evidence/E-P6-2_skill_repo_probe.json", "own experiment", "json",
     "2026-11-21T~12:25Z", sha(F12 + "/evidence/E-P6-2_skill_repo_probe.json"), "VERIFIED", "Added in P06. Pinned commits; script in 12/tools/."],
    web("S-170", "PyPI graphifyy 0.9.114", "https://pypi.org/project/graphifyy/", "package index", "PUBLICLY AVAILABLE", "S08 activation gated on E-P4-6"),
]
for sid, rel, t in [("S-171", "evidence/E-P6-3_taskgraph_validation.json", "2026-11-21T12:48Z"),
                    ("S-172", "evidence/E-P6-4_resource_probe.json", "2026-11-21T12:30Z")]:
    rows.append([sid, rel.split("/")[1].split("_")[0] + " " + ("task-graph validation" if "3" in sid[-1] else "resource probe"),
                 F12 + "/" + rel, "own experiment", "json", t, sha(F12 + "/" + rel), "VERIFIED", "Added in P06. Script in 12/tools/."])
rows[-2][1] = "E-P6-3 task-graph validation and makespan"
rows[-1][1] = "E-P6-4 worktree and sqlglot test resource probe"

reg = os.path.join(ROOT, "01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv")
text = open(reg, newline="").read()
if "\r\nS-130," not in text:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    for r in rows:
        w.writerow(r)
    if not text.endswith("\r\n"):
        text += "\r\n"
    open(reg, "w", newline="").write(text + buf.getvalue())

def append(rel, marker, block, sep="\n\n"):
    p = os.path.join(ROOT, rel)
    t = open(p).read()
    if marker not in t:
        open(p, "w").write(t.rstrip("\n") + sep + block.strip("\n") + "\n")

append("05_DECISION_LEDGER/DECISIONS.md", "### P06 additions", """
### P06 additions (2026-11-21 ~12:51 UTC; D-01..D-30 unchanged; detail in 12/)

| ID | Decision | Alternatives | Evidence | Reason | Reconsider if |
| --- | --- | --- | --- | --- | --- |
| D-31 | No graph engine: `ops/phase2_taskgraph.json` + `taskgraph.py` (stdlib, 168 lines) + git as the state store | LangGraph / workflow engine / agent teams task list | E-P6-3 (20 nodes, 6/6 seeded faults, 1/1 illegal transition, deterministic); S-155 | a 20-node static DAG has no runtime branching | the DAG needs dynamic re-planning > 2 times |
| D-32 | ≤ 3 concurrent workers, subagent depth 1, ≤ 2 concurrent full test runs, enforced by resource tokens | CC defaults (20 concurrent, depth 3); one agent per node | E-P6-3 (16.0 h plateau from cap 3); E-P6-4 (2.07 GB per run); S-130 | more agents add no makespan gain and cost tokens/RAM | actual durations change the critical path (U-P6-10) |
| D-33 | Tests and objective checks decide; no vote or debate; cross-family model review is advisory only | majority vote; multi-agent debate; MoA | S-160, S-162, S-163, S-165, S-168 | correlated errors and self-preference; debate gains reduce to voting | a reproducible RWX experiment shows review catches misses tests do not |
| D-34 | Product boundary CI test: the submission tree contains no dev-layer files (agents, hooks, skills, ops, model SDKs) | manual review | 12/15; D-19 | prevents dev infrastructure from shipping | — |
| D-35 | Skill registry = 4 Superpowers SKILL.md copied at pinned blobs + 4 own skills; no plugins, no MCP servers | install Superpowers plugin; load all 30 | E-P6-2; 05 CSV; S-132, S-144 | plugin adds a SessionStart hook; supply-chain surface | — |
| D-36 | Exactly 2 hooks (`guard.py` PreToolUse blocking guard; `log_event.py` fail-open event logger); any new hook/plugin/MCP needs A1 approval and a recorded test | more hooks; none | S-131; 12/06 | minimal executable surface | the guard proves unreliable for Bash writes (U-P6-02) |
| D-37 | Harness roles: Claude Code primary; Codex reviewer as a separate read-only process; Grok Build fallback only; Hermes/DSH patterns only; CC agent teams rejected | Hermes or DSH as harness; agent teams | 01; S-137, S-146, S-149, S-150 | documented controls; DSH self-declared not production-ready; teams experimental | T0 checks fail (17) |
| D-38 | Memory of record = git main (+ ops/ files); CC auto memory off; CLAUDE.md < 200 lines | auto memory; vector memory; Claude-Mem | S-133, S-157, S-158 | reviewable, versioned, no silent drift | — |
| D-39 | Permission/sandbox settings: bypass mode disabled, `sandbox.failIfUnavailable`, `allowUnsandboxedCommands: false`, deny rules for secrets/push/network, never `claude -p` without `--bare` in third-party trees | defaults | S-134, S-135, S-138 | defaults fail open and run untrusted hooks | — |
| D-40 | Move DAG node N4 from A3 to A5 (A3 reviews) | keep P04 assignment | E-P6-3 what-if (makespan 16.0 → 14.75 h = critical path) | removes an owner bottleneck | A5 lacks capacity at T0 |
| D-41 | Reliability ledger: record only objective outcomes (test pass, gate pass, reverts); change routing only after n ≥ 3 outcomes and with A1 approval | reinforce every past action; no learning | 12/13; S-164 | learn reliable workflows without self-reinforcing errors | — |
""")

append("06_RISK_REGISTER/RISKS.md", "### P06 additions", """
### P06 additions (2026-11-21 ~12:51 UTC; earlier rows unchanged; detail in 12/12, 12/13, 12/18)

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-38 | sqlglot `tests/test_generator.py::TestGenerator::test_generator_memory` (Trino subtest; tracemalloc delta 212500 not < 1024) failed 3/3 serial runs, passed 4/4 concurrent runs on the sandbox; nondeterministic, cause unknown | Measured (sandbox only) | wrong labels/ground truth around generator code | N13 repeated runs in the target image (E-P5-Q6); treat as always-selected when generator code changes (HYPOTHESIS) | A6 |
| R-39 | Harness version drift / auto-update changes behaviour mid-event | Medium | broken hooks/settings | pin versions at T0; install via Homebrew, which the CC overview says does not auto-update (S-145 overview.md); re-run T0 checks after any upgrade | A1 |
| R-40 | Skill/plugin supply-chain code (hooks, scripts) executes on the dev Mac | Medium | compromise / drift | copy only SKILL.md at pinned blobs; no plugins/MCP (D-35, D-36) | A1 |
| R-41 | `claude -p` without `--bare` runs a project's hooks and `.mcp.json` even in untrusted folders | Medium | untrusted code execution | never run it in third-party trees (D-39) | A1 |
| R-42 | Sandbox gaps: file tools, MCP and hooks run outside the shell sandbox; ~/.ssh readable by default; fails open without `failIfUnavailable` | Medium | secret exposure | denyRead rules; failIfUnavailable; T0 self-test (S-135) | A1 |
| R-43 | Token/quota exhaustion (multi-agent ~15x, teams ~7x, vendor-reported) | Medium | stalled work near deadline | ≤ 3 workers; ops/costs.csv; Grok fallback; manual path | A1 |
| R-44 | Correlated model errors and judge self-preference make review look stronger than it is | High | undetected misses | tests decide (D-33); cross-family review only advisory | A6 |
| R-45 | Control-plane overhead exceeds its value | Medium | lost hours | cap infrastructure at 1.25 h; fallback = manual task list | A1 |
| R-46 | Codex subagents inherit parent permissions | Medium | reviewer gains write access | run reviewer as a separate read-only process; no Codex subagents | A1 |
""")

append("04_INTELLIGENCE_RECORDS/INDEX.md", "IR-061", """
| IR-061 | Agentic harness & orchestration (folder 12, files 00–18 + tools + evidence E-P6-0..4) | OFFICIALLY DOCUMENTED / PUBLICLY IMPLEMENTED / VERIFIED (sandbox) / UNTESTED per line | RWX |
""", sep="\n")
print("rows", len(rows))
