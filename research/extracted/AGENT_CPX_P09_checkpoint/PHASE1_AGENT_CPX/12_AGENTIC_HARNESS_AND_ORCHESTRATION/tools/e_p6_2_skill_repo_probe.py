"""E-P6-2 — structural probe of the 30 catalogue repositories (read-only, nothing executed).

For each repository listed in 10_.../02_THIRTY_SKILL_AUDIT.csv (P04), do a treeless shallow clone
(`git clone --depth 1 --filter=blob:none --no-checkout`) into WORK, pin HEAD, list the tree, and read
only small metadata blobs (LICENSE first line, hooks JSON, plugin manifests, .mcp.json, package.json
"scripts"). It records *structural* facts that bear on permissions and security:

  - skill_md_count       number of SKILL.md files (Agent Skills format)
  - has_claude_plugin    .claude-plugin/plugin.json or marketplace.json present
  - hook_files           files named hooks.json / hooks/*.json / settings.json with "hooks"
  - hook_events          hook event names found in those JSON files
  - mcp_files            .mcp.json or mcp config files
  - exec_files           count of *.sh *.py *.js *.ts *.mjs *.cjs files (executable code shipped)
  - install_scripts      install.sh / setup.sh / install.ps1 at any depth
  - npm_lifecycle        package.json scripts named preinstall/install/postinstall (run on npm install)
  - license_file_head    first non-empty line of LICENSE*/COPYING*

It never runs any repository code and never installs anything.
Usage: python3 e_p6_2_skill_repo_probe.py WORK_DIR > ../evidence/E-P6-2_skill_repo_probe.json
"""
import concurrent.futures as cf, csv, datetime, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIT = os.path.join(HERE, "../../10_RWX_CAPABILITY_AND_RESOURCE_MAPPING/02_THIRTY_SKILL_AUDIT.csv")
WORK = sys.argv[1] if len(sys.argv) > 1 else "/tmp/p6/skills"
EXEC = re.compile(r"\.(sh|py|js|ts|mjs|cjs|ps1|bash)$")
HOOKNAME = re.compile(r"(^|/)hooks(/[^/]+)?\.json$|(^|/)hooks/hooks\.json$|(^|/)\.claude/settings(\.local)?\.json$")
EVENTS = re.compile(r'"(PreToolUse|PostToolUse|PostToolUseFailure|SessionStart|SessionEnd|Stop|SubagentStop|SubagentStart|UserPromptSubmit|PreCompact|PostCompact|Notification|PermissionRequest)"')

def git(repo, *a, timeout=120):
    return subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True, timeout=timeout)

def blob(repo, path, limit=200_000):
    r = git(repo, "show", f"HEAD:{path}")
    return r.stdout[:limit] if r.returncode == 0 else ""

def probe(row):
    n, name, url = row["n"], row["skill"], row["url"]
    dest = os.path.join(WORK, f"{int(n):02d}")
    rec = {"n": int(n), "skill": name, "url": url}
    try:
        if not os.path.isdir(dest):
            r = subprocess.run(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout", url, dest],
                               capture_output=True, text=True, timeout=180)
            if r.returncode != 0:
                rec["error"] = r.stderr.strip()[-300:]; return rec
        rec["commit"] = git(dest, "rev-parse", "HEAD").stdout.strip()
        rec["commit_date"] = git(dest, "log", "-1", "--format=%cI").stdout.strip()
        rec["remote_head_url"] = git(dest, "remote", "get-url", "origin").stdout.strip()
        files = [f for f in git(dest, "ls-tree", "-r", "--name-only", "HEAD").stdout.splitlines() if f]
        rec["n_files"] = len(files)
        rec["skill_md_count"] = sum(1 for f in files if os.path.basename(f) == "SKILL.md")
        rec["has_claude_plugin"] = any(re.search(r"(^|/)\.claude-plugin/(plugin|marketplace)\.json$", f) for f in files)
        rec["has_agents_md_or_claude_md"] = [f for f in files if os.path.basename(f) in ("AGENTS.md", "CLAUDE.md")][:5]
        hooks = [f for f in files if HOOKNAME.search(f)]
        rec["hook_files"] = hooks[:10]
        ev = set()
        for h in hooks[:10]:
            ev |= set(EVENTS.findall(blob(dest, h)))
        rec["hook_events"] = sorted(ev)
        rec["mcp_files"] = [f for f in files if re.search(r"(^|/)\.mcp\.json$|mcp[_-]?config\.json$|(^|/)mcp\.json$", f)][:10]
        rec["exec_files"] = sum(1 for f in files if EXEC.search(f))
        rec["install_scripts"] = [f for f in files if re.search(r"(^|/)(install|setup|bootstrap)\.(sh|ps1|py)$", f)][:10]
        npm = []
        for p in [f for f in files if os.path.basename(f) == "package.json" and "node_modules" not in f][:5]:
            try:
                s = json.loads(blob(dest, p)).get("scripts", {}) or {}
                npm += [f"{p}:{k}" for k in s if k in ("preinstall", "install", "postinstall", "prepare")]
            except Exception:
                pass
        rec["npm_lifecycle"] = npm
        lic = [f for f in files if re.match(r"(LICEN[SC]E|COPYING)(\.|$)", os.path.basename(f), re.I) and "/" not in f]
        rec["license_files"] = lic
        head = ""
        if lic:
            for line in blob(dest, lic[0], 4000).splitlines():
                if line.strip():
                    head = line.strip()[:120]; break
        rec["license_file_head"] = head
    except Exception as e:
        rec["error"] = repr(e)[:300]
    return rec

rows = list(csv.DictReader(open(AUDIT, newline="", encoding="utf-8")))
os.makedirs(WORK, exist_ok=True)
start = datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
with cf.ThreadPoolExecutor(6) as ex:
    recs = sorted(ex.map(probe, rows), key=lambda r: r["n"])
json.dump({"experiment": "E-P6-2", "started_utc": start,
           "finished_utc": datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "method": "treeless shallow git clone; metadata blobs only; nothing executed", "repos": recs},
          sys.stdout, indent=1, ensure_ascii=False)
