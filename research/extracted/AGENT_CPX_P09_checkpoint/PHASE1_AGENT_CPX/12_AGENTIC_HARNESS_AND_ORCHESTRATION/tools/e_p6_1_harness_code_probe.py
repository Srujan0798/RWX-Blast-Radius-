"""E-P6-1 — harness implementation probe (read-only).

For each shallow-cloned harness repository under /tmp/p6/<name>, count source files whose
*path* matches a capability pattern (implementation evidence), excluding tests, docs and
vendored code. Path-based matching is deliberately conservative: it shows that code for a
capability exists and where it lives; it does NOT prove the feature works (class stays
PUBLICLY IMPLEMENTED, never INDEPENDENTLY VERIFIED).

Usage: python3 e_p6_1_harness_code_probe.py /tmp/p6 > ../evidence/E-P6-1_harness_code_probe.json
Stdlib only. Does not execute any harness code.
"""
import json, os, re, subprocess, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/p6"
REPOS = ["hermes-agent", "deepseek-harness", "grok-build", "claude-code", "codex"]
SRC_EXT = {".py", ".ts", ".tsx", ".rs", ".js", ".mjs", ".go"}
EXCLUDE = re.compile(r"(^|/)(tests?|__tests__|test_|spec|docs?|website|vendor|third_party|node_modules|snapshots|examples?|fixtures?|benchmarks?)(/|_|$)|_tests?\.(rs|py)$|\.(test|spec)\.(ts|tsx|js|mjs)$", re.I)
CAPS = {
    "subagent_delegation": r"sub.?agent|delegat|spawn_agent|task_tool|multi_agent|agent_team",
    "hooks": r"(^|[/_])hooks?([/_.]|$)",
    "skills": r"(^|[/_])skills?([/_.]|$)",
    "memory_persistence": r"memory|session_store|persist|state_db|sqlite",
    "mcp": r"(^|[/_-])mcp",
    "sandbox_permissions": r"sandbox|seatbelt|landlock|seccomp|permission|approval|exec_policy",
    "context_compaction": r"compact|compress|summari[sz]|context_window|truncat",
    "tracing_observability": r"trace|trajector|telemetry|otel|usage|token_count|logging",
    "model_routing_providers": r"provider|model_(router|select|switch)|routing|fallback",
    "worktree_isolation": r"worktree",
    "scheduler_cron_loop": r"cron|schedul|loop_guard|goal|autonom",
}

def head(repo):
    try:
        sha = subprocess.check_output(["git", "-C", repo, "rev-parse", "HEAD"], text=True).strip()
        date = subprocess.check_output(["git", "-C", repo, "log", "-1", "--format=%cI"], text=True).strip()
        return sha, date
    except Exception:
        return None, None

NOTES = {"claude-code": "Repository LICENSE.md: '(c) Anthropic PBC. All rights reserved' (commercial terms). It contains plugins, examples and 'mods', NOT the harness source; matches here are plugin/mod code. Claude Code harness capabilities therefore cannot be PUBLICLY IMPLEMENTED evidence; they rest on official docs."}
out = {"experiment": "E-P6-1", "root": ROOT, "method": "path-pattern match on source files (no execution)", "repos": {}}
for name in REPOS:
    repo = os.path.join(ROOT, name)
    if not os.path.isdir(repo):
        out["repos"][name] = {"error": "not cloned"}; continue
    sha, date = head(repo)
    files = []
    for d, ds, fs in os.walk(repo):
        ds[:] = [x for x in ds if x != ".git"]
        for f in fs:
            rel = os.path.relpath(os.path.join(d, f), repo)
            if os.path.splitext(f)[1] in SRC_EXT:
                files.append(rel)
    impl = [f for f in files if not EXCLUDE.search(f)]
    rec = {"note": NOTES.get(name, ""), "commit": sha, "commit_date": date, "source_files_total": len(files), "source_files_non_test_doc": len(impl), "capabilities": {}}
    for cap, pat in CAPS.items():
        rx = re.compile(pat, re.I)
        hits = sorted(f for f in impl if rx.search(f))
        rec["capabilities"][cap] = {"n_files": len(hits), "examples": hits[:8]}
    out["repos"][name] = rec
json.dump(out, sys.stdout, indent=1)
