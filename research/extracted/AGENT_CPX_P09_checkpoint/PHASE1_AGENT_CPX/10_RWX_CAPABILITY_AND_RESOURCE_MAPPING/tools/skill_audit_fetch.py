"""For each of the 30 catalogue entries: repo metadata (GitHub API) + README (raw) -> platform/install/dependency signals. Read-only; nothing installed or executed."""
import json, re, sys, hashlib, urllib.request, datetime, time
CAT = [(1,"Superpowers","Engineering","obra/superpowers"),(2,"Matt Pocock Skills","Engineering","mattpocock/skills"),(3,"ECC","Engineering","affaan-m/ECC"),
 (4,"Karpathy Skills","Engineering","multica-ai/andrej-karpathy-skills"),(5,"Ponytail","Engineering","DietrichGebert/ponytail"),(6,"Agent Skills","Engineering","addyosmani/agent-skills"),
 (7,"REA","Research and understanding","morluto/rea"),(8,"Graphify","Research and understanding","Graphify-Labs/graphify"),(9,"Agent Reach","Research and understanding","Panniantong/Agent-Reach"),
 (10,"Understand Anything","Research and understanding","Egonex-AI/Understand-Anything"),(11,"Career Ops","Research and understanding","career-ops-hq/career-ops"),(12,"Last 30 Days","Research and understanding","mvanhorn/last30days-skill"),
 (13,"gstack","Large-project engineering","garrytan/gstack"),(14,"Caveman","Large-project engineering","JuliusBrussee/caveman"),(15,"Claude-Mem","Large-project engineering","thedotmack/claude-mem"),
 (16,"Headroom","Large-project engineering","headroomlabs-ai/headroom"),(17,"GSD","Large-project engineering","gsd-build/get-shit-done"),(18,"BMAD Method","Large-project engineering","bmad-code-org/BMAD-METHOD"),
 (19,"UI UX Pro Max","Design and visualization","nextlevelbuilder/ui-ux-pro-max-skill"),(20,"Taste","Design and visualization","Leonxlnx/taste-skill"),(21,"Archify","Design and visualization","tt-a1i/archify"),
 (22,"Impeccable","Design and visualization","pbakaus/impeccable"),(23,"PPT Master","Design and visualization","hugohe3/ppt-master"),(24,"Diagram Design","Design and visualization","cathrynlavery/diagram-design"),
 (25,"Anthropic Skills","Other","anthropics/skills"),(26,"OpenMontage","Other","OpenMontageInc/OpenMontage"),(27,"HyperFrames","Other","heygen-com/hyperframes"),
 (28,"Humanizer","Other","blader/humanizer"),(29,"I Have ADHD","Other","ayghri/i-have-adhd"),(30,"Marketing Skills","Other","coreyhaines31/marketingskills")]
PLAT = {"Claude Code": r"claude code|claude-code|/plugin", "Codex": r"\bcodex\b", "Cursor": r"\bcursor\b", "Gemini CLI": r"gemini cli|gemini-cli", "OpenCode": r"opencode",
        "Copilot": r"copilot", "MCP": r"\bMCP\b|model context protocol", "Agent Skills spec": r"SKILL\.md|agent skills"}
DEPS = {"Node/npm": r"\bnpm\b|\bnpx\b|node\.?js|\bpnpm\b", "Bun": r"\bbun\b", "Python/pip": r"\bpip\b|\buv\b|pipx|python", "Docker": r"docker", "Browser": r"playwright|chromium|browser",
        "API key": r"api[_ ]key|OPENAI_API_KEY|ANTHROPIC_API_KEY", "ffmpeg": r"ffmpeg"}
def get(u, js=True):
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "cpx", "Accept": "application/vnd.github+json"}), timeout=30) as f:
        b = f.read(); return json.loads(b) if js else b.decode("utf-8", "replace")
out = []
for i, name, cat, repo in CAT:
    try: m = get(f"https://api.github.com/repos/{repo}")
    except Exception as e: m = {"error": str(e)}
    br = m.get("default_branch", "main"); txt = ""
    for fn in ("README.md", "readme.md", "README.MD"):
        try: txt = get(f"https://raw.githubusercontent.com/{repo}/{br}/{fn}", js=False); break
        except Exception: pass
    inst = [l.strip()[:160] for l in txt.splitlines() if re.search(r"^\s*(npx|npm i|npm install|pip install|uv |pipx|/plugin|claude plugin|git clone|curl .*\|\s*(ba)?sh|brew install|bunx)", l)][:4]
    out.append({"n": i, "name": name, "category": cat, "repo": repo, "url": m.get("html_url"), "full_name_api": m.get("full_name"), "description": m.get("description"),
                "stars": m.get("stargazers_count"), "pushed_at": m.get("pushed_at"), "license": (m.get("license") or {}).get("spdx_id"), "language": m.get("language"),
                "archived": m.get("archived"), "api_error": m.get("error") or m.get("message"),
                "readme_bytes": len(txt.encode()), "readme_sha256": hashlib.sha256(txt.encode()).hexdigest() if txt else None,
                "platforms": [k for k, v in PLAT.items() if re.search(v, txt, re.I)], "deps": [k for k, v in DEPS.items() if re.search(v, txt, re.I)], "install_lines": inst})
    print(i, name, repo, m.get("stargazers_count"), (m.get("license") or {}).get("spdx_id"), out[-1]["platforms"], out[-1]["deps"], inst[:2])
    time.sleep(1)
json.dump({"retrieved_utc": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"), "entries": out}, open(sys.argv[1], "w"), indent=1)
